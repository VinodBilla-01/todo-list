import streamlit as st
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# App configuration
st.set_page_config(
    page_title="TaskFlow Pro",
    page_icon="✅",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load Custom CSS
def load_css():
    try:
        with open("assets/style.css", "r") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        pass

load_css()

# Import auth utils after session setup
from utils.auth import is_authenticated

# Initialize session state for navigation if not exists
if "current_page" not in st.session_state:
    st.session_state["current_page"] = "login"

# Navigation function
def navigate_to(page_name):
    st.session_state["current_page"] = page_name
    st.rerun()

# Import pages
from pages import login, register, dashboard, tasks, profile

# Main Router
def main():
    # If authenticated, show main app navigation
    if is_authenticated():
        # Sidebar Navigation
        with st.sidebar:
            st.title("✅ TaskFlow Pro")
            st.write(f"Welcome, **{st.session_state.get('username', 'User')}**")
            st.divider()
            
            from streamlit_option_menu import option_menu
            
            # Use option_menu for better UI
            selected = option_menu(
                menu_title="Main Menu",
                options=["Dashboard", "Tasks", "Profile", "Logout"],
                icons=["house", "list-check", "person", "box-arrow-right"],
                menu_icon="cast",
                default_index=["Dashboard", "Tasks", "Profile", "Logout"].index(
                    st.session_state["current_page"] if st.session_state["current_page"] in ["Dashboard", "Tasks", "Profile"] else "Dashboard"
                ),
                styles={
                    "container": {"padding": "0!important", "background-color": "transparent"},
                    "icon": {"color": "orange", "font-size": "18px"}, 
                    "nav-link": {"font-size": "16px", "text-align": "left", "margin":"0px", "--hover-color": "#eee"},
                    "nav-link-selected": {"background-color": "#4361ee"},
                }
            )
            
            if selected == "Logout":
                from utils.auth import logout_user
                logout_user()
                navigate_to("login")
            elif selected != st.session_state.get("current_page"):
                # Only navigate if the page actually changed to prevent loops
                if st.session_state.get("current_page") not in ["login", "register"] or selected != "Dashboard":
                    st.session_state["current_page"] = selected
                    st.rerun()

        # Render selected page
        if st.session_state["current_page"] == "Dashboard":
            dashboard.render()
        elif st.session_state["current_page"] == "Tasks":
            tasks.render()
        elif st.session_state["current_page"] == "Profile":
            profile.render()
        else:
            dashboard.render() # default fallback
            
    # Not authenticated, show login/register
    else:
        if st.session_state["current_page"] == "register":
            register.render(navigate_to)
        else:
            login.render(navigate_to)

if __name__ == "__main__":
    main()
