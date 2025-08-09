import os
import pandas as pd
import requests
import json
from flask import Flask, render_template, request, jsonify, redirect, url_for
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024 # 16 MB max upload size
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Placeholder for API Key - Canvas will inject this at runtime
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")

def analyze_sentiment(text):
    """
    Analyzes the sentiment of a given text using the Gemini API.
    Returns a dictionary with 'label' (positive, neutral, negative) and 'score'.
    """
    if not text or not text.strip():
        return {"label": "neutral", "score": 0.0}

    prompt = f"Analyze the sentiment of the following text and provide a single word label (positive, neutral, negative) and a sentiment score between -1 (very negative) and 1 (very positive). Respond in JSON format: {{\"label\": \"sentiment_label\", \"score\": sentiment_score}}. Text: \"{text}\""

    chat_history = [{"role": "user", "parts": [{"text": prompt}]}]
    payload = {
        "contents": chat_history,
        "generationConfig": {
            "responseMimeType": "application/json",
            "responseSchema": {
                "type": "OBJECT",
                "properties": {
                    "label": {"type": "STRING"},
                    "score": {"type": "NUMBER"}
                },
                "propertyOrdering": ["label", "score"]
            }
        }
    }

    api_url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={GEMINI_API_KEY}"

    try:
        response = requests.post(api_url, headers={'Content-Type': 'application/json'}, data=json.dumps(payload))
        response.raise_for_status() # Raise an exception for HTTP errors
        result = response.json()

        if result.get('candidates') and len(result['candidates']) > 0 and \
           result['candidates'][0].get('content') and \
           result['candidates'][0]['content'].get('parts') and \
           len(result['candidates'][0]['content']['parts']) > 0:
            json_text = result['candidates'][0]['content']['parts'][0]['text']
            parsed_json = json.loads(json_text)
            return parsed_json
        else:
            print(f"Warning: Unexpected API response structure: {result}")
            return {"label": "neutral", "score": 0.0}
    except requests.exceptions.RequestException as e:
        print(f"Error calling Gemini API: {e}")
        return {"label": "neutral", "score": 0.0}
    except json.JSONDecodeError as e:
        print(f"Error decoding JSON from API response: {e}")
        print(f"Raw API response: {response.text}")
        return {"label": "neutral", "score": 0.0}

def process_feedback_data(df):
    """
    Processes the DataFrame to extract insights and perform sentiment analysis.
    """
    comments_col = None
    satisfaction_col = None

    # Try to find common column names for comments and satisfaction
    for col in ['Feedback', 'Comments', 'feedback', 'comments']:
        if col in df.columns:
            comments_col = col
            break
    for col in ['Satisfaction', 'Rating', 'satisfaction', 'rating']:
        if col in df.columns:
            satisfaction_col = col
            break

    if not comments_col:
        raise ValueError("CSV must contain a 'Feedback' or 'Comments' column.")

    sentiment_results = []
    sentiment_counts = {"positive": 0, "neutral": 0, "negative": 0}
    total_sentiment_score = 0
    valid_comment_count = 0

    # Perform sentiment analysis for each comment
    for comment in df[comments_col].fillna('').astype(str):
        if comment.strip():
            result = analyze_sentiment(comment)
            sentiment_results.append(result)
            sentiment_counts[result['label']] += 1
            total_sentiment_score += result['score']
            valid_comment_count += 1
        else:
            sentiment_results.append({"label": "neutral", "score": 0.0}) # Add a neutral entry for empty comments

    average_sentiment_score = total_sentiment_score / valid_comment_count if valid_comment_count > 0 else 0.0

    average_satisfaction = 0.0
    if satisfaction_col:
        valid_satisfaction_scores = pd.to_numeric(df[satisfaction_col], errors='coerce').dropna()
        if not valid_satisfaction_scores.empty:
            average_satisfaction = valid_satisfaction_scores.mean()

    # Basic theme extraction
    all_words = []
    for comment in df[comments_col].fillna('').astype(str):
        words = [word for word in comment.lower().split() if len(word) > 2 and word.isalpha()]
        # Filter common stopwords and generic feedback words
        stopwords = ['the', 'and', 'a', 'is', 'it', 'to', 'of', 'for', 'in', 'was', 'were', 'very', 'good', 'bad', 'great', 'event', 'college', 'feedback', 'this', 'that', 'with', 'from', 'you', 'not', 'but', 'can', 'would', 'could', 'should', 'has', 'have', 'had', 'do', 'does', 'did', 'will', 'would']
        all_words.extend([word for word in words if word not in stopwords])

    word_frequency = pd.Series(all_words).value_counts().head(5).to_dict()
    top_themes = [{"word": word, "count": count} for word, count in word_frequency.items()]

    # Combine original data with sentiment results for display
    df['sentiment_label'] = [res['label'] for res in sentiment_results]
    df['sentiment_score'] = [res['score'] for res in sentiment_results]
    feedback_snippets = df[[comments_col, 'sentiment_label', 'sentiment_score']].head(10).to_dict(orient='records') # Get first 10

    return {
        "sentimentCounts": sentiment_counts,
        "averageSentimentScore": average_sentiment_score,
        "averageSatisfaction": average_satisfaction,
        "topThemes": top_themes,
        "feedbackSnippets": feedback_snippets,
        "totalComments": len(df) # Total rows in the CSV
    }

@app.route('/')
def upload_file():
    """Renders the file upload page."""
    return render_template('upload.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    """Handles file upload, processes data, and redirects to dashboard."""
    if 'file' not in request.files:
        return render_template('upload.html', error='No file part')
    file = request.files['file']
    if file.filename == '':
        return render_template('upload.html', error='No selected file')
    if file and file.filename.endswith('.csv'):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        try:
            df = pd.read_csv(filepath)
            analysis_results = process_feedback_data(df)
            # Store results in session or a temporary file if needed for subsequent requests
            # For simplicity, we'll pass it directly to the dashboard template for now.
            # In a real app, you might use Flask's session or a database.
            return render_template('dashboard.html', analysis_results=analysis_results)
        except Exception as e:
            print(f"Error during analysis: {e}")
            return render_template('upload.html', error=f'Error processing CSV: {e}. Please ensure it has "Feedback" or "Comments" column and valid data.')
        finally:
            # Clean up the uploaded file after processing
            if os.path.exists(filepath):
                os.remove(filepath)
    else:
        return render_template('upload.html', error='Invalid file type. Please upload a CSV file.')

if __name__ == '__main__':
    # To run locally, set a dummy API key if not in Canvas environment
    if not GEMINI_API_KEY:
        print("WARNING: GEMINI_API_KEY is not set. Using a dummy key. Please set it for actual API calls.")
        GEMINI_API_KEY = "YOUR_GEMINI_API_KEY_HERE" # Replace with your actual key for local testing
    
    # Get port from environment variable for deployment
    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
