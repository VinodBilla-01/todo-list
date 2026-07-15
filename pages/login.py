import streamlit as st
from utils.auth import login_user

def render(navigate_to):
    st.markdown("<h1 style='text-align: center; color: #4361ee;'>TaskFlow Pro</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #6c757d;'>Manage your tasks efficiently and beautifully.</p>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("<div class='animated-element' style='background: white; padding: 2rem; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);'>", unsafe_allow_html=True)
        st.subheader("Login to your account")
        
        with st.form("login_form"):
            email = st.text_input("Email Address", placeholder="name@example.com")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Sign In", use_container_width=True)
            
            if submitted:
                if not email or not password:
                    st.error("Please enter both email and password.")
                else:
                    if login_user(email, password):
                        st.success("Login successful! Redirecting...")
                        navigate_to("Dashboard")
                    else:
                        st.error("Invalid email or password.")
                        
        st.markdown("</div>", unsafe_allow_html=True)
        st.write("")
        st.markdown("<div style='text-align: center;'>Don't have an account?</div>", unsafe_allow_html=True)
        if st.button("Create an Account", use_container_width=True):
            navigate_to("register")
