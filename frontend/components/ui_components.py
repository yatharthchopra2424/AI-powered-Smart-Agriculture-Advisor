import streamlit as st

def load_css():
    """Load custom CSS"""
    with open('frontend/styles/main.css') as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

def render_navbar():
    """Render navigation bar"""
    st.markdown("""
    <div class="navbar">
        <div class="navbar-logo">🌾 AgriPredict AI</div>
        <div class="navbar-links">
            <a href="#home" class="nav-link active">Home</a>
            <a href="#predict" class="nav-link">Predict</a>
            <a href="#analytics" class="nav-link">Analytics</a>
            <a href="#about" class="nav-link">About</a>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Add spacing after navbar
    st.markdown("<div style='margin-top: 80px;'></div>", unsafe_allow_html=True)

def render_hero():
    """Render hero section"""
    st.markdown("""
    <div class="hero-section">
        <h1 class="hero-title">Predict Crop Yields with AI</h1>
        <p class="hero-subtitle">
            Harness the power of machine learning to forecast agricultural productivity 
            and make data-driven farming decisions.
        </p>
        <div style="margin-top: 2rem;">
            <a href="#predict" class="hero-cta">Start Predicting →</a>
        </div>
        
        <div style="margin-top: 4rem; display: grid; grid-template-columns: repeat(3, 1fr); gap: 2rem; max-width: 900px;">
            <div class="metric-card">
                <div class="metric-value">95%</div>
                <div class="metric-label">Accuracy</div>
            </div>
            <div class="metric-card">
                <div class="metric-value">20+</div>
                <div class="metric-label">Crops Supported</div>
            </div>
            <div class="metric-card">
                <div class="metric-value">10k+</div>
                <div class="metric-label">Predictions Made</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_features():
    """Render feature cards"""
    st.markdown("<div style='padding: 4rem 2rem; background: #0a0a0a;'>", unsafe_allow_html=True)
    
    st.markdown("<h2 style='text-align: center; margin-bottom: 3rem; font-size: 2.5rem;'>Why Choose AgriPredict?</h2>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🤖</div>
            <div class="feature-title">AI-Powered</div>
            <div class="feature-description">
                Advanced Random Forest algorithms trained on thousands of agricultural data points 
                for accurate predictions.
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">📊</div>
            <div class="feature-title">Data-Driven Insights</div>
            <div class="feature-description">
                Comprehensive analytics and visualizations to understand yield patterns 
                and optimize farming strategies.
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">⚡</div>
            <div class="feature-title">Real-Time Results</div>
            <div class="feature-description">
                Get instant predictions and recommendations to make timely decisions 
                for your agricultural operations.
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)

def render_footer():
    """Render footer"""
    st.markdown("""
    <div style='background: #121212; padding: 2rem; text-align: center; margin-top: 4rem; border-top: 1px solid rgba(0, 255, 136, 0.2);'>
        <p style='color: #b0b0b0; margin: 0;'>
            © 2025 AgriPredict AI. Empowering farmers with data-driven insights.
        </p>
        <p style='color: #666; margin-top: 0.5rem; font-size: 0.9rem;'>
            Built with 🌾 using Streamlit & Machine Learning
        </p>
    </div>
    """, unsafe_allow_html=True)

def show_success_message(message):
    """Show success message with custom styling"""
    st.markdown(f"""
    <div style='background: rgba(0, 255, 136, 0.1); border: 1px solid #00ff88; 
                border-radius: 12px; padding: 1rem; margin: 1rem 0;'>
        <p style='color: #00ff88; margin: 0; font-weight: 600;'>✓ {message}</p>
    </div>
    """, unsafe_allow_html=True)

def show_error_message(message):
    """Show error message with custom styling"""
    st.markdown(f"""
    <div style='background: rgba(255, 50, 50, 0.1); border: 1px solid #ff3232; 
                border-radius: 12px; padding: 1rem; margin: 1rem 0;'>
        <p style='color: #ff3232; margin: 0; font-weight: 600;'>✗ {message}</p>
    </div>
    """, unsafe_allow_html=True)

def render_card(title, content):
    """Render a custom card"""
    st.markdown(f"""
    <div class="custom-card">
        <h3 style='color: #00ff88; margin-bottom: 1rem;'>{title}</h3>
        <div style='color: #b0b0b0;'>{content}</div>
    </div>
    """, unsafe_allow_html=True)
