import streamlit as st
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from frontend.components.ui_components import render_navbar, render_hero, render_features, render_footer, load_css

def show():
    """Home page"""
    
    # Render hero section
    render_hero()
    
    # Render features
    render_features()
    
    # How it works section
    st.markdown("<div style='padding: 4rem 2rem; background: #121212;'>", unsafe_allow_html=True)
    st.markdown("<h2 style='text-align: center; margin-bottom: 3rem; font-size: 2.5rem;'>How It Works</h2>", unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div style='text-align: center; padding: 1.5rem;'>
            <div style='font-size: 3rem; margin-bottom: 1rem;'>📝</div>
            <h4 style='color: #00ff88;'>1. Input Data</h4>
            <p style='color: #b0b0b0;'>Enter crop details and location information</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style='text-align: center; padding: 1.5rem;'>
            <div style='font-size: 3rem; margin-bottom: 1rem;'>🔬</div>
            <h4 style='color: #00ff88;'>2. AI Analysis</h4>
            <p style='color: #b0b0b0;'>Our model processes your data instantly</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div style='text-align: center; padding: 1.5rem;'>
            <div style='font-size: 3rem; margin-bottom: 1rem;'>📈</div>
            <h4 style='color: #00ff88;'>3. Get Results</h4>
            <p style='color: #b0b0b0;'>Receive accurate yield predictions</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div style='text-align: center; padding: 1.5rem;'>
            <div style='font-size: 3rem; margin-bottom: 1rem;'>💡</div>
            <h4 style='color: #00ff88;'>4. Take Action</h4>
            <p style='color: #b0b0b0;'>Make informed farming decisions</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Stats section
    st.markdown("<div style='padding: 4rem 2rem; background: #0a0a0a;'>", unsafe_allow_html=True)
    st.markdown("<h2 style='text-align: center; margin-bottom: 3rem; font-size: 2.5rem;'>Our Impact</h2>", unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-value">10,000+</div>
            <div class="metric-label">Predictions Generated</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-value">20+</div>
            <div class="metric-label">Crops Analyzed</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-value">95%</div>
            <div class="metric-label">Model Accuracy</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-value">100+</div>
            <div class="metric-label">Districts Covered</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # CTA Section
    st.markdown("""
    <div style='padding: 4rem 2rem; background: #121212; text-align: center;'>
        <h2 style='font-size: 2.5rem; margin-bottom: 1rem;'>Ready to Optimize Your Yield?</h2>
        <p style='color: #b0b0b0; font-size: 1.2rem; margin-bottom: 2rem;'>
            Start making data-driven decisions for your farm today.
        </p>
        <a href="#predict" class="hero-cta">Get Started Now →</a>
    </div>
    """, unsafe_allow_html=True)
    
    # Footer
    render_footer()
