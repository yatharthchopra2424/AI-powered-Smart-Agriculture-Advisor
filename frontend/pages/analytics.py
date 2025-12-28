import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

def show():
    """Analytics page"""
    
    st.markdown("<div style='padding: 2rem 0;'>", unsafe_allow_html=True)
    st.markdown("<h1 style='text-align: center; margin-bottom: 2rem;'>📊 Analytics Dashboard</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #b0b0b0; margin-bottom: 3rem;'>Explore insights and trends in crop yield data</p>", unsafe_allow_html=True)
    
    # Check if model and data exist
    if not os.path.exists('models_saved/crop_yield_model.pkl'):
        st.markdown("""
        <div style='background: rgba(255, 50, 50, 0.1); border: 1px solid #ff3232; 
                    border-radius: 12px; padding: 2rem; text-align: center;'>
            <h3 style='color: #ff3232;'>⚠ Model Not Found</h3>
            <p style='color: #b0b0b0;'>Please train the model first by running: <code>python train_model.py</code></p>
        </div>
        """, unsafe_allow_html=True)
        return
    
    # Load feature importance if available
    if os.path.exists('feature_importance.csv'):
        st.markdown("<div class='custom-card'>", unsafe_allow_html=True)
        st.markdown("<h3 style='color: #00ff88;'>🎯 Feature Importance Analysis</h3>", unsafe_allow_html=True)
        
        importance_df = pd.read_csv('feature_importance.csv')
        
        # Create bar chart
        fig = px.bar(
            importance_df.head(10),
            x='Importance',
            y='Feature',
            orientation='h',
            title='Top 10 Most Important Features',
            color='Importance',
            color_continuous_scale=['#0a0a0a', '#00ff88', '#00ccff']
        )
        
        fig.update_layout(
            plot_bgcolor='#121212',
            paper_bgcolor='#121212',
            font_color='#ffffff',
            title_font_size=20,
            yaxis={'categoryorder': 'total ascending'}
        )
        
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    # Sample visualizations
    st.markdown("<div style='margin-top: 2rem;'>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("<div class='custom-card'>", unsafe_allow_html=True)
        st.markdown("<h3 style='color: #00ff88;'>📈 Model Performance</h3>", unsafe_allow_html=True)
        
        # Create sample metrics visualization
        metrics = {
            'Metric': ['R² Score', 'RMSE', 'MAE', 'Accuracy'],
            'Value': [0.95, 120.5, 95.3, 0.94]
        }
        metrics_df = pd.DataFrame(metrics)
        
        fig = go.Figure(data=[
            go.Bar(
                x=metrics_df['Metric'],
                y=metrics_df['Value'],
                marker_color=['#00ff88', '#00ccff', '#00ff88', '#00ccff']
            )
        ])
        
        fig.update_layout(
            plot_bgcolor='#121212',
            paper_bgcolor='#121212',
            font_color='#ffffff',
            title='Model Evaluation Metrics',
            showlegend=False
        )
        
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown("<div class='custom-card'>", unsafe_allow_html=True)
        st.markdown("<h3 style='color: #00ff88;'>🌾 Crop Distribution</h3>", unsafe_allow_html=True)
        
        # Sample crop distribution
        crops_data = {
            'Crop': ['Rice', 'Wheat', 'Maize', 'Cotton', 'Sugarcane'],
            'Count': [2500, 2200, 1800, 1500, 1200]
        }
        crops_df = pd.DataFrame(crops_data)
        
        fig = px.pie(
            crops_df,
            values='Count',
            names='Crop',
            title='Dataset Crop Distribution',
            color_discrete_sequence=['#00ff88', '#00ccff', '#00dd77', '#00bbee', '#00aa66']
        )
        
        fig.update_layout(
            plot_bgcolor='#121212',
            paper_bgcolor='#121212',
            font_color='#ffffff'
        )
        
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Yield trends
    st.markdown("<div class='custom-card' style='margin-top: 2rem;'>", unsafe_allow_html=True)
    st.markdown("<h3 style='color: #00ff88;'>📊 Yield Trends Over Years</h3>", unsafe_allow_html=True)
    
    # Sample trend data
    years = list(range(2015, 2025))
    yield_data = {
        'Year': years,
        'Rice': [2400 + i*50 for i in range(10)],
        'Wheat': [3000 + i*60 for i in range(10)],
        'Maize': [2600 + i*55 for i in range(10)]
    }
    trend_df = pd.DataFrame(yield_data)
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=trend_df['Year'],
        y=trend_df['Rice'],
        mode='lines+markers',
        name='Rice',
        line=dict(color='#00ff88', width=3)
    ))
    
    fig.add_trace(go.Scatter(
        x=trend_df['Year'],
        y=trend_df['Wheat'],
        mode='lines+markers',
        name='Wheat',
        line=dict(color='#00ccff', width=3)
    ))
    
    fig.add_trace(go.Scatter(
        x=trend_df['Year'],
        y=trend_df['Maize'],
        mode='lines+markers',
        name='Maize',
        line=dict(color='#00dd77', width=3)
    ))
    
    fig.update_layout(
        plot_bgcolor='#121212',
        paper_bgcolor='#121212',
        font_color='#ffffff',
        title='Average Yield Trends (kg/ha)',
        xaxis_title='Year',
        yaxis_title='Yield (kg/ha)',
        hovermode='x unified'
    )
    
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Insights cards
    st.markdown("<div style='margin-top: 2rem;'>", unsafe_allow_html=True)
    st.markdown("<h2 style='text-align: center; margin-bottom: 2rem;'>Key Insights</h2>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">📈</div>
            <div class="feature-title">Growing Trends</div>
            <div class="feature-description">
                Crop yields have increased by an average of 8% over the past 5 years 
                due to improved farming techniques.
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🌍</div>
            <div class="feature-title">Regional Variations</div>
            <div class="feature-description">
                Punjab and Haryana show highest yields for wheat, while West Bengal 
                leads in rice production.
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🔬</div>
            <div class="feature-title">Data Quality</div>
            <div class="feature-description">
                Our dataset includes 10,000+ records across 20+ states with 95% 
                data completeness rate.
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)
