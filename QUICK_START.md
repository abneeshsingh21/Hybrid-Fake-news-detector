# 🚀 Quick Start Guide - API Features Enabled!

## ✅ Your App is Ready!

Your fake news detector is now running at: **http://localhost:8504**

API keys are already configured and ready to use! 🎉

---

## 🎯 How to Use the New API Features

### Step 1: Open the App
- Visit: http://localhost:8504
- You'll see the Dashboard page with statistics

### Step 2: Go to "Analyze Article" Page
- Click **"📰 Analyze Article"** in the sidebar

### Step 3: Enable AI Features
In the sidebar, you'll see:
- ☑️ **Use Gemini AI** - Check this box
- ☑️ **Verify Web Sources** - Check this box

When you check these boxes, you'll see green checkmarks:
- ✅ Using configured Gemini API key
- ✅ Using configured GNews API key

### Step 4: Analyze an Article
1. Paste your article text in the text area
2. Click **"🔍 ANALYZE NOW"**
3. Wait for the analysis to complete

### Step 5: View Results

You'll see multiple sections:

#### 1️⃣ **Main Verdict**
- Large card showing REAL ✅ or FAKE ⛔
- Confidence percentage
- Progress bar

#### 2️⃣ **Detailed Analysis** (if enabled)
- Metrics tab: Final prediction, confidence, uncertainty
- Vote Distribution: Bar chart showing model votes
- Uncertainty: Model disagreement data
- Raw Data: Full JSON response

#### 3️⃣ **🤖 Gemini AI Analysis** (NEW!)
Shows:
- **Gemini AI Verdict**: REAL/FAKE with confidence
- **Reasoning**: 2-3 sentences explaining why
- **Full AI Response**: Complete analysis in expandable section

Example output:
```
🎯 Gemini AI Verdict
✅ REAL
Confidence: 85%

💭 Reasoning
The article demonstrates consistent journalistic structure with 
verifiable claims, proper attribution, and balanced reporting. 
Language analysis indicates professional news writing standards 
with minimal emotional manipulation tactics.
```

#### 4️⃣ **🌐 Web Source Verification** (NEW!)
Shows:
- **Sources Found**: Number of related articles
- **Reliability Score**: 0-100% based on corroboration
- **Search Query**: Keywords used to find articles
- **Related Articles**: Up to 5 articles with:
  - Title (clickable link)
  - Source name
  - Publication date
  - Description preview

Example output:
```
🔍 Source Verification Results
Sources Found: 5
Reliability Score: 100%

📰 Related Articles
1. "Breaking News Update"
   Source: Reuters | Published: 2024-01-15
   "Major development in international relations..."
   Read More →
```

---

## 🎨 What Each Feature Does

### **Gemini AI Analysis**
- Uses Google's advanced AI model (Gemini Pro)
- Analyzes article for:
  - Factual accuracy
  - Source credibility
  - Evidence quality
  - Emotional manipulation
  - Logical fallacies
  - Red flags
- Provides independent verdict with reasoning

### **Web Source Verification**
- Searches GNews for related articles
- Checks if the story is corroborated by trusted sources
- Shows source names and publication dates
- Calculates reliability score:
  - **100%**: Multiple trusted sources (Reuters, BBC, etc.)
  - **75%**: One trusted source found
  - **60%**: General news sources found
  - **30%**: No sources found (potential red flag)

---

## 💡 Tips for Best Results

1. **Full Articles Work Best**: Paste the complete article (500+ characters)
2. **Enable Both Features**: Use Gemini AI + Web Sources for maximum accuracy
3. **Check Multiple Signals**: Compare ML prediction, Gemini analysis, and web sources
4. **No Sources = Suspicious**: If no related articles found, the story might be fabricated
5. **Gemini Reasoning**: Read the AI's reasoning to understand the verdict

---

## 🔍 Example Workflow

1. **Copy a news article** from any website
2. **Open http://localhost:8504**
3. **Click "Analyze Article"** in sidebar
4. **Enable** "Use Gemini AI" ✅
5. **Enable** "Verify Web Sources" ✅
6. **Paste** the article text
7. **Click "🔍 ANALYZE NOW"**
8. **Review** all three sections:
   - ML Model verdict
   - Gemini AI analysis
   - Web source verification

---

## 📊 Other Pages

### 🏠 Dashboard
- View system statistics
- Feature showcase
- Quick metrics

### 📦 Bulk Analysis
- Upload CSV file with multiple articles
- Batch process hundreds of articles
- Download results

### 📈 Statistics
- Performance charts
- Historical data
- Trends analysis

### ℹ️ About
- System information
- Technology stack
- Model details

---

## ⚡ Quick Troubleshooting

### "Gemini API Error"
- Check your internet connection
- Verify the API key is valid
- You may have hit rate limits (60 requests/minute free tier)

### "GNews API Error: 403"
- You may have exceeded the daily limit (100 requests/day)
- Wait 24 hours for limit reset
- Check if API key is still valid

### "No related articles found"
- This is normal for very recent or niche stories
- Could indicate a fabricated story
- Try analyzing a different article

### App won't load
- Refresh the page
- Clear browser cache
- Restart the app: Press Ctrl+C in terminal, then run again

---

## 🎯 API Usage Limits

**Gemini API** (Free Tier):
- 60 requests per minute
- Each analysis = 1 request

**GNews API** (Free Tier):
- 100 requests per day
- Each analysis = 1 request

**Total**: You can analyze ~100 articles per day with both features enabled.

---

## 🔐 Security Notes

- API keys are stored directly in the code (app_complete.py)
- Keys are NOT sent to any third party except Google and GNews
- Article text is sent to APIs for analysis
- No personal data is collected
- Do not share sensitive/confidential articles

---

## 📞 Support

If you encounter issues:
1. Check the terminal/console for error messages
2. Verify internet connection
3. Test with a different article
4. Restart the app

**Your app is fully configured and ready to use!** 🎉

Open **http://localhost:8504** and start analyzing! 🚀
