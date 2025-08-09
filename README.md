# 🔍 Feedback Analysis Application

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Visit%20App-blue)](https://future-ds-03.onrender.com)
[![Python](https://img.shields.io/badge/Python-3.10+-green)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.3.3-red)](https://flask.palletsprojects.com/)
[![AI Powered](https://img.shields.io/badge/AI%20Powered-Google%20Gemini-orange)](https://ai.google/dev/)

**🌐 Live Application:** [https://future-ds-03.onrender.com](https://future-ds-03.onrender.com)

A powerful Flask web application that leverages Google's Gemini AI to provide intelligent feedback analysis. This tool transforms raw feedback data into actionable insights through advanced sentiment analysis, theme extraction, and interactive visualizations.

## 🎯 What This Application Does

This application helps organizations, event planners, and researchers to:
- **Analyze customer/event feedback** at scale using AI
- **Understand sentiment trends** in feedback data
- **Extract key themes** and topics from comments
- **Visualize insights** through interactive dashboards
- **Make data-driven decisions** based on comprehensive analysis

## ✨ Features

### 🤖 AI-Powered Analysis
- **Sentiment Analysis**: Leverages Google Gemini AI for accurate sentiment classification (Positive, Neutral, Negative)
- **Sentiment Scoring**: Provides numerical sentiment scores (-1 to +1) for quantitative analysis
- **Theme Extraction**: Automatically identifies key topics and themes from feedback text
- **Word Frequency Analysis**: Discovers the most mentioned words and concepts

### 📊 Interactive Dashboard
- **Real-time Visualization**: Dynamic charts showing sentiment distribution
- **Statistical Insights**: Average sentiment scores and satisfaction ratings
- **Feedback Snippets**: Preview of analyzed feedback with sentiment labels
- **Theme Analysis**: Top themes ranked by frequency
- **Comprehensive Metrics**: Total comments processed and analysis summary

### 🔧 Technical Features
- **CSV File Upload**: Secure file handling with validation
- **Responsive Design**: Mobile-friendly interface using Tailwind CSS
- **Production Ready**: Deployed on Render.com with proper scaling
- **Error Handling**: Robust error management and user feedback
- **Auto Cleanup**: Temporary files are automatically removed after processing

## 🚀 Try the Live Demo

**👉 [Visit the Live Application](https://future-ds-03.onrender.com)**

### How to Test:
1. Visit the live application
2. Upload a CSV file with feedback data (or use the sample file provided)
3. Wait for AI analysis to complete
4. Explore the interactive dashboard with your results

### Sample Data Format:
```csv
Feedback,Satisfaction
"Amazing event! Great speakers and organization",5
"The venue was too crowded, but content was good",3
"Excellent networking opportunities and insights",5
"Could improve the catering service",2
```

## Setup Instructions

### 1. Prerequisites
- Python 3.10+ installed
- Internet connection for API calls

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Get Gemini API Key
1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the generated key

### 4. Set Environment Variable
**PowerShell:**
```powershell
$env:GEMINI_API_KEY = "your-api-key-here"
```

**Command Prompt:**
```cmd
set GEMINI_API_KEY=your-api-key-here
```

**Linux/Mac:**
```bash
export GEMINI_API_KEY="your-api-key-here"
```

### 5. Run the Application
```bash
python app.py
```

### 6. Access the Application
Open your web browser and go to: http://localhost:5000

## CSV File Format

Your CSV file should include at least one of these columns:
- `Feedback` or `Comments` (required) - Contains the feedback text
- `Satisfaction` or `Rating` (optional) - Numeric satisfaction scores

### Example CSV:
```csv
Feedback,Satisfaction
"The event was amazing! Great organization and speakers.",5
"Could be better. The venue was too small.",3
"Excellent presentation and networking opportunities.",5
```

## Files Structure

```
├── app.py                 # Main Flask application
├── templates/
│   ├── upload.html       # File upload page
│   └── dashboard.html    # Analysis results dashboard
├── uploads/              # Temporary file storage
├── requirements.txt      # Python dependencies
├── sample_feedback.csv   # Example data file
└── README.md            # This file
```

## Usage

1. Start the application by running `python app.py`
2. Navigate to http://localhost:5000
3. Upload a CSV file with feedback data
4. View the analysis results on the dashboard

## Troubleshooting

- **Template not found error**: Make sure the `templates` folder exists and contains `upload.html` and `dashboard.html`
- **API key error**: Ensure `GEMINI_API_KEY` environment variable is set correctly
- **File upload issues**: Check that the `uploads` directory exists and is writable
- **CSV parsing error**: Ensure your CSV has a column named "Feedback" or "Comments"

## Dependencies

- Flask 2.3.3 - Web framework
- pandas 2.3.1 - Data manipulation
- requests 2.31.0 - HTTP requests for API calls
- Werkzeug 3.1.3 - WSGI utilities

## Notes

- The application runs in debug mode by default
- Uploaded files are automatically deleted after processing
- For production use, disable debug mode and use a proper WSGI server
- The application requires an internet connection for sentiment analysis
