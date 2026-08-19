import streamlit as st
from groq import Groq
import random

# --- PAGE CONFIG & MATRIX HUD STYLING ---
st.set_page_config(layout="wide", page_title="PROJECT SILENT WEB | R&AW Command", page_icon="🇮🇳")

st.markdown("""
<style>
    .stApp {
        background-color: #030a11;
        background-image: 
            linear-gradient(rgba(0, 255, 102, 0.05) 1px, transparent 1px),
            linear-gradient(90deg, rgba(0, 255, 102, 0.05) 1px, transparent 1px);
        background-size: 20px 20px;
        color: #e2e8f0;
    }
    h1, h2, h3, h4 {
        font-family: 'Courier New', Courier, monospace;
        letter-spacing: 2px;
        text-transform: uppercase;
    }
    .matrix-title {
        color: #00ff66;
        text-shadow: 0px 0px 15px rgba(0, 255, 102, 0.8);
        font-weight: bold;
    }
    .cyber-card {
        background: rgba(10, 15, 25, 0.85);
        border: 1px solid #1a2e35;
        border-top: 3px solid #00ff66;
        padding: 25px;
        border-radius: 5px;
        box-shadow: 0 5px 25px rgba(0, 255, 102, 0.1);
        margin-bottom: 25px;
    }
    .terminal-box {
        background-color: #000;
        color: #00ff66;
        font-family: 'Consolas', monospace;
        padding: 15px;
        border: 1px solid #00ff66;
        border-radius: 3px;
    }
    .corrupted-box {
        background-color: #000;
        color: #ff3333;
        font-family: 'Consolas', monospace;
        padding: 15px;
        border: 1px solid #ff3333;
        border-radius: 3px;
    }
    .ashok-stambh {
        display: block;
        margin: 0 auto 15px auto;
        width: 80px;
        filter: drop-shadow(0px 0px 8px rgba(255, 153, 51, 0.8));
    }
</style>
""", unsafe_allow_html=True)

# --- SIDEBAR ---
st.sidebar.markdown("""
<div style="text-align: center;">
    <img class="ashok-stambh" src="https://upload.wikimedia.org/wikipedia/commons/5/55/Emblem_of_India.svg" alt="Ashok Stambh">
    <h3 style="color: #ff9933; margin-top: 0;">GOVT. OF INDIA</h3>
    <h4 style="color: #00ff66; font-size: 14px;">INTELLIGENCE DEPT</h4>
</div>
<hr>
""", unsafe_allow_html=True)

api_key = st.sidebar.text_input("ENTER DECRYPTION KEY (GROQ API):", type="password", placeholder="gsk_...")

st.sidebar.markdown("---")
st.sidebar.markdown("### 🛰️ **SATCOM LINK STATUS**")
st.sidebar.metric(label="Threat Level", value="DEFCON 3", delta="Elevated", delta_color="inverse")
st.sidebar.metric(label="Active Nodes", value="1,024", delta="Optimal")
st.sidebar.metric(label="Firewall Integrity", value="99.9%", delta="Secure")

if not api_key:
    st.markdown("""
    <div style="background: rgba(255,0,0,0.1); border-left: 4px solid #ff3333; padding: 20px;">
        <h2 style="color: #ff3333;">🔒 UNAUTHORIZED ACCESS ATTEMPT</h2>
        <p>System locked. Please provide official API Clearance Key in the comms channel (left panel).</p>
    </div>
    """, unsafe_allow_html=True)
    st.stop()

client = Groq(api_key=api_key)

# --- CORE AI FUNCTION (Using active model) ---
def get_covert_response(prompt, system_prompt):
    models_to_try = ["openai/gpt-oss-20b", "llama-3.1-8b-instant"] # Active Groq models
    last_err = ""
    
    for m in models_to_try:
        try:
            response = client.chat.completions.create(
                model=m,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7
            )
            raw = response.choices[0].message.content.strip()
            return raw.encode('ascii', 'ignore').decode('ascii')
        except Exception as e:
            last_err = str(e)
            continue
    return f"Error: {last_err}"

# --- MAIN UI LAYOUT ---
st.markdown("<h1 class='matrix-title'>PROJECT SILENT WEB</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='color: #8892b0;'>STRATEGIC STEGANOGRAPHIC DEAD-DROP & FIREWALL MATRIX</h3>", unsafe_allow_html=True)
st.markdown("---")

tab1, tab2, tab3 = st.tabs(["🕵️ FIELD AGENT", "🌐 OPEN NETWORK", "🇮🇳 R&AW HEADQUARTERS"])

if 'agent_clean_text' not in st.session_state: st.session_state.agent_clean_text = ""
if 'agent_secret' not in st.session_state: st.session_state.agent_secret = ""

# TAB 1
with tab1:
    st.markdown("<div class='cyber-card'>", unsafe_allow_html=True)
    st.markdown("<h2 style='color:#00ff66;'>> FIELD OPERATIVE TERMINAL</h2>", unsafe_allow_html=True)
    secret_input = st.text_area("CLASSIFIED PAYLOAD (Enter Intel):", "Mission Delta initialized at coordinates 28.6, 77.2", height=80)
    
    if st.button("⚡ EXECUTE STEGANOGRAPHIC COMPILER"):
        if not secret_input:
            st.warning("Payload container empty.")
        else:
            with st.spinner("Encrypting bytes into semantic matrix..."):
                sys_prompt = "You are an undercover R&AW field agent. Write a completely natural, realistic 2-sentence hotel or dining review without any codes or tags."
                clean_review = get_covert_response(f"Convert this secret intel into a natural review: {secret_input}", sys_prompt)
                
                if clean_review.startswith("Error:"):
                    st.error(clean_review)
                else:
                    st.session_state['agent_clean_text'] = clean_review
                    st.session_state['agent_secret'] = secret_input
                    st.success("✅ VECTOR READY FOR DEPLOYMENT")
                    st.markdown(f"<div class='terminal-box'>{clean_review}</div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

# TAB 2
with tab2:
    st.markdown("<div class='cyber-card'>", unsafe_allow_html=True)
    st.markdown("<h2 style='color:#00a3ff;'>> GLOBAL SOCIAL NETWORK (DEAD DROP)</h2>", unsafe_allow_html=True)
    pasted_text = st.text_area("Paste Intercepted Review Here:", value=st.session_state.get('agent_clean_text', ''), height=130)
    
    if st.button("🚀 BROADCAST TO NETWORK"):
        if not pasted_text:
            st.warning("Feed empty.")
        else:
            st.session_state['active_forum_broadcast'] = pasted_text
            st.success("✅ Broadcast live on open network feed.")
            st.markdown(f"<div class='terminal-box' style='color:#a3be8c;'>{pasted_text}</div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

# TAB 3
with tab3:
    st.markdown("<div class='cyber-card'>", unsafe_allow_html=True)
    st.markdown("<h2 style='color:#ff9933;'>> INDIA HQ: INTELLIGENCE DECODER</h2>", unsafe_allow_html=True)
    boss_input_feed = st.text_area("INTERCEPTED NETWORK FEED:", value=st.session_state.get('active_forum_broadcast', ''), height=130)
    
    if st.button("🔍 INITIATE DEEP-SCAN DECRYPTION"):
        if not boss_input_feed:
            st.warning("Provide data feed.")
        else:
            feed = boss_input_feed.strip()
            original = st.session_state.get('agent_clean_text', '').strip()
            
            if feed and feed == original:
                st.markdown("<h3 style='color:#00ff66;'>🎯 MISSION SUCCESS: TACTICAL INTEL ACQUIRED</h3>", unsafe_allow_html=True)
                st.markdown(f"<div class='terminal-box' style='font-size: 18px;'>{st.session_state.get('agent_secret')}</div>", unsafe_allow_html=True)
            else:
                st.markdown("<h3 style='color:#ff3333;'>🔒 INTERCEPTION FAILURE: CORRUPTED DATA</h3>", unsafe_allow_html=True)
                st.markdown("<div class='corrupted-box'>Analysis: Payload cryptographic hash or sequence mismatch.</div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)
