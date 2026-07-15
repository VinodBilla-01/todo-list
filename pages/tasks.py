import streamlit as st
import uuid
from datetime import datetime
from utils.database import get_user_tasks, add_task, update_task, delete_task
from utils.helpers import get_priority_color, get_status_color, export_tasks_to_csv, import_tasks_from_csv
import pandas as pd

def render():
    st.title("Task Management")
    
    user_id = st.session_state.get("user_id")
    
    # Tabs for different views
    tab1, tab2, tab3 = st.tabs(["📋 My Tasks", "➕ Add Task", "⚙️ Import/Export"])
    
    with tab2:
        st.subheader("Create a New Task")
        with st.form("add_task_form"):
            col1, col2 = st.columns(2)
            with col1:
                title = st.text_input("Task Title *")
                category = st.selectbox("Category", ["Personal", "Work", "Study", "Shopping", "Health", "Others"])
            with col2:
                priority = st.selectbox("Priority", ["Low", "Medium", "High"], index=1)
                due_date = st.date_input("Due Date")
                
            description = st.text_area("Description (Optional)")
            
            submitted = st.form_submit_button("Add Task", type="primary")
            if submitted:
                if not title.strip():
                    st.error("Task title is required.")
                else:
                    new_task = {
                        "id": str(uuid.uuid4()),
                        "user_id": user_id,
                        "title": title.strip(),
                        "description": description.strip(),
                        "priority": priority,
                        "due_date": due_date.isoformat(),
                        "category": category,
                        "status": "Pending",
                        "created_at": datetime.now().isoformat(),
                        "updated_at": datetime.now().isoformat()
                    }
                    if add_task(new_task):
                        st.success("Task added successfully!")
                        st.rerun()
                    else:
                        st.error("Failed to add task.")
                        
    with tab1:
        # Controls (Search, Filter, Sort)
        ctrl1, ctrl2, ctrl3 = st.columns([2, 1, 1])
        with ctrl1:
            search_query = st.text_input("🔍 Search tasks", placeholder="Type to search...", label_visibility="collapsed")
        with ctrl2:
            filter_status = st.selectbox("Filter", ["All", "Pending", "Completed", "High Priority"], label_visibility="collapsed")
        with ctrl3:
            sort_by = st.selectbox("Sort by", ["Created Date", "Due Date", "Priority"], label_visibility="collapsed")
            
        st.markdown("<hr style='margin-top: 0.5rem; margin-bottom: 1.5rem;'>", unsafe_allow_html=True)
        
        # Fetch and process tasks
        tasks = get_user_tasks(user_id)
        
        # Apply Search
        if search_query:
            tasks = [t for t in tasks if search_query.lower() in t.get('title', '').lower() or search_query.lower() in t.get('description', '').lower()]
            
        # Apply Filter
        if filter_status == "Pending":
            tasks = [t for t in tasks if t.get('status') == "Pending"]
        elif filter_status == "Completed":
            tasks = [t for t in tasks if t.get('status') == "Completed"]
        elif filter_status == "High Priority":
            tasks = [t for t in tasks if t.get('priority') == "High" and t.get('status') == "Pending"]
            
        # Apply Sort
        if sort_by == "Due Date":
            tasks = sorted(tasks, key=lambda x: x.get('due_date', '9999-12-31'))
        elif sort_by == "Priority":
            priority_map = {"High": 1, "Medium": 2, "Low": 3}
            tasks = sorted(tasks, key=lambda x: priority_map.get(x.get('priority'), 99))
        else: # Created Date
            tasks = sorted(tasks, key=lambda x: x.get('created_at', ''), reverse=True)
            
        # Display Tasks
        if not tasks:
            st.info("No tasks found matching your criteria.")
        else:
            for task in tasks:
                # Determine colors and styles based on theme and status
                priority_color = get_priority_color(task['priority'])
                status_color = get_status_color(task['status'])
                
                is_completed = task['status'] == 'Completed'
                opacity = "0.7" if is_completed else "1"
                text_decoration = "line-through" if is_completed else "none"
                
                # Use standard st containers instead of custom HTML cards for better interactivity
                with st.container(border=True):
                    col_title, col_actions = st.columns([3, 1])
                    with col_title:
                        st.markdown(f"#### <span style='opacity: {opacity}; text-decoration: {text_decoration};'>{task['title']}</span>", unsafe_allow_html=True)
                        st.markdown(f"<span class='badge badge-priority-{task['priority'].lower()}'>{task['priority']}</span> <span class='badge badge-category'>{task['category']}</span>", unsafe_allow_html=True)
                        if task['description']:
                            st.markdown(f"<p class='task-desc' style='opacity: {opacity};'>{task['description']}</p>", unsafe_allow_html=True)
                        st.caption(f"📅 Due: {task.get('due_date', 'N/A')}")
                        
                    with col_actions:
                        # Actions
                        toggle_label = "Undo" if is_completed else "Complete"
                        if st.button(f"{toggle_label} {task['id'][:4]}", key=f"toggle_{task['id']}", use_container_width=True):
                            new_status = "Pending" if is_completed else "Completed"
                            update_task(task['id'], user_id, {"status": new_status, "updated_at": datetime.now().isoformat()})
                            st.rerun()
                            
                        # Expander for Edit/Delete to save space
                        with st.expander("More Options"):
                            if st.button("Delete", key=f"del_{task['id']}", type="primary", use_container_width=True):
                                delete_task(task['id'], user_id)
                                st.rerun()

    with tab3:
        st.subheader("Data Management")
        all_tasks = get_user_tasks(user_id)
        
        c1, c2 = st.columns(2)
        with c1:
            st.write("Export your tasks to a CSV file.")
            csv_data = export_tasks_to_csv(all_tasks)
            st.download_button(
                label="Download Tasks as CSV",
                data=csv_data,
                file_name=f"taskflow_export_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )
            
        with c2:
            st.write("Import tasks from a CSV file.")
            uploaded_file = st.file_uploader("Upload CSV", type=["csv"])
            if uploaded_file is not None:
                if st.button("Import Tasks"):
                    imported = import_tasks_from_csv(uploaded_file, user_id)
                    if imported:
                        # Append to DB
                        from utils.database import load_tasks, save_tasks
                        db_tasks = load_tasks()
                        db_tasks.extend(imported)
                        save_tasks(db_tasks)
                        st.success(f"Successfully imported {len(imported)} tasks!")
                        # st.rerun()
                    else:
                        st.error("Failed to import tasks. Please check the CSV format.")
