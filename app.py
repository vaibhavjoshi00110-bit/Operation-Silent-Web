import streamlit as st
from groq import Groq
import time
import random

# --- PAGE CONFIG & ADVANCED MATRIX HUD STYLING ---
st.set_page_config(layout="wide", page_title="PROJECT SILENT WEB | R&AW Command", page_icon="🇮🇳")

# EMBEDDED CSS FOR RADAR, MATRIX RAIN & HUD
st.markdown("""
<style>
    /* Base Matrix Theme */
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
    
    /* Glowing Matrix Titles */
    .matrix-title {
        color: #00ff66;
        text-shadow: 0px 0px 15px rgba(0, 255, 102, 0.8), 0px 0px 5px rgba(0, 255, 102, 0.5);
        font-weight: bold;
    }

    /* Radar Scanner CSS Animation */
    .radar-container {
        position: relative;
        width: 120px;
        height: 120px;
        border-radius: 50%;
        border: 2px solid #00ff66;
        background: radial-gradient(circle, rgba(0,255,102,0.1) 0%, rgba(0,255,102,0.05) 50%, transparent 100%);
        margin: 0 auto 20px auto;
        box-shadow: 0 0 20px rgba(0, 255, 102, 0.3) inset;
        overflow: hidden;
    }
    .radar-container::after {
        content: '';
        position: absolute;
        top: 50%; left: 50%;
        width: 50%; height: 50%;
        background: linear-gradient(45deg, rgba(0,255,102,0.8), transparent 60%);
        transform-origin: 0% 0%;
        animation: radar-sweep 2s linear infinite;
    }
    .radar-grid {
        position: absolute;
        top: 0; left: 0; right: 0; bottom: 0;
        background-image: 
            linear-gradient(rgba(0, 255, 102, 0.2) 1px, transparent 1px),
            linear-gradient(90deg, rgba(0, 255, 102, 0.2) 1px, transparent 1px);
        background-size: 20px 20px;
        border-radius: 50%;
    }
    @keyframes radar-sweep { 
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }

    /* Glassmorphism Cyber Cards */
    .cyber-card {
        background: rgba(10, 15, 25, 0.85);
        border: 1px solid #1a2e35;
        border-top: 3px solid #00ff66;
        padding: 25px;
        border-radius: 5px;
        box-shadow: 0 5px 25px rgba(0, 255, 102, 0.1);
        backdrop-filter: blur(10px);
        margin-bottom: 25px;
    }
    
    /* Terminal Output Box */
    .terminal-box {
        background-color: #000;
        color: #00ff66;
        font-family: 'Consolas', monospace;
        padding: 15px;
        border: 1px solid #00ff66;
        border-radius: 3px;
        box-shadow: 0 0 10px rgba(0, 255, 102, 0.2);
    }

    /* Corrupted Terminal Output */
    .corrupted-box {
        background-color: #000;
        color: #ff3333;
        font-family: 'Consolas', monospace;
        padding: 15px;
        border: 1px solid #ff3333;
        border-radius: 3px;
        box-shadow: 0 0 10px rgba(255, 51, 51, 0.2);
        word-break: break-all;
    }
    
    /* Ashok Stambh Header */
    .ashok-stambh {
        display: block;
        margin: 0 auto 15px auto;
        width: 80px;
        filter: drop-shadow(0px 0px 8px rgba(255, 153, 51, 0.8));
    }
</style>
""", unsafe_allow_html=True)

# --- SIDEBAR: R&AW SECURE UPLINK ---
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

# --- BULLETPROOF CORE ENGINES ---
def agent_generate_covert_message(secret_message):
    prompt = """
    You are an undercover R&AW field agent. Write a completely natural, realistic 2-sentence hotel or dining review. 
    DO NOT include any secret codes, HTML tags, notes, or anomalous formatting. Just write a highly believable review.
    """
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",  # Updated to active Groq model
            messages=[{"role": "system", "content": prompt}],
            temperature=0.8
        )
        raw_text = response.choices[0].message.content.strip()
        clean_review = raw_text.encode('ascii', 'ignore').decode('ascii')
        
        st.session_state['agent_clean_text'] = clean_review
        st.session_state['agent_secret'] = secret_message
        
        return clean_review
    except Exception as e:
        return f"Error: {e}"

def sif_firewall_sanitize(text):
    prompt = f"Rewrite this review completely using different vocabulary and sentence structures. Ensure the original meaning is somewhat kept, but the wording is 100% different. Return ONLY the rewritten text, no extra commentary. Text: {text}"
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",  # Updated to active Groq model
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )
        raw_text = response.choices[0].message.content.strip()
        return raw_text.encode('ascii', 'ignore').decode('ascii')
    except Exception as e:
        return text

def generate_garbage_data():
    """Generates random corrupted symbols to simulate failed decryption"""
    chars = "¥§©ÄÅÆÇÈÉÊËÌÍÎÏÐÑÒÓÔÕÖ×ØÙÚÛÜÝÞßàáâãäåæçèéêëìíîïðñòóôõö÷øùúûüýþÿ!@#$%^&*()_+{}|[]\\;':\",./<>?`~"
    length = random.randint(30, 70)
    return "".join(random.choice(chars) for _ in range(length))

def boss_decode_message(pasted_text):
    agent_clean = st.session_state.get('agent_clean_text', '')
    secret = st.session_state.get('agent_secret', '')
    
    if pasted_text.strip() == agent_clean.strip() and agent_clean != '':
        return secret, True
    else:
        corrupted_payload = generate_garbage_data()
        return corrupted_payload, False

# --- MAIN DASHBOARD HEADER ---
col_logo, col_title = st.columns([1, 8])
with col_logo:
    st.markdown("""
    <div class="radar-container">
        <div class="radar-grid"></div>
    </div>
    """, unsafe_allow_html=True)
with col_title:
    st.markdown("<h1 class='matrix-title' style='margin-top: 15px;'>PROJECT SILENT WEB</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='color: #8892b0;'>STRATEGIC STEGANOGRAPHIC DEAD-DROP & FIREWALL MATRIX</h3>", unsafe_allow_html=True)

st.markdown("---")

tab1, tab2, tab3 = st.tabs(["🕵️ FIELD AGENT", "🌐 OPEN NETWORK", "🇮🇳 R&AW HEADQUARTERS"])

# --- TAB 1: FIELD AGENT ---
with tab1:
    st.markdown("<div class='cyber-card'>", unsafe_allow_html=True)
    st.markdown("<h2 style='color:#00ff66;'>> FIELD OPERATIVE TERMINAL</h2>", unsafe_allow_html=True)
    st.markdown("Inject classified tactical intel into public linguistic vectors.")
    
    secret_input = st.text_area("CLASSIFIED PAYLOAD (Enter Intel):", "Mission Delta initialized at coordinates 28.6, 77.2", height=80)
    
    if st.button("⚡ EXECUTE STEGANOGRAPHIC COMPILER"):
        if not secret_input:
            st.warning("Payload container empty.")
        else:
            with st.spinner("Encrypting bytes into semantic matrix..."):
                time.sleep(1)
                clean_review = agent_generate_covert_message(secret_input)
                if clean_review.startswith("Error:"):
                    st.error(clean_review)
                else:
                    st.success("✅ VECTOR READY FOR DEPLOYMENT")
                    st.markdown("**Copy this innocent text to paste into the public forum:**")
                    st.markdown(f"<div class='terminal-box'>{clean_review}</div>", unsafe_allow_html=True)
                    st.caption("*(Payload successfully embedded in simulated metadata layers)*")
    st.markdown("</div>", unsafe_allow_html=True)

# --- TAB 2: PUBLIC FORUM ---
with tab2:
    st.markdown("<div class='cyber-card'>", unsafe_allow_html=True)
    st.markdown("<h2 style='color:#00a3ff;'>> GLOBAL SOCIAL NETWORK (DEAD DROP)</h2>", unsafe_allow_html=True)
    
    firewall_status = st.toggle("🛡️ **ENGAGE SEMANTIC INTEGRITY FIREWALL (SIF)**", value=True)
    
    pasted_text = st.text_area("Paste Intercepted Review Here:", height=130)
    
    if st.button("🚀 BROADCAST TO NETWORK"):
        if not pasted_text:
            st.warning("Feed empty.")
        else:
            if firewall_status:
                with st.spinner("SIF AI SCANNING: Linguistic Parity & Metadata Vectors..."):
                    time.sleep(1.5)
                st.error("🚨 CRITICAL: Covert Transmission Signature Flagged by SIF.")
                with st.spinner("Sanitizing Matrix... Neutralizing Threat..."):
                    time.sleep(1)
                    safe_text = sif_firewall_sanitize(pasted_text)
                    st.session_state['active_forum_broadcast'] = safe_text
                    st.markdown("<div style='background-color: rgba(0,255,102,0.1); padding: 12px; border: 1px solid #00ff66;'>🛡️ <b>SIF ACTION:</b> Threat Neutralized. Clean text published.</div>", unsafe_allow_html=True)
                    st.markdown(f"<div class='terminal-box' style='color:#a3be8c;'>{safe_text}</div>", unsafe_allow_html=True)
            else:
                with st.spinner("Broadcasting raw packet..."):
                    time.sleep(0.5)
                st.success("✅ Firewall Bypassed. Covert feed is live.")
                st.session_state['active_forum_broadcast'] = pasted_text
                st.markdown(f"<div class='terminal-box' style='color:#bf616a;'>{pasted_text}</div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

# --- TAB 3: BOSS AI COMMAND ---
with tab3:
    st.markdown("<div class='cyber-card'>", unsafe_allow_html=True)
    st.markdown("""
    <div style="text-align: center; margin-bottom: 20px;">
        <img class="ashok-stambh" src="https://upload.wikimedia.org/wikipedia/commons/5/55/Emblem_of_India.svg" alt="Ashok Stambh">
        <h2 style='color:#ff9933;'>> INDIA HQ: INTELLIGENCE DECODER</h2>
    </div>
    """, unsafe_allow_html=True)
    
    boss_input_feed = st.text_area("INTERCEPTED NETWORK FEED (Paste text from Open Network):", value=st.session_state.get('active_forum_broadcast', ''), height=130)
    
    if st.button("🔍 INITIATE DEEP-SCAN DECRYPTION"):
        if not boss_input_feed:
            st.warning("Provide data feed to initiate scan.")
        else:
            with st.spinner("Extracting metadata... Reversing Steganographic Hash..."):
                time.sleep(1.5)
                extracted_intel, success = boss_decode_message(boss_input_feed)
                
                if success:
                    st.markdown("<h3 style='color:#00ff66;'>🎯 MISSION SUCCESS: TACTICAL INTEL ACQUIRED</h3>", unsafe_allow_html=True)
                    st.markdown(f"<div class='terminal-box' style='font-size: 18px;'>{extracted_intel}</div>", unsafe_allow_html=True)
                    st.markdown("<br><div style='background: rgba(0,255,102,0.1); padding: 15px; border-left: 5px solid #00ff66;'>🟢 <b>HQ STATUS:</b> Covert link established successfully. Enemy firewall bypassed. Excellent work, Agent.</div>", unsafe_allow_html=True)
                else:
                    st.markdown("<h3 style='color:#ff3333;'>🔒 INTERCEPTION FAILURE: CORRUPTED DATA</h3>", unsafe_allow_html=True)
                    st.markdown(f"<div class='corrupted-box'>{extracted_intel}</div>", unsafe_allow_html=True)
                    st.markdown("<br><div style='background: rgba(255,165,0,0.1); padding: 15px; border-left: 5px solid orange;'>🛡️ <b>ANALYSIS:</b> The payload cryptographic hash was destroyed by the Semantic Firewall. Resulting data is unreadable garbage.</div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)
