import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
from database import init_db, add_vital, get_vitals, add_medication, get_medications, add_symptom, get_symptoms

# Initialize Database
init_db()

# Page Configuration
st.set_page_config(page_title="MediLink | Health Companion", page_icon="🏥", layout="wide")

# Custom CSS for Premium Design
st.markdown("""
    <style>
    /* Premium background for the main content area */
    .stApp {
        background-color: transparent;
    }
    
    /* Modern Sidebar styling - Adaptive to Light/Dark */
    [data-testid="stSidebar"] {
        border-right: 1px solid rgba(128, 128, 128, 0.2);
    }
    
    /* Metric Card Styling */
    .metric-card {
        padding: 20px;
        border-radius: 12px;
        background-color: rgba(128, 128, 128, 0.05); /* Subtle transparency */
        border: 1px solid rgba(128, 128, 128, 0.1);
        text-align: center;
        transition: transform 0.3s ease;
    }
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 15px rgba(0,0,0,0.1);
    }
    
    /* Button Premium Styling */
    .stButton>button {
        width: 100%;
        border-radius: 8px;
        border: none;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    </style>
    """, unsafe_allow_html=True)


# Sidebar Navigation
with st.sidebar:
    st.image("https://img.icons8.com/color/96/000000/medical-doctor.png")
    st.title("MediLink")
    st.subheader("Your Health Hub")
    menu = st.radio("Navigation", ["Dashboard", "Vitals Tracker", "Medicine Cabinet", "Symptom Log", "Report Center"])
    st.divider()
    st.info("💡 Tip: Regular vital tracking helps doctors identify patterns early.")

# Dashboard Module
if menu == "Dashboard":
    st.title("📊 Health at a Glance")
    
    col1, col2, col3, col4 = st.columns(4)
    
    # Fetch Data
    vitals_df = get_vitals()
    
    if not vitals_df.empty:
        latest = vitals_df.iloc[0]
        with col1:
            st.markdown(f'<div class="metric-card"><h3>Systolic</h3><h2 style="color:#e63946;">{int(latest["systolic"])}</h2><p>mmHg</p></div>', unsafe_allow_html=True)
        with col2:
            st.markdown(f'<div class="metric-card"><h3>Diastolic</h3><h2 style="color:#0077b6;">{int(latest["diastolic"])}</h2><p>mmHg</p></div>', unsafe_allow_html=True)
        with col3:
            st.markdown(f'<div class="metric-card"><h3>Pulse</h3><h2 style="color:#2a9d8f;">{int(latest["heart_rate"])}</h2><p>bpm</p></div>', unsafe_allow_html=True)
        with col4:
            st.markdown(f'<div class="metric-card"><h3>Weight</h3><h2 style="color:#f4a261;">{latest["weight"]}</h2><p>kg</p></div>', unsafe_allow_html=True)
            
        # Vitals Chart
        st.subheader("📈 Physiological Trends")
        vitals_df['datetime'] = pd.to_datetime(vitals_df['date'] + ' ' + vitals_df['time'])
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=vitals_df['datetime'], y=vitals_df['systolic'], name="Systolic Blood Pressure", line=dict(color='#e63946', width=3)))
        fig.add_trace(go.Scatter(x=vitals_df['datetime'], y=vitals_df['diastolic'], name="Diastolic Blood Pressure", line=dict(color='#0077b6', width=3)))
        fig.update_layout(title="Blood Pressure History", xaxis_title="Time", yaxis_title="mmHg", template="plotly_white")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("No vital logs found. Head over to 'Vitals Tracker' to log your first data!")

# Vitals Tracker Module
elif menu == "Vitals Tracker":
    st.title("⚖️ Log Modern Vitals")
    col1, col2 = st.columns([1, 2])
    
    with col1:
        with st.form("vital_form", clear_on_submit=True):
            st.write("Record Measurements")
            sys = st.number_input("Systolic BP (High)", min_value=70, max_value=250, value=120)
            dia = st.number_input("Diastolic BP (Low)", min_value=40, max_value=150, value=80)
            hr = st.number_input("Heart Rate (BPM)", min_value=30, max_value=220, value=72)
            wt = st.number_input("Weight (kg)", min_value=1.0, max_value=300.0, value=70.0)
            notes = st.text_area("Observations / Notes", placeholder="Feeling dizzy, just after exercise, etc.")
            
            submit = st.form_submit_button("Log Vitals")
            if submit:
                add_vital(sys, dia, hr, wt, notes)
                st.success("Vitals Saved Successfully!")
                st.rerun()

    with col2:
        st.write("Recent Records")
        st.dataframe(get_vitals(), use_container_width=True)

# Medicine Cabinet Module
elif menu == "Medicine Cabinet":
    st.title("💊 Medication Management")
    col1, col2 = st.columns([1, 1])
    
    with col1:
        with st.form("med_form", clear_on_submit=True):
            st.write("Add New Medication")
            m_name = st.text_input("Medication Name")
            m_dose = st.text_input("Dosage (e.g., 500mg)")
            m_freq = st.selectbox("Frequency", ["Once Daily", "Twice Daily", "Thrice Daily", "Weekly", "As Needed"])
            m_time = st.text_input("Preferred Time (e.g., 08:00 AM)")
            
            if st.form_submit_button("Add to Schedule"):
                if m_name:
                    add_medication(m_name, m_dose, m_freq, m_time)
                    st.success(f"{m_name} scheduled!")
                else:
                    st.error("Please enter a name.")

    with col2:
        st.write("Current Schedule")
        meds_df = get_medications()
        if not meds_df.empty:
            for idx, row in meds_df.iterrows():
                with st.container():
                    st.markdown(f"""
                    <div style="background:rgba(128, 128, 128, 0.1); padding:15px; border-radius:10px; border-left:5px solid #007bff; margin-bottom:10px;">
                        <span style="font-weight:bold; font-size:1.1em;">{row['name']}</span> - {row['dosage']}<br>
                        <span style="opacity:0.8; font-size:0.9em;">📅 {row['frequency']} at {row['time']}</span>
                    </div>
                    """, unsafe_allow_html=True)
        else:

            st.info("No medications scheduled.")

# Symptom Log Module
elif menu == "Symptom Log":
    st.title("📋 Symptom Tracker")
    col1, col2 = st.columns([1, 1])
    
    with col1:
        with st.form("symptom_form"):
            s_name = st.text_input("Symptom", placeholder="Headache, Fatigue, etc.")
            s_sev = st.slider("Severity", 1, 10, 5)
            s_notes = st.text_area("Additional Details")
            if st.form_submit_button("Log Symptom"):
                add_symptom(s_name, s_sev, s_notes)
                st.success("Symptom logged!")

    with col2:
        st.write("Symptom History")
        st.table(get_symptoms())

# Report Center
elif menu == "Report Center":
    st.title("📄 Clinical Reports")
    st.write("Generate a professional PDF summary of your health data for your doctor.")
    
    # Imports inside for performance
    from utils_reports import create_health_pdf
    
    v_df = get_vitals()
    m_df = get_medications()
    s_df = get_symptoms()
    
    if v_df.empty:
        st.warning("Please log some vitals before generating a report.")
    else:
        if st.button("Generate Detailed PDF Summary"):
            with st.spinner("Compiling patient record..."):
                pdf_bytes = create_health_pdf(v_df, m_df, s_df)
                st.success("Report Ready!")
                st.download_button(
                    label="Download Report (PDF)",
                    data=pdf_bytes,
                    file_name=f"MediLink_Report_{datetime.now().strftime('%Y%m%d')}.pdf",
                    mime="application/pdf"
                )


