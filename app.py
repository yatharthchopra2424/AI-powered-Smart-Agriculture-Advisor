import streamlit as st
import sys
import os

# Configure page
st.set_page_config(
    page_title="AgriPredict AI - Crop Yield Prediction",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Add directories to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import components
from frontend.components.ui_components import load_css, render_navbar
from frontend.pages import home, predict, analytics, about

# Load custom CSS
try:
    load_css()
except FileNotFoundError:
    st.warning("Custom CSS not found. Using default styling.")

# Render navbar
render_navbar()

# Session state for page navigation
if 'page' not in st.session_state:
    st.session_state.page = 'home'

# Sidebar navigation
with st.sidebar:
    st.markdown("<h2 style='color: #00ff88; text-align: center;'>🌾 Navigation</h2>", unsafe_allow_html=True)
    st.markdown("<hr style='border-color: rgba(0, 255, 136, 0.3);'>", unsafe_allow_html=True)
    
    if st.button("🏠 Home", use_container_width=True):
        st.session_state.page = 'home'
    
    if st.button("🔮 Predict Yield", use_container_width=True):
        st.session_state.page = 'predict'
    
    if st.button("📊 Analytics", use_container_width=True):
        st.session_state.page = 'analytics'
    
    if st.button("ℹ️ About", use_container_width=True):
        st.session_state.page = 'about'
    
    st.markdown("<hr style='border-color: rgba(0, 255, 136, 0.3); margin-top: 2rem;'>", unsafe_allow_html=True)
    
    st.markdown("""
    <div style='text-align: center; color: #666; font-size: 0.85rem; margin-top: 2rem;'>
        <p>AgriPredict AI</p>
        <p>Version 1.0.0</p>
        <p style='margin-top: 1rem;'>Powered by ML & Streamlit</p>
    </div>
    """, unsafe_allow_html=True)

# Route to appropriate page
if st.session_state.page == 'home':
    home.show()
elif st.session_state.page == 'predict':
    predict.show()
elif st.session_state.page == 'analytics':
    analytics.show()
elif st.session_state.page == 'about':
    about.show()
