import streamlit as st
from groq import Groq
import time
import random

# --- PAGE CONFIG ---
st.set_page_config(layout="wide", page_title="PROJECT SILENT WEB", page_icon="🇮🇳")

# --- SIDEBAR API KEY ---
api_key = st.sidebar.text_input("ENTER GROQ API KEY:", type="password")
if not api_key:
    st.warning("Please enter your Groq API Key in the sidebar.")
    st.stop()

client = Groq(api_key=api_key)

# --- CORE FUNCTIONS ---
def get_ai_response(prompt, system_instruction):
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile", # Groq ka updated stable model
            messages=[
                {"role": "system", "content": system_instruction},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7
        )
        return response.choices[0].message.content.strip().encode('ascii', 'ignore').decode('ascii')
    except Exception as e:
        return f"Error: {str(e)}"

# --- UI LOGIC ---
st.title("🇮🇳 PROJECT SILENT WEB")
tab1, tab2, tab3 = st.tabs(["🕵️ AGENT", "🌐 FORUM", "🇮🇳 HQ"])

if 'agent_clean_text' not in st.session_state: st.session_state.agent_clean_text = ""
if 'agent_secret' not in st.session_state: st.session_state.agent_secret = ""

with tab1:
    secret_input = st.text_area("CLASSIFIED PAYLOAD:")
    if st.button("⚡ COMPILE"):
        clean = get_ai_response(f"Convert this secret intel into a natural 2-sentence restaurant review: {secret_input}", "You are a covert agent.")
        st.session_state.agent_clean_text = clean
        st.session_state.agent_secret = secret_input
        st.success("VECTOR READY")
        st.code(clean)

with tab2:
    pasted = st.text_area("Paste Intercepted Review:")
    if st.button("🚀 BROADCAST"):
        st.write(f"Broadcasting: {pasted}")
        st.session_state['active_forum_broadcast'] = pasted

with tab3:
    if st.button("🔍 DECODE"):
        feed = st.session_state.get('active_forum_broadcast', '')
        if feed == st.session_state.agent_clean_text:
            st.success(f"INTEL ACQUIRED: {st.session_state.agent_secret}")
        else:
            st.error("DATA CORRUPTED")
