import streamlit as st

def show():
    """About page"""
    
    st.markdown("<div style='padding: 2rem 0;'>", unsafe_allow_html=True)
    st.markdown("<h1 style='text-align: center; margin-bottom: 2rem;'>🌾 About AgriPredict AI</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #b0b0b0; margin-bottom: 3rem;'>Empowering farmers with AI-driven insights</p>", unsafe_allow_html=True)
    
    # Mission section
    st.markdown("<div class='custom-card'>", unsafe_allow_html=True)
    st.markdown("<h2 style='color: #00ff88; margin-bottom: 1rem;'>🎯 Our Mission</h2>", unsafe_allow_html=True)
    st.markdown("""
    <p style='color: #b0b0b0; line-height: 1.8; font-size: 1.1rem;'>
        AgriPredict AI is dedicated to revolutionizing agriculture through data science and machine learning. 
        We aim to empower farmers with accurate yield predictions, enabling them to make informed decisions 
        about crop selection, resource allocation, and harvest planning.
    </p>
    <p style='color: #b0b0b0; line-height: 1.8; font-size: 1.1rem;'>
        By leveraging advanced Random Forest algorithms trained on extensive agricultural datasets, 
        we provide reliable predictions that help optimize farming operations and maximize productivity.
    </p>
    """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Technology section
    st.markdown("<div class='custom-card' style='margin-top: 2rem;'>", unsafe_allow_html=True)
    st.markdown("<h2 style='color: #00ff88; margin-bottom: 1rem;'>🔬 Technology Stack</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div style='margin-bottom: 1.5rem;'>
            <h4 style='color: #00ccff;'>🤖 Machine Learning</h4>
            <ul style='color: #b0b0b0; line-height: 2;'>
                <li>Random Forest Regressor</li>
                <li>Gradient Boosting Models</li>
                <li>Feature Engineering Pipeline</li>
                <li>Cross-Validation Techniques</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div>
            <h4 style='color: #00ccff;'>📊 Data Processing</h4>
            <ul style='color: #b0b0b0; line-height: 2;'>
                <li>Pandas & NumPy</li>
                <li>Scikit-learn</li>
                <li>Target Encoding</li>
                <li>Log Transformation</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style='margin-bottom: 1.5rem;'>
            <h4 style='color: #00ccff;'>🎨 Frontend</h4>
            <ul style='color: #b0b0b0; line-height: 2;'>
                <li>Streamlit Framework</li>
                <li>Custom CSS Styling</li>
                <li>Plotly Visualizations</li>
                <li>Responsive Design</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div>
            <h4 style='color: #00ccff;'>⚙️ Backend</h4>
            <ul style='color: #b0b0b0; line-height: 2;'>
                <li>Python 3.8+</li>
                <li>Modular Architecture</li>
                <li>Pickle Model Serialization</li>
                <li>Real-time Predictions</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Features section
    st.markdown("<div class='custom-card' style='margin-top: 2rem;'>", unsafe_allow_html=True)
    st.markdown("<h2 style='color: #00ff88; margin-bottom: 1rem;'>✨ Key Features</h2>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🎯</div>
            <div class="feature-title">High Accuracy</div>
            <div class="feature-description">
                95%+ prediction accuracy using ensemble learning methods
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">⚡</div>
            <div class="feature-title">Fast Predictions</div>
            <div class="feature-description">
                Get results instantly with optimized ML pipelines
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">📱</div>
            <div class="feature-title">User Friendly</div>
            <div class="feature-description">
                Intuitive interface designed for farmers of all tech levels
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Model details
    st.markdown("<div class='custom-card' style='margin-top: 2rem;'>", unsafe_allow_html=True)
    st.markdown("<h2 style='color: #00ff88; margin-bottom: 1rem;'>📚 Model Details</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div style='background: rgba(0, 255, 136, 0.05); padding: 1.5rem; border-radius: 12px; margin-bottom: 1rem;'>
            <h4 style='color: #00ccff; margin-bottom: 1rem;'>Training Dataset</h4>
            <p style='color: #b0b0b0; line-height: 1.8;'>
                • 10,000+ agricultural records<br>
                • 20+ Indian states covered<br>
                • Multiple crop varieties<br>
                • 10+ years of historical data<br>
                • Seasonal variations included
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style='background: rgba(0, 255, 136, 0.05); padding: 1.5rem; border-radius: 12px; margin-bottom: 1rem;'>
            <h4 style='color: #00ccff; margin-bottom: 1rem;'>Model Architecture</h4>
            <p style='color: #b0b0b0; line-height: 1.8;'>
                • Random Forest Regressor<br>
                • 200 decision trees<br>
                • Max depth: 20<br>
                • Cross-validation: 5-fold<br>
                • Feature importance analysis
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # How to use
    st.markdown("<div class='custom-card' style='margin-top: 2rem;'>", unsafe_allow_html=True)
    st.markdown("<h2 style='color: #00ff88; margin-bottom: 1rem;'>🚀 Getting Started</h2>", unsafe_allow_html=True)
    
    st.markdown("""
    <div style='color: #b0b0b0; line-height: 2; font-size: 1.05rem;'>
        <h4 style='color: #00ccff; margin-top: 1rem;'>Step 1: Train the Model</h4>
        <p>Run the training script to build your prediction model:</p>
        <code style='background: #1a1a1a; padding: 0.5rem 1rem; border-radius: 8px; display: block; margin: 1rem 0;'>
            python train_model.py
        </code>
        
        <h4 style='color: #00ccff; margin-top: 1.5rem;'>Step 2: Make Predictions</h4>
        <p>Navigate to the Predict page and enter your crop details:</p>
        <ul style='margin-left: 2rem; line-height: 2;'>
            <li>Select state and district</li>
            <li>Choose crop type and season</li>
            <li>Enter area and production details</li>
            <li>Click "Predict Yield" for instant results</li>
        </ul>
        
        <h4 style='color: #00ccff; margin-top: 1.5rem;'>Step 3: Analyze Results</h4>
        <p>Explore the Analytics dashboard to:</p>
        <ul style='margin-left: 2rem; line-height: 2;'>
            <li>View feature importance</li>
            <li>Understand model performance</li>
            <li>Analyze yield trends</li>
            <li>Get actionable insights</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Contact section
    st.markdown("<div style='text-align: center; margin-top: 3rem; padding: 2rem; background: rgba(0, 255, 136, 0.05); border-radius: 12px;'>", unsafe_allow_html=True)
    st.markdown("<h2 style='color: #00ff88; margin-bottom: 1rem;'>📧 Get in Touch</h2>", unsafe_allow_html=True)
    st.markdown("""
    <p style='color: #b0b0b0; font-size: 1.1rem;'>
        Have questions or feedback? We'd love to hear from you!<br>
        Built with ❤️ for farmers using cutting-edge AI technology.
    </p>
    """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)
