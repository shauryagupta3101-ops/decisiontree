import streamlit as st
import numpy as np
import joblib

# Set page configurations with a dark theme preference
st.set_page_config(
    page_title="Decision Tree Diagnostics Pro", 
    page_icon="⚡", 
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Advanced CSS: 3D Tilting Card, Neon Glows, and Dynamic Entry Animations
st.markdown("""
    <style>
    /* Import modern clean font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;800&family=JetBrains+Mono:wght@400;700&display=swap');
    
    /* Global Overrides for Theme Consistency */
    .stApp {
        background-color: #0b0f19;
    }
    
    /* Animation Framework */
    @keyframes floatingGlow {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    @keyframes smoothEntrance {
        from { 
            opacity: 0; 
            transform: perspective(1200px) rotateX(8deg) translateY(40px); 
            filter: blur(4px);
        }
        to { 
            opacity: 1; 
            transform: perspective(1200px) rotateX(0deg) translateY(0);
            filter: blur(0);
        }
    }

    /* 3D Glassmorphism Container */
    .cyber-card {
        font-family: 'Inter', sans-serif;
        background: linear-gradient(135deg, rgba(15, 23, 42, 0.95) 0%, rgba(30, 41, 59, 0.9) 100%);
        padding: 40px;
        border-radius: 28px;
        border: 1px solid rgba(56, 189, 248, 0.25);
        box-shadow: 0 30px 60px rgba(0, 0, 0, 0.6), 
                    0 0 40px rgba(56, 189, 248, 0.05),
                    inset 0 1px 1px rgba(255, 255, 255, 0.1);
        animation: smoothEntrance 0.8s cubic-bezier(0.16, 1, 0.3, 1) both;
        transform-style: preserve-3d;
        transition: transform 0.4s ease, box-shadow 0.4s ease, border-color 0.4s ease;
    }
    
    /* 3D Deep Shadow & Hover Rotation Interactive Effect */
    .cyber-card:hover {
        transform: perspective(1200px) rotateX(1deg) rotateY(-0.5deg) scale(1.005);
        border-color: rgba(56, 189, 248, 0.6);
        box-shadow: 0 40px 80px rgba(0, 0, 0, 0.7), 
                    0 0 50px rgba(56, 189, 248, 0.15);
    }
    
    /* Animated Hologram Title */
    .cyber-title {
        font-family: 'JetBrains Mono', monospace;
        background: linear-gradient(90deg, #38bdf8, #818cf8, #38bdf8);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        font-size: 2.3rem;
        text-align: center;
        letter-spacing: 1px;
        margin-bottom: 5px;
        animation: floatingGlow 4s linear infinite;
    }
    
    .cyber-subtitle {
        text-align: center; 
        color: #94a3b8; 
        font-size: 0.95rem;
        margin-bottom: 30px;
        font-weight: 300;
    }
    
    /* Input Section Sub-headers */
    .section-header {
        color: #e2e8f0;
        font-weight: 600;
        font-size: 1.15rem;
        border-left: 3px solid #38bdf8;
        padding-left: 10px;
        margin-top: 25px;
        margin-bottom: 15px;
    }
    
    /* Styling for Streamlit standard components to blend in seamlessly */
    div[data-baseweb="input"], div[data-baseweb="select"], div[role="radiogroup"] {
        background-color: rgba(15, 23, 42, 0.6) !important;
        border-radius: 10px !important;
    }
    </style>
""", unsafe_allow_html=True)

# Main 3D Card Shell Wrapper
st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
st.markdown('<p class="cyber-title">🧠 CORE DIAGNOSTICS AI</p>', unsafe_allow_html=True)
st.markdown('<p class="cyber-subtitle">Decision Tree Strategy Mapping Pipeline</p>', unsafe_allow_html=True)

# Model Loading Functionality
@st.cache_resource
def load_dt_model():
    try:
        return joblib.load("decisiontree.pkl")
    except Exception as e:
        st.error(f"⚠️ Model File Missing: Please ensure 'decisiontree.pkl' is inside this directory.")
        return None

dt_model = load_dt_model()

# Form Inputs Layout Split
st.markdown('<p class="section-header">🎛️ Patient Demographics & Baseline Vitals</p>', unsafe_allow_html=True)
c1, c2 = st.columns(2)

with c1:
    age = st.number_input("Age (years)", min_value=1, max_value=120, value=50)
    sex = st.radio("Biological Sex", ["Female (0)", "Male (1)"], horizontal=True)
    trestbps = st.number_input("Resting Blood Pressure (mm Hg)", min_value=80, max_value=220, value=130)
    chol = st.number_input("Serum Cholesterol (mg/dl)", min_value=100, max_value=600, value=240)

with c2:
    fbs = st.radio("Fasting Blood Sugar > 120 mg/dl", ["False (0)", "True (1)"], horizontal=True)
    thalach = st.number_input("Max Heart Rate Achieved", min_value=60, max_value=220, value=150)
    exang = st.radio("Exercise Induced Angina", ["No (0)", "Yes (1)"], horizontal=True)

st.markdown('<p class="section-header">🩺 Electrocardiogram & Tissue Stress Diagnostics</p>', unsafe_allow_html=True)
c3, c4 = st.columns(2)

with c3:
    cp = st.slider("Chest Pain Type Severity (0-3)", 0, 3, 1, help="0: Typical Angina, 1: Atypical Angina, 2: Non-anginal Pain, 3: Asymptomatic")
    restecg = st.slider("Resting Electrocardiographic Waveform (0-2)", 0, 2, 0)
    oldpeak = st.number_input("ST Depression Severity Level", min_value=0.0, max_value=10.0, value=1.0, step=0.1)

with c4:
    slope = st.slider("Peak Exercise ST Segment Slope (0-2)", 0, 2, 1)
    ca = st.slider("Fluoroscopy Colored Major Vessels (0-4)", 0, 4, 0)
    thal = st.slider("Thalassemia Stress Defect Type (0-3)", 0, 3, 2)

# Digital Data Transformations
sex_val = 1 if "Male" in sex else 0
fbs_val = 1 if "True" in fbs else 0
exang_val = 1 if "Yes" in exang else 0

# Convert array format for the model matrix
features = np.array([[age, sex_val, cp, trestbps, chol, fbs_val, restecg, thalach, exang_val, oldpeak, slope, ca, thal]])

st.markdown("<br><br>", unsafe_allow_html=True)

# Evaluation Button Click
if st.button("🔮 Run Neural Path Classification", use_container_width=True):
    if dt_model is not None:
        with st.spinner("Traversing decision boundaries..."):
            prediction = dt_model.predict(features)
            
            st.markdown("<div style='margin-top: 20px;'></div>", unsafe_allow_html=True)
            if prediction[0] == 1:
                st.markdown("""
                    <div style="background: linear-gradient(135deg, #451a03 0%, #2c1002 100%); border: 1px solid #f97316; padding: 25px; border-radius: 18px; text-align: center; box-shadow: 0 10px 30px rgba(249, 115, 22, 0.15);">
                        <h3 style="color: #f97316; margin: 0; font-family: 'JetBrains Mono', monospace; font-weight: 700;">⚠️ HIGH RISK INDICATED (Class 1)</h3>
                        <p style="color: #ffedd5; margin: 8px 0 0 0; font-size: 0.95rem;">The clinical parameters routed through branches indicating automated high-probability pathology patterns. Prompt clinical follow-up recommended.</p>
                    </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                    <div style="background: linear-gradient(135deg, #022c22 0%, #021e17 100%); border: 1px solid #10b981; padding: 25px; border-radius: 18px; text-align: center; box-shadow: 0 10px 30px rgba(16, 185, 129, 0.15);">
                        <h3 style="color: #34d399; margin: 0; font-family: 'JetBrains Mono', monospace; font-weight: 700;">🌿 HEALTH NOMINAL (Class 0)</h3>
                        <p style="color: #e6fcf5; margin: 8px 0 0 0; font-size: 0.95rem;">The profile successfully filtered through non-pathological leaf variants. Values are safely inside stable baselines.</p>
                    </div>
                """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)
