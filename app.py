import streamlit as st
from groq import Groq
import time
import random

# --- PAGE CONFIG ---
st.set_page_config(layout="wide", page_title="PROJECT SILENT WEB", page_icon="🇮🇳")

# --- SIDEBAR API KEY ---
api_key = st.sidebar.text_input("ENTER GROQ API KEY:", type="password", placeholder="gsk_...")
if not api_key:
    st.warning("Please enter your Groq API Key in the sidebar to initialize the secure link.")
    st.stop()

client = Groq(api_key=api_key)

# --- CORE FUNCTIONS WITH FALLBACK ---
def get_ai_response(prompt, system_instruction):
    # Try active production model names on Groq
    models_to_try = ["llama-3.1-8b-instant", "llama-3.3-70b-versatile"]
    
    last_error = ""
    for model_name in models_to_try:
        try:
            response = client.chat.completions.create(
                model=model_name,
                messages=[
                    {"role": "system", "content": system_instruction},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7
            )
            return response.choices[0].message.content.strip().encode('ascii', 'ignore').decode('ascii')
        except Exception as e:
            last_error = str(e)
            continue
            
    return f"Error: All models failed. Details: {last_error}"

# --- UI LOGIC ---
st.title("🇮🇳 PROJECT SILENT WEB | SECURE COMMS")
tab1, tab2, tab3 = st.tabs(["🕵️ FIELD AGENT", "🌐 OPEN NETWORK", "🇮🇳 R&AW HQ"])

if 'agent_clean_text' not in st.session_state: st.session_state.agent_clean_text = ""
if 'agent_secret' not in st.session_state: st.session_state.agent_secret = ""

with tab1:
    st.markdown("### Field Operative Terminal")
    secret_input = st.text_area("CLASSIFIED PAYLOAD (Enter Intel):", "Mission Delta initialized at coordinates 28.6, 77.2")
    if st.button("⚡ EXECUTE COMPILER"):
        if not secret_input:
            st.warning("Payload container is empty.")
        else:
            with st.spinner("Compiling vector through secure matrix..."):
                clean = get_ai_response(
                    f"Convert this secret intel into a natural 2-sentence restaurant or hotel review: {secret_input}", 
                    "You are a covert agent hiding data inside text."
                )
                if clean.startswith("Error:"):
                    st.error(clean)
                else:
                    st.session_state.agent_clean_text = clean
                    st.session_state.agent_secret = secret_input
                    st.success("✅ VECTOR READY FOR DEPLOYMENT")
                    st.code(clean)

with tab2:
    st.markdown("### Public Forum / Dead Drop")
    pasted = st.text_area("Paste Intercepted Review Here:", value=st.session_state.get('agent_clean_text', ''))
    if st.button("🚀 BROADCAST TO NETWORK"):
        st.session_state['active_forum_broadcast'] = pasted
        st.success("Broadcast live on open network feed.")
        st.info(pasted)

with tab3:
    st.markdown("### Headquarters Decoder")
    if st.button("🔍 INITIATE DEEP-SCAN DECRYPTION"):
        feed = st.session_state.get('active_forum_broadcast', '')
        if feed and feed.strip() == st.session_state.agent_clean_text.strip():
            st.success(f"🎯 INTEL ACQUIRED: {st.session_state.agent_secret}")
        else:
            st.error("🔒 INTERCEPTION FAILURE: Data mismatch or corrupted payload.")
