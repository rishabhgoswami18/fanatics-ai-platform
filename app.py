import streamlit as st
import pandas as pd
import time
import random
import plotly.graph_objects as go

# ... (The rest of your code remains exactly the same) ...

# --- Page Configuration ---
st.set_page_config(
    page_title="Fanatics AI Platform",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Custom CSS for Styling ---
st.markdown("""
<style>
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        font-weight: bold;
    }
    .metric-card {
        background-color: #0e1117;
        border: 1px solid #262730;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
    }
    .success-text { color: #00CC96; }
    .warning-text { color: #FFA15A; }
    .danger-text { color: #EF553B; }
</style>
""", unsafe_allow_html=True)

# --- Session State Management (State persists across reruns) ---
if 'logs' not in st.session_state:
    st.session_state.logs = []
if 'workflow_state' not in st.session_state:
    st.session_state.workflow_state = 'idle'  # idle, processing, complete
if 'generated_asset' not in st.session_state:
    st.session_state.generated_asset = None
if 'marketing_copy' not in st.session_state:
    st.session_state.marketing_copy = ""

# --- Mock Data ---
EVENTS_DATA = [
    {
        "id": 1,
        "type": "NBA",
        "team": "Warriors",
        "text": "Curry hits 10th 3-pointer",
        "urgency": "High",
        "player": "CURRY",
        "number": "30",
        "color": "#1D428A" # Warriors Blue
    },
    {
        "id": 2,
        "type": "NFL",
        "team": "Chiefs",
        "text": "Mahomes 300 passing yards",
        "urgency": "Medium",
        "player": "MAHOMES",
        "number": "15",
        "color": "#E31837" # Chiefs Red
    },
    {
        "id": 3,
        "type": "MLB",
        "team": "Yankees",
        "text": "Judge Home Run #50",
        "urgency": "Critical",
        "player": "JUDGE",
        "number": "50",
        "color": "#003087" # Yankees Navy
    }
]

# --- Helper Functions ---
def reset_simulation():
    st.session_state.logs = []
    st.session_state.workflow_state = 'idle'
    st.session_state.generated_asset = None
    st.session_state.marketing_copy = ""

def run_simulation(event):
    st.session_state.workflow_state = 'processing'
    st.session_state.logs = [] # Clear logs
    
    # Placeholder for live log updates
    log_placeholder = st.empty()
    
    # Step 1: Signal Detection
    new_log = {"agent": "Signal_Detector", "status": "✅", "msg": f"Event Detected: {event['text']}"}
    st.session_state.logs.append(new_log)
    time.sleep(1) # Simulate processing
    
    # Step 2: Inventory Check
    new_log = {"agent": "Inventory_Bot", "status": "✅", "msg": f"Stock confirmed for {event['team']} blanks: 5,000 units"}
    st.session_state.logs.append(new_log)
    time.sleep(1)
    
    # Step 3: Generative AI
    new_log = {"agent": "Design_Gen_V2", "status": "⚙️", "msg": f"Generating asset for {event['player']}..."}
    st.session_state.logs.append(new_log)
    time.sleep(1.5)
    
    # Complete Generation
    st.session_state.logs[-1] = {"agent": "Design_Gen_V2", "status": "✅", "msg": "Asset generated successfully."}
    
    # Generate Mock Asset
    st.session_state.generated_asset = {
        "text": f"{event['player']} #{event['number']}",
        "color": event['color'],
        "team": event['team']
    }
    
    # Generate Mock Copy
    templates = {
        "NBA": f"🔥 {event['player']} IS ON FIRE! Record broken. Grab the limited edition tee now!",
        "NFL": f"🏈 {event['player']} DOMINANCE! Celebrate the win with this exclusive gear.",
        "MLB": f"⚾️ HISTORY! {event['player']} hits #{event['number']}! Get the record-breaking tee."
    }
    st.session_state.marketing_copy = templates.get(event['type'], "New Merch Drop!")
    
    st.session_state.workflow_state = 'complete'

# --- UI Layout ---

# Sidebar
with st.sidebar:
    st.title("Fanatics⚡AI")
    st.markdown("---")
    page = st.radio("Navigation", ["Platform Overview", "Agent Config", "Catalog"])
    
    st.markdown("### Platform Health")
    st.success("🟢 All Systems Operational")
    
    st.markdown("---")
    if st.button("🔄 Reset Simulation"):
        reset_simulation()
        st.rerun()

# Main Content
st.title("Moment-to-Market Console")
st.markdown("Orchestrating AI workflows for real-time fan engagement.")

col1, col2 = st.columns([1, 2])

# Left Column: Live Signals
with col1:
    st.subheader("📡 Live Signals")
    
    for event in EVENTS_DATA:
        with st.container(border=True):
            cols = st.columns([3, 1])
            cols[0].write(f"**{event['type']}** | {event['team']}")
            
            # Urgency Badge
            color = "red" if event['urgency'] == "Critical" else "orange" if event['urgency'] == "High" else "blue"
            cols[1].markdown(f":{color}[{event['urgency']}]")
            
            st.write(event['text'])
            
            if st.button(f"⚡ Trigger Workflow", key=event['id'], disabled=st.session_state.workflow_state != 'idle'):
                run_simulation(event)
                st.rerun()

    # Metrics
    st.markdown("### Platform Metrics")
    m1, m2 = st.columns(2)
    m1.metric("Avg Time-to-Site", "12m", "-4m")
    m2.metric("Agent Accuracy", "94%", "+2.1%")

# Right Column: Orchestration & Results
with col2:
    st.subheader("🤖 Agent Execution Chain")
    
    # 1. Logs Panel
    with st.container(border=True):
        st.markdown("**System Logs**")
        if not st.session_state.logs:
            st.info("Waiting for event trigger...")
        else:
            for log in st.session_state.logs:
                st.markdown(f"{log['status']} **{log['agent']}**: {log['msg']}")

    # 2. Result Preview (Only if complete)
    if st.session_state.workflow_state == 'complete':
        st.markdown("### Generated Concept")
        
        res_col1, res_col2 = st.columns(2)
        
        with res_col1:
            # Simulated T-Shirt Preview using Markdown/HTML
            asset = st.session_state.generated_asset
            st.markdown(f"""
            <div style="
                background-color: {asset['color']}; 
                width: 100%; 
                height: 200px; 
                border-radius: 10px; 
                display: flex; 
                align-items: center; 
                justify-content: center; 
                color: white; 
                font-weight: bold; 
                font-size: 24px;
                text-align: center;
                box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
                {asset['text']}<br>
                <span style="font-size: 12px; opacity: 0.8;">(Fanatics GenAI V2)</span>
            </div>
            """, unsafe_allow_html=True)
            
        with res_col2:
            st.text_area("Copy Agent Output", value=st.session_state.marketing_copy, height=100)
            st.button("🚀 Push to Storefront", type="primary")

        # 3. Forecast Chart
        st.markdown("### Projected Impact (1 Hr)")
        
        # Plotly Chart
        x_data = ['10m', '20m', '30m', '40m', '50m', '60m']
        y_data = [0, 1200, 4500, 8900, 15200, 22000]
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=x_data, y=y_data, mode='lines+markers', name='Sales', line=dict(color='#00CC96')))
        fig.update_layout(height=200, margin=dict(l=20, r=20, t=20, b=20), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig, use_container_width=True)

    elif st.session_state.workflow_state == 'idle':
        st.markdown("""
        <div style="height: 200px; display: flex; align-items: center; justify-content: center; color: gray; border: 2px dashed #333; border-radius: 10px;">
            Select an event on the left to start AI workflow
        </div>
        """, unsafe_allow_html=True)
