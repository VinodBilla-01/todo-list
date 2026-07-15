import streamlit as st
from utils.database import get_user_by_id, update_user
from utils.auth import hash_password, verify_password

def render():
    st.title("User Profile")
    
    user_id = st.session_state.get("user_id")
    user = get_user_by_id(user_id)
    
    if not user:
        st.error("User not found.")
        return
        
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Profile Information")
        with st.form("profile_form"):
            new_username = st.text_input("Full Name", value=user.get("username", ""))
            # Email usually shouldn't be changed easily, but we'll allow it for demo
            new_email = st.text_input("Email Address", value=user.get("email", ""), disabled=True, help="Email cannot be changed currently.")
            
            submitted = st.form_submit_button("Update Profile")
            if submitted:
                if not new_username.strip():
                    st.error("Name cannot be empty.")
                else:
                    if update_user(user_id, {"username": new_username}):
                        st.session_state["username"] = new_username
                        st.success("Profile updated successfully!")
                        st.rerun()
                    else:
                        st.error("Failed to update profile.")
                        
        # Account Info
        st.write("---")
        st.write(f"**Account created:** {user.get('created_at', 'Unknown').split('T')[0]}")
        st.write(f"**Account ID:** {user.get('id')}")
        
    with col2:
        st.subheader("Security")
        with st.form("password_form"):
            current_password = st.text_input("Current Password", type="password")
            new_password = st.text_input("New Password", type="password")
            confirm_new_password = st.text_input("Confirm New Password", type="password")
            
            pass_submitted = st.form_submit_button("Change Password")
            if pass_submitted:
                if not verify_password(current_password, user.get("password")):
                    st.error("Current password is incorrect.")
                elif new_password != confirm_new_password:
                    st.error("New passwords do not match.")
                elif len(new_password) < 8:
                    st.error("New password must be at least 8 characters.")
                else:
                    if update_user(user_id, {"password": hash_password(new_password)}):
                        st.success("Password changed successfully!")
                    else:
                        st.error("Failed to change password.")
