import streamlit as st
import json
from agent_v2 import AdvancedBugTriageAgent

st.set_page_config(page_title="Agentic Triage Engine UI", layout="wide")
st.title("🌲 Interactive Agent Triage Decision Visualizer Tree")
st.write("This engine processes incoming raw text and visualizes the system validation paths live.")

# Initialize the internal advanced routing system
if "agent" not in st.session_state:
    st.session_state.agent = AdvancedBugTriageAgent()

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📥 Input Raw System Artifact")
    input_text = st.text_area(
        "Enter application bug complaint or log data directly:",
        value="Cloud sync is completely broken, login session token cleared out instantly."
    )
    is_premium = st.checkbox("Escalate Client Account Level to Premium Tier Status?", value=True)
    
    trigger_action = st.button("Execute Agentic Triage Routine Loop", type="primary")

with col2:
    st.subheader("⚙️ Real-time Diagnostic Visualization")
    if trigger_action:
        # Run system pipeline loops using explicit UI user configurations
        payload_meta = {"premium_tier": is_premium}
        execution_packet = st.session_state.agent.run_live(input_text, payload_meta)
        decision = execution_packet["agent_triage_decision"]
        tool_result = execution_packet["real_tool_execution_result"]
        
        # Display Core Metric KPIs
        kpi1, kpi2, kpi3 = st.columns(3)
        kpi1.metric("Calculated Subsystem", str(decision["category"]))
        kpi2.metric("Priority Level Assigned", str(decision["priority"]))
        
        score = decision["confidence_score"]
        if score > 0.70:
            kpi3.metric("Confidence Score Indicator", f"{score * 100:.0f}%", delta="🎯 Confirmed Safe")
        else:
            kpi3.metric("Confidence Score Indicator", f"{score * 100:.0f}%", delta="⚠️ Low Confidence", delta_color="inverse")
            
        # Draw out structural breakdown step components
        st.write("### 🌳 Pipeline Step Resolution Log Tree")
        for step in decision["reasoning"]:
            st.markdown(f" * `{step}`")
            
        st.info(f"**Strategic Tool Justification Field (`why`):** {decision['why']}")
        
        with st.expander("🛠️ Live Tool Execution Context Packet", expanded=True):
            st.code(f"Target Subroutine Executed: {decision['next_tool']}\nPassed Arguments: {json.dumps(decision['tool_arguments'])}\n\n{tool_result}", language="python")
            
        with st.expander("📄 Raw Validated Pydantic Schema Payload Output"):
            st.json(execution_packet)
    else:
        st.caption("Awaiting input data payload entry vectors to map out step visualization trees.")