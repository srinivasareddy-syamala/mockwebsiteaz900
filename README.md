# AZ-900 Mock Test Platform

An enterprise-level Streamlit web application for practicing Azure Fundamentals (AZ-900) certification exam.

## Features

✨ **Interactive Quiz Interface**
- 100 multiple-choice questions
- 5 comprehensive topics (20 questions each)
- Real-time progress tracking
- Progress bar visualization

⏱️ **Time Management**
- 100-minute exam timer
- Live countdown display
- Warning alerts when time is running low
- Time efficiency metrics

✅ **Answer Verification**
- Instant feedback on answers
- Display correct answers
- Detailed explanations (when available)
- Visual indicators for correct/incorrect answers

📊 **Comprehensive Analytics**
- Final score and percentage
- Topic-wise performance breakdown
- Time analysis and efficiency
- Performance benchmarking
- Detailed answer review with filtering

🎨 **Enterprise-Level Design**
- Modern, clean UI
- Responsive layout
- Professional color scheme
- Accessibility optimized

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Steps

1. **Clone/Download the project**
   ```bash
   cd mocksite
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Prepare question data** (if needed)
   ```bash
   python parse_questions.py
   ```

## Usage

### Running the Application

```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

## Project Structure

```
mocksite/
├── app.py                      # Main Streamlit application
├── parse_questions.py          # Question parser script
├── dashboard.py                # Dashboard utilities
├── requirements.txt            # Python dependencies
├── questions_data.json         # Parsed questions data
└── README.md                   # This file
```

## Features Guide

### 1. Home Page
- Welcome screen with exam details
- Quick statistics
- Instructions for taking the quiz

### 2. Quiz Interface
- One question at a time
- Multiple-choice options (A, B, C, D)
- Topic navigation in sidebar
- Question counter and progress bar
- Real-time timer

### 3. Answer Review
- Immediate feedback on submission
- Correct/incorrect indication
- Explanation display
- Color-coded responses

### 4. Results Dashboard
- Final score and percentage
- Visual performance gauge
- Topic-wise breakdown
- Detailed answer review
- Answer filtering options

## Quiz Topics

1. **Cloud Concepts** (Questions 1-20)
   - Cloud computing basics
   - Deployment models
   - Elasticity and scalability
   - SaaS, PaaS, IaaS models

2. **Core Azure Services** (Questions 21-40)
   - Regions and Availability Zones
   - Compute services (VMs, Functions, App Service)
   - Storage services (Blob, Files, Queue)
   - Networking and load balancing
   - Container services (AKS)

3. **Security, Identity & Compliance** (Questions 41-60)
   - Azure AD and identity management
   - MFA and security features
   - RBAC and access control
   - Encryption and data protection
   - Compliance and governance

4. **Azure Pricing, SLA & Lifecycle** (Questions 61-80)
   - Pricing models
   - TCO and Pricing calculators
   - SLA guarantees
   - Service lifecycle

5. **Azure Management & Monitoring** (Questions 81-100)
   - Azure Portal and CLI
   - Monitoring and logging
   - Resource management
   - Backup and disaster recovery
   - DevOps and automation

## Exam Rules

- **Duration:** 100 minutes
- **Questions:** 100 multiple-choice
- **Passing Score:** Typically 70% (70/100)
- **Format:** Timed exam with instant feedback
- **Retakes:** Available after completion

## Tips for Success

1. **Time Management**
   - Average 1 minute per question
   - Skip difficult questions initially
   - Review remaining questions at the end

2. **Question Strategy**
   - Read the full question carefully
   - Eliminate obviously wrong answers
   - Look for key terms and concepts

3. **After the Exam**
   - Review all incorrect answers
   - Study the explanations thoroughly
   - Identify weak topic areas
   - Retake to improve score

## Technical Stack

- **Frontend:** Streamlit
- **Visualization:** Plotly
- **Data Processing:** Pandas
- **Language:** Python 3.8+

## Browser Compatibility

- Chrome/Chromium (Latest)
- Firefox (Latest)
- Safari (Latest)
- Edge (Latest)

## Troubleshooting

### Issue: Questions not loading
**Solution:** Ensure `questions_data.json` exists. Run `python parse_questions.py`

### Issue: Timer not working
**Solution:** Check system time. Restart the application.

### Issue: Slow performance
**Solution:** 
- Close unnecessary browser tabs
- Clear browser cache
- Restart the Streamlit server

## Performance Tips

1. Use a modern web browser
2. Ensure stable internet connection
3. Use a device with adequate RAM (4GB+)
4. Close background applications

## Keyboard Shortcuts

- **Tab:** Navigate between questions
- **Enter:** Submit answer
- **Ctrl+R:** Refresh page

## Data Privacy

- All quiz data is stored locally in browser session
- No external data transmission
- No user tracking or analytics
- Quiz results available only during current session

## Support

For issues or questions:
1. Check this README
2. Review the in-app help section
3. Restart the application
4. Verify Python and dependencies are correctly installed

## License

This project is provided as-is for educational purposes.

## Version

**Version:** 1.0.0  
**Last Updated:** December 2024

## Roadmap

- [ ] Add more detailed explanations
- [ ] Implement user accounts and progress saving
- [ ] Add more question types (scenario-based)
- [ ] Mobile app version
- [ ] Dark mode theme
- [ ] Multiple language support

## Contributing

Contributions and improvements are welcome!

---

**Good luck with your AZ-900 exam! 🚀**
