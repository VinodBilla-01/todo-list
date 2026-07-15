import streamlit as st
from datetime import date
from utils.database import get_user_tasks
from utils.helpers import calculate_stats
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

def render():
    st.title("Dashboard")
    
    # Get user tasks
    user_id = st.session_state.get("user_id")
    tasks = get_user_tasks(user_id)
    
    # Header with Date and Welcome
    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown(f"### Hello, {st.session_state.get('username')}! 👋")
        st.markdown("Here's an overview of your tasks.")
    with col2:
        st.markdown(f"<div style='text-align: right; font-size: 1.2rem; color: #6c757d;'>{date.today().strftime('%A, %B %d, %Y')}</div>", unsafe_allow_html=True)
        
    st.markdown("<hr>", unsafe_allow_html=True)
    
    # Metrics
    stats = calculate_stats(tasks)
    
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{stats['total']}</div>
            <div class="metric-label">Total Tasks</div>
        </div>
        """, unsafe_allow_html=True)
    with m2:
        st.markdown(f"""
        <div class="metric-card success">
            <div class="metric-value">{stats['completed']}</div>
            <div class="metric-label">Completed</div>
        </div>
        """, unsafe_allow_html=True)
    with m3:
        st.markdown(f"""
        <div class="metric-card info">
            <div class="metric-value">{stats['pending']}</div>
            <div class="metric-label">Pending</div>
        </div>
        """, unsafe_allow_html=True)
    with m4:
        st.markdown(f"""
        <div class="metric-card warning">
            <div class="metric-value">{stats['high_priority']}</div>
            <div class="metric-label">High Priority</div>
        </div>
        """, unsafe_allow_html=True)
        
    st.write("")
    
    # Progress Bar
    st.subheader("Overall Progress")
    st.progress(int(stats['completion_rate']))
    st.markdown(f"<div style='text-align: right; color: #6c757d;'>{stats['completion_rate']:.1f}% Completed</div>", unsafe_allow_html=True)
    
    st.write("")
    
    # Charts
    if stats['total'] > 0:
        c1, c2 = st.columns(2)
        
        with c1:
            st.subheader("Tasks by Status")
            # Donut chart for status
            status_counts = {"Completed": stats['completed'], "Pending": stats['pending']}
            fig1 = px.pie(
                names=list(status_counts.keys()), 
                values=list(status_counts.values()), 
                hole=0.4,
                color=list(status_counts.keys()),
                color_discrete_map={"Completed": "#4bb543", "Pending": "#4361ee"}
            )
            fig1.update_layout(margin=dict(t=0, b=0, l=0, r=0), showlegend=True)
            st.plotly_chart(fig1, use_container_width=True)
            
        with c2:
            st.subheader("Tasks by Category")
            # Bar chart for categories
            df = pd.DataFrame(tasks)
            if not df.empty and "category" in df.columns:
                cat_counts = df['category'].value_counts().reset_index()
                cat_counts.columns = ['Category', 'Count']
                fig2 = px.bar(
                    cat_counts, x='Category', y='Count',
                    color='Category',
                    color_discrete_sequence=px.colors.qualitative.Pastel
                )
                fig2.update_layout(margin=dict(t=0, b=0, l=0, r=0), showlegend=False)
                st.plotly_chart(fig2, use_container_width=True)
    else:
        st.info("No tasks available to show statistics. Go to the Tasks page to add some!")
        
    # Recent Tasks
    st.subheader("Recent Activity")
    if tasks:
        # Sort by updated_at descending
        recent_tasks = sorted(tasks, key=lambda x: x.get('updated_at', ''), reverse=True)[:3]
        for task in recent_tasks:
            status_color = "#4bb543" if task['status'] == 'Completed' else "#4361ee"
            st.markdown(f"""
            <div style="padding: 10px; border-left: 4px solid {status_color}; background-color: {'#1e1e1e' if st.get_option('theme.base') == 'dark' else '#f8f9fa'}; margin-bottom: 10px; border-radius: 0 8px 8px 0;">
                <strong>{task['title']}</strong> - <span style="color: #6c757d; font-size: 0.9em;">{task['status']}</span>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.write("No recent activity.")
