# Quick Start Guide - AZ-900 Mock Test Platform

## Setup Instructions

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Application
#### Option A: Windows (Using Batch File)
```bash
run.bat
```

#### Option B: Linux/Mac (Using Shell Script)
```bash
bash run.sh
```

#### Option C: Direct Command
```bash
streamlit run app.py
```

The app will automatically open at `http://localhost:8501`

## System Requirements

- **Python:** 3.8 or higher
- **RAM:** 2GB minimum, 4GB recommended
- **Browser:** Chrome, Firefox, Safari, or Edge (latest versions)
- **Internet:** Optional (works offline)

## Troubleshooting

### Issue: Python not found
- Install Python from https://www.python.org
- Make sure to check "Add Python to PATH" during installation

### Issue: Permissions Denied
- For Windows: Run Command Prompt as Administrator
- For Linux/Mac: Use `chmod +x run.sh && ./run.sh`

### Issue: Port 8501 already in use
```bash
streamlit run app.py --server.port=8502
```

## Features

✅ **100 Multiple Choice Questions**
- 5 topics, 20 questions each
- Full AZ-900 curriculum coverage

⏱️ **100-Minute Timer**
- Real-time countdown
- Automatic exam completion

📊 **Comprehensive Analytics**
- Overall score with percentage
- Topic-wise breakdown
- Performance insights

✅ **Instant Feedback**
- Show correct answers immediately
- Display explanations
- Review wrong answers

🎨 **Professional UI**
- Modern, clean design
- Responsive layout
- Enterprise-grade styling

## Usage Tips

1. **Start the Quiz** - Click "Start Quiz" button on home page
2. **Answer Questions** - Click on any option (A, B, C, D)
3. **Navigate** - Use sidebar buttons or Next/Previous arrows
4. **Review** - Check explanations after submitting
5. **Submit** - Complete all questions to get your score
6. **View Results** - See detailed analytics and performance breakdown

## File Descriptions

- `app.py` - Main Streamlit application
- `parse_questions.py` - Parses questions from text file
- `dashboard.py` - Analytics dashboard components
- `questions_data.json` - Structured question data
- `requirements.txt` - Python dependencies
- `run.bat` - Windows launcher
- `run.sh` - Linux/Mac launcher

## Support

For detailed information, see `README.md`

## Version Info

**Version:** 1.0.0  
**Created:** December 2024  
**Platform:** Streamlit Web App

Good luck with your AZ-900 exam! 🚀
