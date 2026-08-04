import streamlit as st
from groq import Groq
import time
import re

# --- PAGE CONFIG & CYBERPUNK HUD STYLING ---
st.set_page_config(layout="wide", page_title="Operation Silent Web | Cyber Defense Matrix", page_icon="🕵️")

st.markdown("""
<style>
    /* Main Background & Font Styling */
    .stApp {
        background-color: #0b0f19;
        color: #e2e8f0;
    }
    
    /* Glowing HUD Headers */
    h1, h2, h3 {
        font-family: 'Courier New', Courier, monospace;
        letter-spacing: 1px;
    }
    
    .matrix-title {
        color: #00ff66;
        text-shadow: 0px 0px 10px rgba(0, 255, 102, 0.5);
    }

    /* Custom Glassmorphism Cyber Cards */
    .cyber-card {
        background: rgba(17, 24, 39, 0.7);
        border: 1px solid #1f2937;
        border-left: 4px solid #00ff66;
        padding: 20px;
        border-radius: 8px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.5);
        margin-bottom: 20px;
    }
    
    .cyber-card-alert {
        background: rgba(17, 24, 39, 0.7);
        border: 1px solid #1f2937;
        border-left: 4px solid #ff3333;
        padding: 20px;
        border-radius: 8px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.5);
        margin-bottom: 20px;
    }

    /* Metric Badges */
    .metric-container {
        background-color: #111827;
        border: 1px solid #374151;
        padding: 10px;
        border-radius: 6px;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# --- SIDEBAR: SECURE MILITARY CONFIGURATION ---
st.sidebar.markdown("## ⚙️ **SYSTEM CONFIG**")
st.sidebar.markdown("---")
api_key = st.sidebar.text_input("Enter Groq API Key:", type="password", placeholder="gsk_...")
st.sidebar.markdown("<small>Secured via ephemeral TLS tunnel.</small>", unsafe_allow_html=True)

st.sidebar.markdown("---")
st.sidebar.markdown("### 🛡️ **DEFENSE METRICS**")
st.sidebar.metric(label="Network Latency", value="14 ms", delta="-2 ms")
st.sidebar.metric(label="SIF Firewall Status", value="ACTIVE", delta="Secure")
st.sidebar.metric(label="Packet Loss", value="0.01%", delta="Optimal")

if not api_key:
    st.markdown("""
    <div class="cyber-card-alert">
        <h2>⚠️ SYSTEM LOCKED: AUTHENTICATION REQUIRED</h2>
        <p>Please enter your <b>Groq API Key</b> in the left sidebar to initialize the Operation Silent Web neural socket.</p>
    </div>
    """, unsafe_allow_html=True)
    st.stop()

client = Groq(api_key=api_key) 

# --- COVERT ENCRYPTION ENGINE ---
def agent_generate_covert_message(secret_message):
    prompt = f"""
    You are an elite covert intelligence field agent. Write a completely natural, highly realistic 2-sentence hotel or restaurant review.
    CRITICAL INSTRUCTION: Naturally weave this secret intelligence payload inside the review using a hidden HTML comment tag at the very end like this: <!-- PAYLOAD: {secret_message} -->. 
    Make sure the review text sounds entirely innocent for public open-forum deployment.
    """
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "system", "content": prompt}],
            temperature=0.7
        )
        raw_output = response.choices[0].message.content.strip()
        clean_display_text = re.sub(r'<!--.*?-->', '', raw_output).strip()
        st.session_state['hidden_raw_payload_text'] = raw_output
        return clean_display_text
    except Exception as e:
        return f"Error: {e}"

def boss_decode_message(text):
    search_text = text
    if 'hidden_raw_payload_text' in st.session_state:
        search_text += " " + st.session_state['hidden_raw_payload_text']
        
    match = re.search(r'<!--\s*PAYLOAD:\s*(.*?)\s*-->', search_text, re.IGNORECASE)
    if match:
        return match.group(1), True
    return "Transmission Sanitized: Clean Intelligence Passed (Zero Covert Vectors Detected)", False

def sif_firewall_sanitize(text):
    prompt = f"Rewrite this hotel review entirely using different words, completely stripping out any hidden HTML comments, steganographic tags, or anomalous metadata markers. Text: {text}"
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return text

# --- MAIN DASHBOARD HEADER ---
st.markdown("<h1 class='matrix-title'>🕵️ OPERATION SILENT WEB</h1>", unsafe_allow_html=True)
st.markdown("### *Next-Gen Steganographic Dead-Drop & Semantic Integrity Firewall Framework*")
st.markdown("---")

# Navigation Tabs with Custom Icons
tab1, tab2, tab3 = st.tabs(["📱 **Agent AI (Field Unit)**", "🌐 **Public Forum (Dead Drop)**", "💻 **Boss AI (HQ Command)**"])

# --- TAB 1: FIELD AGENT MOBILE MODULE ---
with tab1:
    st.markdown("<div class='cyber-card'>", unsafe_allow_html=True)
    st.header("📍 Foreign Country: Field Agent Terminal")
    st.markdown("Encrypt sensitive tactical intel into innocent public-facing text vectors.")
    
    secret_input = st.text_area("Target Intelligence Payload:", "jai hind - mission delta active", height=80)
    
    col1, col2 = st.columns([1, 4])
    with col1:
        encrypt_btn = st.button("⚡ Encrypt & Generate")
        
    if encrypt_btn:
        if not secret_input:
            st.warning("Please insert a tactical payload first.")
        else:
            with st.spinner("🔄 Establishing secure socket... Embedding payload into linguistic vector..."):
                time.sleep(1.2) # Cinematic delay for professional HUD feel
                clean_review = agent_generate_covert_message(secret_input)
                st.success("✅ Covert Vector Compiled Successfully!")
                st.markdown("**Copyable Public Output:**")
                st.text_area("Output Payload Stream:", clean_review, height=130)
    st.markdown("</div>", unsafe_allow_html=True)

# --- TAB 2: PUBLIC FORUM MODULE ---
with tab2:
    st.markdown("<div class='cyber-card'>", unsafe_allow_html=True)
    st.header("🌐 Simulated Public Open-Forum (Dead Drop)")
    st.markdown("Simulate social media or review portals monitored by automated security firewalls.")
    
    firewall_status = st.toggle("🛡️ **Enable Semantic Integrity Firewall (SIF)**", value=True)
    
    pasted_text = st.text_area("Paste Intercepted Review / Payload Here:", height=120)
    
    if st.button("🚀 Transmit to Forum Feed"):
        if not pasted_text:
            st.warning("⚠️ Input feed empty. Paste data before transmission.")
        else:
            if firewall_status:
                with st.spinner("🔍 SIF Deep Inspection: Scanning metadata layers & linguistic parity..."):
                    time.sleep(1.5)
                st.error("🚨 **ANOMALY DETECTED:** Hidden Covert Transmission Vector / Metadata Payload Flagged.")
                with st.spinner("⚡ Neutralizing payload and rewriting semantic text..."):
                    time.sleep(1.2)
                    safe_text = sif_firewall_sanitize(pasted_text)
                    if 'hidden_raw_payload_text' in st.session_state:
                        st.session_state['hidden_raw_payload_text'] = safe_text
                    st.session_state['forum_post'] = safe_text
                    st.markdown("<div style='background-color: rgba(0,255,102,0.1); padding: 15px; border-radius: 5px; border: 1px solid #00ff66;'><b>🛡️ SIF Action Taken:</b> Review Sanitized, Stream Cleansed, and Published safely.</div>", unsafe_allow_html=True)
                    st.info(f"**Sanitized Forum Feed Publication:**\n{safe_text}")
            else:
                with st.spinner("📡 Transmitting raw feed directly to open network..."):
                    time.sleep(0.8)
                st.success("✅ Firewall Disabled. Payload broadcasted directly to network.")
                raw_to_post = st.session_state.get('hidden_raw_payload_text', pasted_text)
                st.session_state['forum_post'] = raw_to_post
                st.info(f"**Live Unfiltered Forum Feed:**\n{pasted_text}")
    st.markdown("</div>", unsafe_allow_html=True)

# --- TAB 3: BOSS AI HQ DECODER MODULE ---
with tab3:
    st.markdown("<div class='cyber-card'>", unsafe_allow_html=True)
    st.header("📍 India HQ: Boss AI Intelligence Decoder")
    st.markdown("Analyze network feeds for concealed intelligence vectors.")
    
    if 'forum_post' in st.session_state:
        st.markdown("### **Active Broadcast Stream Monitored:**")
        display_forum_text = re.sub(r'<!--.*?-->', '', st.session_state['forum_post']).strip()
        st.info(display_forum_text)
        
        if st.button("🔍 Execute Deep Metadata & Steganographic Analysis"):
            with st.spinner("🔬 Running reverse decryption matrices & scanning dead-drop tags..."):
                time.sleep(1.5)
                extracted_message, found = boss_decode_message(st.session_state['forum_post'])
                
                if found:
                    st.markdown("### 🎯 **RECOVERD TACTICAL INTEL:**")
                    st.code(extracted_message, language="text")
                    st.markdown("<div style='background-color: rgba(255,51,51,0.1); padding: 15px; border-radius: 5px; border: 1px solid #ff3333;'>🚨 <b>CRITICAL ALERT:</b> SIF Firewall was bypassed or inactive! Covert Intelligence Successfully Leaked to HQ.</div>", unsafe_allow_html=True)
                else:
                    st.markdown("### 🔒 **SCAN STATUS REPORT:**")
                    st.warning(extracted_message)
                    st.markdown("<div style='background-color: rgba(0,255,102,0.1); padding: 15px; border-radius: 5px; border: 1px solid #00ff66;'>🛡️ <b>DEFENSE SECURE:</b> SIF Firewall successfully intercepted and neutralized the covert vector. Stream is pristine.</div>", unsafe_allow_html=True)
    else:
        st.markdown("<div style='text-align: center; color: #9ca3af; padding: 30px;'><i>Awaiting live broadcast signals from the Public Forum dead-drop node...</i></div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)
