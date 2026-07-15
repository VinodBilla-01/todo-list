import streamlit as st
from utils.auth import register_user
from utils.validation import validate_email, validate_password_strength

def render(navigate_to):
    st.markdown("<h1 style='text-align: center; color: #4361ee;'>TaskFlow Pro</h1>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("<div class='animated-element' style='background: white; padding: 2rem; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);'>", unsafe_allow_html=True)
        st.subheader("Create a new account")
        
        with st.form("register_form"):
            username = st.text_input("Full Name", placeholder="John Doe")
            email = st.text_input("Email Address", placeholder="name@example.com")
            password = st.text_input("Password", type="password", help="At least 8 chars, 1 uppercase, 1 lowercase, 1 digit.")
            confirm_password = st.text_input("Confirm Password", type="password")
            
            submitted = st.form_submit_button("Sign Up", use_container_width=True)
            
            if submitted:
                # Validation
                if not username or not email or not password or not confirm_password:
                    st.error("All fields are required.")
                elif not validate_email(email):
                    st.error("Please enter a valid email address.")
                elif password != confirm_password:
                    st.error("Passwords do not match.")
                else:
                    pass_check = validate_password_strength(password)
                    if not pass_check["valid"]:
                        st.error(pass_check["message"])
                    else:
                        # Attempt registration
                        success = register_user(username, email, password)
                        if success:
                            st.success("Account created successfully! You can now log in.")
                            st.balloons()
                            # Optional: auto-login or redirect
                        else:
                            st.error("Email is already registered. Please use another email or login.")
                            
        st.markdown("</div>", unsafe_allow_html=True)
        st.write("")
        st.markdown("<div style='text-align: center;'>Already have an account?</div>", unsafe_allow_html=True)
        if st.button("Back to Login", use_container_width=True):
            navigate_to("login")
