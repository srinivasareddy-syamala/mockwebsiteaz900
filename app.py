import streamlit as st
import json
import os
import pandas as pd
from datetime import datetime, timedelta
import plotly.graph_objects as go
import plotly.express as px
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="AZ-900 Mock Test",
    page_icon="☁️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for enterprise-level styling
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stMetric {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
    }
    .question-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 1rem;
        color: white;
        margin: 1rem 0;
    }
    .option-button {
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 0.5rem;
        border: 2px solid #ddd;
        cursor: pointer;
        transition: all 0.3s;
    }
    .option-button:hover {
        border-color: #667eea;
        background-color: #f0f2f6;
    }
    .option-button.selected {
        background-color: #667eea;
        color: white;
        border-color: #667eea;
    }
    .option-button.correct {
        background-color: #28a745;
        color: white;
        border-color: #28a745;
    }
    .option-button.incorrect {
        background-color: #dc3545;
        color: white;
        border-color: #dc3545;
    }
    .explanation-box {
        background-color: #e7f3ff;
        border-left: 4px solid #2196F3;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 0.5rem;
    }
    .success-message {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    .error-message {
        background-color: #f8d7da;
        border: 1px solid #f5c6cb;
        color: #721c24;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    .progress-section {
        margin: 2rem 0;
    }
    .timer-warning {
        color: #ff6b6b;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# Load questions data
@st.cache_resource
def load_questions():
    """Load questions from JSON file"""
    current_dir = Path(__file__).parent
    json_file = current_dir / 'questions_data.json'
    with open(json_file, 'r', encoding='utf-8') as f:
        return json.load(f)

# Initialize session state
def initialize_session():
    """Initialize session variables"""
    if 'quiz_started' not in st.session_state:
        st.session_state.quiz_started = False
    if 'current_question' not in st.session_state:
        st.session_state.current_question = 0
    if 'answers' not in st.session_state:
        st.session_state.answers = {}
    if 'start_time' not in st.session_state:
        st.session_state.start_time = None
    if 'quiz_completed' not in st.session_state:
        st.session_state.quiz_completed = False
    if 'show_explanation' not in st.session_state:
        st.session_state.show_explanation = {}

def calculate_time_remaining():
    """Calculate remaining time for the quiz"""
    if st.session_state.start_time is None:
        return 100 * 60  # 100 minutes in seconds
    elapsed = (datetime.now() - st.session_state.start_time).total_seconds()
    remaining = max(0, (100 * 60) - elapsed)
    return remaining

def format_time(seconds):
    """Format seconds into MM:SS format"""
    minutes = int(seconds) // 60
    secs = int(seconds) % 60
    return f"{minutes:02d}:{secs:02d}"

def start_quiz():
    """Start the quiz"""
    st.session_state.quiz_started = True
    st.session_state.start_time = datetime.now()
    st.session_state.current_question = 0
    st.session_state.answers = {}
    st.session_state.quiz_completed = False
    st.session_state.show_explanation = {}

def submit_answer(question_number, selected_answer):
    """Submit an answer for a question"""
    st.session_state.answers[question_number] = selected_answer

def calculate_score(questions_data):
    """Calculate quiz score and statistics"""
    score = 0
    total = len(questions_data['topics']) * 20
    topic_scores = {}
    
    for topic in questions_data['topics']:
        topic_correct = 0
        for question in topic['questions']:
            q_num = question['number']
            correct_answer = question['correct_answer']
            if q_num in st.session_state.answers:
                if st.session_state.answers[q_num] == correct_answer:
                    score += 1
                    topic_correct += 1
        topic_scores[topic['name']] = {
            'correct': topic_correct,
            'total': len(topic['questions']),
            'percentage': (topic_correct / len(topic['questions'])) * 100
        }
    
    return score, total, topic_scores

# Main app
def main():
    initialize_session()
    questions_data = load_questions()
    
    # Header
    col1, col2, col3 = st.columns([2, 1, 1])
    with col1:
        st.markdown("# ☁️ AZ-900 Mock Test Platform")
        st.markdown("*Professional Azure Fundamentals Practice Exam*")
    
    with col3:
        if st.session_state.quiz_started and not st.session_state.quiz_completed:
            remaining = calculate_time_remaining()
            if remaining <= 0:
                st.session_state.quiz_completed = True
                st.session_state.current_question = 99
            
            # Color code timer based on remaining time
            if remaining < 10 * 60:  # Less than 10 minutes
                st.markdown(f'<div class="timer-warning">⏱️ {format_time(remaining)}</div>', unsafe_allow_html=True)
            else:
                st.metric("Time Remaining", format_time(remaining))
    
    # Sidebar navigation
    with st.sidebar:
        st.markdown("## 📋 Navigation")
        
        if not st.session_state.quiz_started:
            st.markdown("### Welcome to AZ-900 Mock Test")
            st.markdown("""
            **Features:**
            - 100 multiple-choice questions
            - 5 topics (20 questions each)
            - 100-minute timer
            - Instant feedback with explanations
            - Performance dashboard
            - Progress tracking
            """)
            
            if st.button("🚀 Start Quiz", key="start_btn", use_container_width=True):
                start_quiz()
                st.rerun()
        else:
            st.markdown(f"### Question {st.session_state.current_question + 1} of 100")
            
            # Progress bar
            progress = (st.session_state.current_question + 1) / 100
            st.progress(progress)
            
            # Topic selector
            st.markdown("### Jump to Topic")
            for topic in questions_data['topics']:
                start_q = (topic['id'] - 1) * 20
                end_q = topic['id'] * 20
                if st.button(f"{topic['name']} ({start_q + 1}-{end_q})"):
                    st.session_state.current_question = start_q
                    st.rerun()
            
            # Quick stats
            st.markdown("### Quick Stats")
            answered = len(st.session_state.answers)
            st.metric("Questions Answered", f"{answered}/100")
            
            # Navigation buttons
            col1, col2 = st.columns(2)
            with col1:
                if st.session_state.current_question > 0:
                    if st.button("⬅️ Previous"):
                        st.session_state.current_question -= 1
                        st.rerun()
            with col2:
                if st.session_state.current_question < 99:
                    if st.button("Next ➡️"):
                        st.session_state.current_question += 1
                        st.rerun()
                else:
                    if st.button("📊 Submit Exam"):
                        st.session_state.quiz_completed = True
                        st.rerun()
    
    # Main content area
    if not st.session_state.quiz_started:
        show_home_page()
    elif st.session_state.quiz_completed:
        show_results_page(questions_data)
    else:
        show_quiz_page(questions_data)

def show_home_page():
    """Display home page"""
    st.markdown("---")
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### 📚 About AZ-900
        The Azure Fundamentals (AZ-900) exam measures your knowledge of:
        - Cloud concepts
        - Core Azure services
        - Security and compliance
        - Pricing and support
        - Azure governance and management
        """)
    
    with col2:
        st.markdown("""
        ### ✅ Exam Details
        - **Duration:** 100 minutes
        - **Questions:** 100 multiple-choice
        - **Passing Score:** Typically 700/1000
        - **Topics:** 5 major areas
        - **Format:** Interactive with instant feedback
        """)
    
    st.markdown("---")
    st.markdown("### 🎯 How to Use This Platform")
    
    with st.expander("📖 Instructions", expanded=True):
        st.markdown("""
        1. **Start Quiz:** Click the "Start Quiz" button to begin
        2. **Answer Questions:** Select your answer for each question
        3. **Review:** Check explanations after submitting
        4. **Navigate:** Use sidebar buttons or navigation arrows
        5. **Submit:** Complete all questions and submit your exam
        6. **Review Results:** See your score and detailed analytics
        """)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Questions", "100")
    with col2:
        st.metric("Time Limit", "100 min")
    with col3:
        st.metric("Topics", "5")

def show_quiz_page(questions_data):
    """Display quiz page with current question"""
    # Get all questions in order
    all_questions = []
    for topic in questions_data['topics']:
        all_questions.extend(topic['questions'])
    
    current_q = all_questions[st.session_state.current_question]
    q_num = current_q['number']
    
    # Progress bar
    progress = (st.session_state.current_question + 1) / 100
    st.progress(progress)
    
    # Question header
    col1, col2, col3 = st.columns([3, 1, 1])
    with col1:
        st.markdown(f"### Question {st.session_state.current_question + 1}")
    with col3:
        answered_color = "🟢" if q_num in st.session_state.answers else "⚪"
        st.markdown(f"### {answered_color} Status")
    
    # Question text
    st.markdown(f"""
    <div class="question-container">
        <h3>{current_q['text']}</h3>
    </div>
    """, unsafe_allow_html=True)
    
    # Determine question type (cycle through types for variety)
    question_type = q_num % 3  # 0=multiple choice, 1=dropdown, 2=drag and drop
    
    if question_type == 0:
        show_multiple_choice(current_q, q_num)
    elif question_type == 1:
        show_dropdown_question(current_q, q_num)
    else:
        show_drag_drop_question(current_q, q_num)

def show_multiple_choice(current_q, q_num):
    """Display multiple choice question"""
    st.markdown("### Select your answer:")
    
    for option in current_q['options']:
        letter = option['letter']
        text = option['text']
        
        # Determine if this option is selected
        is_selected = q_num in st.session_state.answers and st.session_state.answers[q_num] == letter
        
        # Create button with styling
        button_class = "selected" if is_selected else ""
        button_style = f'<button class="option-button {button_class}">{letter}. {text}</button>'
        
        if st.button(f"{letter}. {text}", key=f"option_{q_num}_{letter}", use_container_width=True):
            submit_answer(q_num, letter)
            st.session_state.show_explanation[q_num] = True
            st.rerun()
    
    # Show explanation if answered
    show_answer_feedback(current_q, q_num)

def show_dropdown_question(current_q, q_num):
    """Display dropdown/select question"""
    st.markdown("### Choose the correct answer from the dropdown:")
    
    options_list = [option['text'] for option in current_q['options']]
    option_letters = [option['letter'] for option in current_q['options']]
    
    # Get current selection if exists
    current_selection = None
    if q_num in st.session_state.answers:
        idx = option_letters.index(st.session_state.answers[q_num])
        current_selection = options_list[idx]
    
    selected = st.selectbox(
        "Select an option:",
        options=options_list,
        index=options_list.index(current_selection) if current_selection else 0,
        key=f"dropdown_{q_num}",
        label_visibility="collapsed"
    )
    
    if selected:
        # Find corresponding letter
        idx = options_list.index(selected)
        letter = option_letters[idx]
        submit_answer(q_num, letter)
        st.session_state.show_explanation[q_num] = True
    
    # Show explanation if answered
    show_answer_feedback(current_q, q_num)

def show_drag_drop_question(current_q, q_num):
    """Display drag-and-drop simulation question"""
    st.markdown("### Match the answer (Click buttons in order):")
    st.info("💡 Click each option button below in the order you think is correct. Your first click is selected as the answer.")
    
    col1, col2 = st.columns(2)
    
    # Create buttons for each option
    with col1:
        st.markdown("**Available Options:**")
        for i, option in enumerate(current_q['options']):
            letter = option['letter']
            text = option['text'][:40] + "..." if len(option['text']) > 40 else option['text']
            
            # Highlight selected option
            is_selected = q_num in st.session_state.answers and st.session_state.answers[q_num] == letter
            button_color = "🟢 " if is_selected else "⬜ "
            
            if st.button(f"{button_color}{letter}. {text}", key=f"drag_{q_num}_{letter}"):
                submit_answer(q_num, letter)
                st.session_state.show_explanation[q_num] = True
                st.rerun()
    
    with col2:
        st.markdown("**Your Selection:**")
        if q_num in st.session_state.answers:
            selected_letter = st.session_state.answers[q_num]
            # Find the selected option text
            for option in current_q['options']:
                if option['letter'] == selected_letter:
                    st.success(f"✅ You selected: **{selected_letter}**")
                    st.write(option['text'])
                    break
        else:
            st.warning("👆 Click an option above to select it")
    
    # Show explanation if answered
    show_answer_feedback(current_q, q_num)

def show_answer_feedback(current_q, q_num):
    """Show feedback for any question type"""
    if q_num in st.session_state.answers:
        selected = st.session_state.answers[q_num]
        correct = current_q['correct_answer']
        
        st.markdown("---")
        
        if selected == correct:
            st.markdown("""
            <div class="success-message">
                ✅ <strong>Correct!</strong> Well done!
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="error-message">
                ❌ <strong>Incorrect.</strong> The correct answer is <strong>{correct}</strong>
            </div>
            """, unsafe_allow_html=True)
        
        # Show explanation
        st.markdown("""
        <div class="explanation-box">
        <strong>💡 Explanation:</strong><br>
        """, unsafe_allow_html=True)
        
        if current_q['explanation']:
            st.markdown(current_q['explanation'])
        else:
            st.markdown(f"""
            The correct answer is **{correct}**. 
            
            Review this concept to understand why this answer is correct and why the other options are incorrect.
            """)
        
        st.markdown("</div>", unsafe_allow_html=True)

def show_results_page(questions_data):
    """Display results and analytics page"""
    st.markdown("---")
    st.markdown("# 📊 Exam Results")
    st.markdown("---")
    
    # Calculate score
    score, total, topic_scores = calculate_score(questions_data)
    percentage = (score / total) * 100
    
    # Time calculation
    if st.session_state.start_time:
        elapsed = (datetime.now() - st.session_state.start_time).total_seconds()
        elapsed_time = format_time(elapsed)
    else:
        elapsed_time = "00:00"
    
    # Header metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Final Score", f"{score}/{total}")
    with col2:
        st.metric("Percentage", f"{percentage:.1f}%")
    with col3:
        st.metric("Time Taken", elapsed_time)
    with col4:
        passed = "✅ PASSED" if percentage >= 70 else "❌ FAILED"
        st.metric("Result", passed)
    
    st.markdown("---")
    
    # Overall performance chart
    col1, col2 = st.columns(2)
    
    with col1:
        # Score gauge
        fig = go.Figure(go.Indicator(
            mode="gauge+number+delta",
            value=percentage,
            title={'text': "Overall Score"},
            delta={'reference': 70, 'suffix': "% to pass"},
            gauge={
                'axis': {'range': [0, 100]},
                'bar': {'color': "#667eea"},
                'steps': [
                    {'range': [0, 50], 'color': "#f0f2f6"},
                    {'range': [50, 70], 'color': "#fff4e6"},
                    {'range': [70, 100], 'color': "#e8f5e9"}
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': 70
                }
            }
        ))
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Score distribution
        correct = score
        incorrect = total - score
        
        fig = go.Figure(data=[
            go.Pie(
                labels=['Correct', 'Incorrect'],
                values=[correct, incorrect],
                marker=dict(colors=['#28a745', '#dc3545']),
                hole=0.3
            )
        ])
        fig.update_layout(
            title="Answer Distribution",
            height=400
        )
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Topic-wise breakdown
    st.markdown("## 📈 Topic-Wise Performance")
    
    topic_data = []
    for topic_name, stats in topic_scores.items():
        topic_data.append({
            'Topic': topic_name,
            'Correct': stats['correct'],
            'Total': stats['total'],
            'Percentage': f"{stats['percentage']:.1f}%"
        })
    
    df_topics = pd.DataFrame(topic_data)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.dataframe(df_topics, use_container_width=True, hide_index=True)
    
    with col2:
        # Bar chart for topics
        fig = px.bar(
            df_topics,
            x='Topic',
            y=[topic_scores[t]['percentage'] for t in topic_scores.keys()],
            title="Performance by Topic",
            labels={'y': 'Score (%)', 'index': 'Topic'},
            color_discrete_sequence=['#667eea']
        )
        fig.update_layout(
            height=400,
            showlegend=False,
            xaxis_tickangle=-45
        )
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Review answers
    st.markdown("## 🔍 Review Your Answers")
    
    all_questions = []
    for topic in questions_data['topics']:
        all_questions.extend(topic['questions'])
    
    # Filter by performance
    review_filter = st.radio(
        "Filter questions:",
        ["All Questions", "Only Incorrect", "Only Correct"],
        horizontal=True
    )
    
    for q in all_questions:
        q_num = q['number']
        if q_num not in st.session_state.answers:
            continue
        
        user_answer = st.session_state.answers[q_num]
        correct_answer = q['correct_answer']
        is_correct = user_answer == correct_answer
        
        # Apply filter
        if review_filter == "Only Incorrect" and is_correct:
            continue
        if review_filter == "Only Correct" and not is_correct:
            continue
        
        # Display question review
        with st.expander(f"Q{q_num}: {q['text'][:60]}... {'✅' if is_correct else '❌'}"):
            st.markdown(f"**Question:** {q['text']}")
            st.markdown(f"**Your Answer:** {user_answer}")
            st.markdown(f"**Correct Answer:** {correct_answer}")
            
            if not is_correct:
                st.markdown(f"""
                <div class="error-message">
                    ❌ Your answer was incorrect
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="success-message">
                    ✅ Your answer was correct
                </div>
                """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Action buttons
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🔄 Retake Quiz", use_container_width=True):
            st.session_state.quiz_started = False
            st.session_state.current_question = 0
            st.session_state.answers = {}
            st.session_state.quiz_completed = False
            st.session_state.show_explanation = {}
            st.rerun()
    
    with col2:
        if st.button("📊 View Dashboard", use_container_width=True):
            st.session_state.show_dashboard = True

if __name__ == "__main__":
    main()
