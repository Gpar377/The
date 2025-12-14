"""
Predictive Maintenance System - Working Prototype
Techathon 6.0 - Challenge III: Automotive

Installation:
pip install streamlit pandas numpy plotly

Run:
streamlit run prototype.py
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import time
import random

# Page config
st.set_page_config(
    page_title="Predictive Maintenance System",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5em;
        font-weight: bold;
        color: #667eea;
        text-align: center;
        padding: 20px 0;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    .alert-box {
        background: #fff3cd;
        border-left: 5px solid #ffc107;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    .critical-alert {
        background: #f8d7da;
        border-left: 5px solid #dc3545;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'vehicle_data' not in st.session_state:
    # Generate synthetic vehicle data
    vehicles = []
    for i in range(10):
        vehicle = {
            'vin': f'MH{random.randint(10,20):02d}AB{random.randint(1000,9999)}',
            'model': random.choice(['XUV300', 'Thar', 'Scorpio', 'XUV700']),
            'mileage': random.randint(30000, 50000),
            'brake_pad_mm': round(random.uniform(2.0, 5.0), 1),
            'engine_oil_pct': random.randint(60, 95),
            'battery_pct': random.randint(75, 98),
            'owner': random.choice(['Rajesh Kumar', 'Priya Sharma', 'Amit Patel', 'Neha Singh', 'Vikram Malhotra']),
            'phone': f'+91 98765 {random.randint(10000,99999)}'
        }
        vehicles.append(vehicle)
    st.session_state.vehicle_data = pd.DataFrame(vehicles)
    st.session_state.selected_vehicle = None
    st.session_state.prediction_made = False
    st.session_state.call_initiated = False
    st.session_state.appointment_booked = False

# Sidebar
with st.sidebar:
    st.markdown("### 🎯 System Navigation")
    page = st.radio("", [
        "📊 Vehicle Monitoring",
        "🤖 AI Agent Orchestration",
        "☎️ Voice Agent Demo",
        "🏭 Manufacturing Insights"
    ])
    
    st.markdown("---")
    st.markdown("### 📈 System Status")
    st.metric("Vehicles Monitored", "10,000+")
    st.metric("Active Agents", "7")
    st.metric("Uptime", "99.9%")
    st.metric("UEBA Status", "✓ Normal")

# Main content
if page == "📊 Vehicle Monitoring":
    st.markdown('<div class="main-header">🚗 Real-Time Vehicle Health Monitoring</div>', unsafe_allow_html=True)
    
    # Key metrics row
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown('<div class="metric-card"><h2>18</h2><p>Alerts Today</p></div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="metric-card"><h2>847</h2><p>Vehicles at Risk</p></div>', unsafe_allow_html=True)
    with col3:
        st.markdown('<div class="metric-card"><h2>87%</h2><p>Prediction Accuracy</p></div>', unsafe_allow_html=True)
    with col4:
        st.markdown('<div class="metric-card"><h2>12</h2><p>Appointments Booked</p></div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Vehicle table
    st.subheader("🚙 Active Vehicle Fleet")
    
    # Add health score column
    df = st.session_state.vehicle_data.copy()
    df['Health Score'] = df.apply(lambda row: 
        min(100, (row['brake_pad_mm']/5.0 * 40 + row['engine_oil_pct'] * 0.3 + row['battery_pct'] * 0.3)), 
        axis=1
    ).round(0).astype(int)
    
    # Style the dataframe
    def color_health(val):
        if val < 70:
            return 'background-color: #f8d7da'
        elif val < 85:
            return 'background-color: #fff3cd'
        else:
            return 'background-color: #d4edda'
    
    styled_df = df.style.applymap(color_health, subset=['Health Score'])
    st.dataframe(styled_df, use_container_width=True)
    
    # Select vehicle for detailed analysis
    st.markdown("---")
    st.subheader("🔍 Detailed Vehicle Analysis")
    selected_vin = st.selectbox("Select Vehicle for Analysis", df['vin'].tolist())
    
    if selected_vin:
        vehicle = df[df['vin'] == selected_vin].iloc[0]
        st.session_state.selected_vehicle = vehicle
        
        col1, col2 = st.columns([1, 2])
        
        with col1:
            st.markdown(f"### 🚗 {vehicle['model']}")
            st.markdown(f"**VIN:** {vehicle['vin']}")
            st.markdown(f"**Owner:** {vehicle['owner']}")
            st.markdown(f"**Mileage:** {vehicle['mileage']:,} km")
            st.markdown(f"**Health Score:** {vehicle['Health Score']}%")
            
            # Gauge chart
            fig = go.Figure(go.Indicator(
                mode="gauge+number",
                value=vehicle['Health Score'],
                domain={'x': [0, 1], 'y': [0, 1]},
                gauge={
                    'axis': {'range': [0, 100]},
                    'bar': {'color': "darkblue"},
                    'steps': [
                        {'range': [0, 60], 'color': "#f8d7da"},
                        {'range': [60, 80], 'color': "#fff3cd"},
                        {'range': [80, 100], 'color': "#d4edda"}
                    ],
                    'threshold': {
                        'line': {'color': "red", 'width': 4},
                        'thickness': 0.75,
                        'value': 70
                    }
                }
            ))
            fig.update_layout(height=300)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.markdown("### 📊 Component Status")
            
            # Brake pad analysis
            if vehicle['brake_pad_mm'] < 3.0:
                st.markdown('<div class="alert-box critical-alert"><strong>🚨 CRITICAL: Brake Pad Wear</strong><br/>Current thickness: {}mm (Critical threshold: 2mm)<br/>Predicted failure in 12 days with 87% confidence</div>'.format(vehicle['brake_pad_mm']), unsafe_allow_html=True)
            else:
                st.markdown('<div class="alert-box"><strong>⚠️ WARNING: Brake Pad Monitoring</strong><br/>Current thickness: {}mm<br/>Monitoring for patterns</div>'.format(vehicle['brake_pad_mm']), unsafe_allow_html=True)
            
            # Component metrics
            col_a, col_b, col_c = st.columns(3)
            with col_a:
                st.metric("Brake Pads", f"{vehicle['brake_pad_mm']}mm", 
                         delta="-0.4mm" if vehicle['brake_pad_mm'] < 3.0 else "-0.1mm",
                         delta_color="inverse")
            with col_b:
                st.metric("Engine Oil", f"{vehicle['engine_oil_pct']}%", 
                         delta="-5%" if vehicle['engine_oil_pct'] < 80 else "-2%")
            with col_c:
                st.metric("Battery", f"{vehicle['battery_pct']}%", 
                         delta="+2%")
            
            # Time series simulation
            st.markdown("### 📈 Brake Pad Wear Trend (Last 30 Days)")
            days = list(range(-30, 1))
            wear_rate = 0.03 if vehicle['brake_pad_mm'] < 3.0 else 0.015
            wear_data = [vehicle['brake_pad_mm'] + (day * wear_rate) for day in days]
            
            fig = px.line(x=days, y=wear_data, labels={'x': 'Days', 'y': 'Brake Pad Thickness (mm)'})
            fig.add_hline(y=2.0, line_dash="dash", line_color="red", 
                         annotation_text="Critical Threshold (2mm)")
            fig.update_layout(height=300)
            st.plotly_chart(fig, use_container_width=True)

elif page == "🤖 AI Agent Orchestration":
    st.markdown('<div class="main-header">🎯 Master Agent Dashboard</div>', unsafe_allow_html=True)
    
    if st.session_state.selected_vehicle is None:
        st.warning("Please select a vehicle from Vehicle Monitoring page first!")
    else:
        vehicle = st.session_state.selected_vehicle
        
        st.markdown("### 🧠 Multi-Agent System in Action")
        st.markdown(f"**Analyzing Vehicle:** {vehicle['vin']} ({vehicle['model']})")
        
        # Agent workflow
        col1, col2 = st.columns([1, 2])
        
        with col1:
            st.markdown("### Agent Status")
            
            agents = [
                ("🎯 Master Agent", "Active", "#667eea"),
                ("📊 Data Analysis Agent", "Processing", "#4facfe"),
                ("🔍 Diagnosis Agent", "Ready", "#43e97b"),
                ("💬 Customer Service Agent", "Standby", "#f093fb")
            ]
            
            for agent, status, color in agents:
                st.markdown(f'<div style="background: {color}; padding: 10px; margin: 5px 0; border-radius: 5px; color: white;"><strong>{agent}</strong><br/>{status}</div>', unsafe_allow_html=True)