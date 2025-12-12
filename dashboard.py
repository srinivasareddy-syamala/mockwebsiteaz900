import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime

def create_dashboard_page(results_data):
    """Create an interactive dashboard with analytics"""
    
    st.markdown("# 📊 Analytics Dashboard")
    
    # Create dashboard tabs
    tab1, tab2, tab3, tab4 = st.tabs(["Overview", "Topic Analysis", "Time Analysis", "Comparison"])
    
    with tab1:
        show_overview_dashboard(results_data)
    
    with tab2:
        show_topic_analysis(results_data)
    
    with tab3:
        show_time_analysis(results_data)
    
    with tab4:
        show_comparison_analysis(results_data)

def show_overview_dashboard(results_data):
    """Show overview metrics"""
    col1, col2, col3, col4 = st.columns(4)
    
    score = results_data.get('score', 0)
    total = results_data.get('total', 100)
    percentage = (score / total) * 100 if total > 0 else 0
    
    with col1:
        st.metric("Total Score", f"{score}/{total}")
    with col2:
        st.metric("Success Rate", f"{percentage:.1f}%")
    with col3:
        st.metric("Questions Correct", score)
    with col4:
        st.metric("Questions Wrong", total - score)
    
    st.markdown("---")
    
    # Performance gauge
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=percentage,
        title={'text': "Performance"},
        gauge={
            'axis': {'range': [0, 100]},
            'bar': {'color': "#667eea"},
            'steps': [
                {'range': [0, 50], 'color': "#ffebee"},
                {'range': [50, 70], 'color': "#fff3e0"},
                {'range': [70, 100], 'color': "#e8f5e9"}
            ],
            'threshold': {
                'line': {'color': "darkred", 'width': 4},
                'thickness': 0.75,
                'value': 70
            }
        }
    ))
    st.plotly_chart(fig, use_container_width=True)

def show_topic_analysis(results_data):
    """Show topic-wise performance"""
    topic_scores = results_data.get('topic_scores', {})
    
    if not topic_scores:
        st.info("No topic data available")
        return
    
    # Create DataFrame
    data = []
    for topic, stats in topic_scores.items():
        data.append({
            'Topic': topic,
            'Correct': stats['correct'],
            'Total': stats['total'],
            'Percentage': stats['percentage']
        })
    
    df = pd.DataFrame(data)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.dataframe(df, use_container_width=True, hide_index=True)
    
    with col2:
        # Horizontal bar chart
        fig = px.bar(
            df.sort_values('Percentage'),
            y='Topic',
            x='Percentage',
            orientation='h',
            title='Topic Performance',
            color='Percentage',
            color_continuous_scale='RdYlGn',
            range_color=[0, 100]
        )
        st.plotly_chart(fig, use_container_width=True)

def show_time_analysis(results_data):
    """Show time-related analytics"""
    
    elapsed_time = results_data.get('elapsed_time', 0)
    total_time = 100 * 60  # 100 minutes in seconds
    
    st.markdown(f"**Time Used:** {elapsed_time // 60:.0f} minutes {elapsed_time % 60:.0f} seconds")
    st.markdown(f"**Time Remaining:** {(total_time - elapsed_time) // 60:.0f} minutes")
    
    # Time utilization pie chart
    fig = go.Figure(data=[
        go.Pie(
            labels=['Used', 'Remaining'],
            values=[elapsed_time, max(0, total_time - elapsed_time)],
            marker=dict(colors=['#667eea', '#d3d3d3'])
        )
    ])
    st.plotly_chart(fig, use_container_width=True)
    
    # Average time per question
    total_questions = 100
    avg_time = elapsed_time / total_questions
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Average Time per Question", f"{avg_time:.1f} sec")
    with col2:
        st.metric("Time Efficiency", f"{(avg_time / 60) * 100:.1f}% of available")

def show_comparison_analysis(results_data):
    """Show performance comparison"""
    
    score = results_data.get('score', 0)
    total = results_data.get('total', 100)
    percentage = (score / total) * 100 if total > 0 else 0
    
    # Benchmark comparison
    st.markdown("### Performance Benchmarks")
    
    benchmarks = {
        'Your Score': percentage,
        'Passing Score (70%)': 70,
        'Good Score (80%)': 80,
        'Excellent Score (90%)': 90
    }
    
    fig = go.Figure()
    
    for label, value in benchmarks.items():
        fig.add_trace(go.Bar(
            name=label,
            x=[label],
            y=[value],
            text=[f"{value:.1f}%"],
            textposition='auto',
        ))
    
    fig.update_layout(
        title="Your Score vs Benchmarks",
        showlegend=False,
        height=400
    )
    st.plotly_chart(fig, use_container_width=True)
