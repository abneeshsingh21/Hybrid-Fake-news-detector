# 🔑 API Integration Guide

## Overview
The app now supports real-time Gemini AI analysis and Web Source verification through API integration.

## Features

### 🤖 Gemini AI Analysis
- **What it does**: Uses Google's Gemini AI to analyze article authenticity
- **Provides**: Independent AI verdict, confidence score, and detailed reasoning
- **API**: Google Generative AI (Gemini Pro)

### 🌐 Web Source Verification
- **What it does**: Cross-references article content with real news sources
- **Provides**: Related articles, source reliability score, and credibility assessment
- **API**: GNews API

## Getting API Keys

### Gemini API Key
1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Click "Create API Key"
3. Copy your API key

### GNews API Key
1. Go to [GNews.io](https://gnews.io/)
2. Sign up for free account (100 requests/day free tier)
3. Copy your API key from dashboard

## How to Use

### Step 1: Enable Features
In the sidebar, check the boxes:
- ☑️ Use Gemini AI
- ☑️ Verify Web Sources

### Step 2: Enter API Keys
When you enable a feature, text fields will appear in the sidebar:
- **Gemini API Key**: Paste your Google AI key
- **GNews API Key**: Paste your GNews key

### Step 3: Analyze Articles
1. Paste your article text in the main text area
2. Click "🔍 ANALYZE NOW"
3. Scroll down to see:
   - **🤖 Gemini AI Analysis**: AI verdict with reasoning
   - **🌐 Web Source Verification**: Related articles and reliability score

## Security Notes

- API keys are entered as password fields (hidden text)
- Keys are stored in memory only during your session
- Keys are NOT saved to disk
- Each analysis makes 1 API call per enabled feature

## API Costs

### Gemini API
- **Free tier**: 60 requests per minute
- **Cost**: Free for testing, paid plans available
- [Pricing Details](https://ai.google.dev/pricing)

### GNews API
- **Free tier**: 100 requests/day
- **Paid plans**: Starting at $9/month for 10,000 requests
- [Pricing Details](https://gnews.io/pricing)

## Example Results

### Gemini AI Output
```
🎯 Gemini AI Verdict
✅ REAL
Confidence: 85%

💭 Reasoning
The article demonstrates consistent journalistic structure with verifiable claims,
proper attribution, and balanced reporting. Language analysis indicates professional
news writing standards with minimal emotional manipulation tactics.
```

### Web Sources Output
```
🔍 Source Verification Results
Sources Found: 5
Reliability Score: 100%

📰 Related Articles
1. "Breaking News Update" - Reuters | Published: 2024-01-15
2. "Major Development in..." - AP News | Published: 2024-01-15
```

## Troubleshooting

### "Gemini API Error: Invalid API key"
- Check that you copied the full API key
- Verify key is active in Google AI Studio
- Try generating a new key

### "GNews API Error: 403 Forbidden"
- Check API key is correct
- Verify you haven't exceeded free tier limit (100/day)
- Wait 24 hours for limit reset

### "No related articles found"
- This is normal for very recent or niche stories
- Could indicate the story is fabricated
- Try a different article or check API key

### Libraries Not Installed
If you see "Gemini library not installed", run:
```bash
pip install google-generativeai requests
```

## Privacy & Data

- Article text is sent to Google (Gemini) and GNews servers
- No personal data is collected or stored
- API providers may log requests per their privacy policies
- Do not submit confidential or sensitive information

## Rate Limiting

- **Gemini**: 60 requests/minute (free tier)
- **GNews**: 100 requests/day (free tier)
- App does NOT implement request caching
- Each "Analyze" click = 1-2 API calls depending on enabled features

## Support

For API-related issues:
- **Gemini**: [Google AI Support](https://ai.google.dev/support)
- **GNews**: [GNews Support](https://gnews.io/docs/v4)

For app issues:
- Check console for error messages
- Verify API keys are entered correctly
- Ensure internet connection is stable
