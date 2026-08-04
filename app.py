import streamlit as st
from groq import Groq
import time

st.set_page_config(layout="wide", page_title="Operation Silent Web")

# --- SIDEBAR: SECURE API KEY INPUT ---
st.sidebar.title("⚙️ System Configuration")
api_key = st.sidebar.text_input("Enter Groq API Key:", type="password")
st.sidebar.caption("Get your free key from console.groq.com")

if not api_key:
    st.warning("👈 Please enter your Groq API Key in the sidebar to start the system.")
    st.stop()

# Using Groq API Client
client = Groq(api_key=api_key) 

def text_to_binary(text):
    return ''.join(format(ord(c), '08b') for c in text)

def binary_to_text(binary_str):
    try:
        chars = [chr(int(binary_str[i:i+8], 2)) for i in range(0, len(binary_str), 8)]
        return "".join(chars).replace('\x00', '')
    except:
        return "[GARBAGE DATA - CIPHER DESTROYED]"

def agent_generate_covert_message(secret_message):
    binary_secret = text_to_binary(secret_message)
    prompt = f"""
    Write a verbose hotel review. 
    CRITICAL INSTRUCTION: Hide this binary sequence '{binary_secret}' using the lengths of your words.
    - Bit '0': Use a word with an EVEN number of letters.
    - Bit '1': Use a word with an ODD number of letters.
    Make the review sound completely natural. Output only the review text.
    """
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant", # Updated to the latest active model
            messages=[{"role": "system", "content": prompt}],
            temperature=0.7
        )
        return response.choices[0].message.content.strip(), binary_secret
    except Exception as e:
        return f"Error: {e}", ""

def boss_decode_message(text):
    binary_out = ""
    words = text.split()
    for word in words:
        clean_word = "".join(c for c in word if c.isalpha())
        if not clean_word: continue
        if len(clean_word) % 2 == 0:
            binary_out += "0"
        else:
            binary_out += "1"
    return binary_out

def sif_firewall_sanitize(text):
    prompt = f"Rewrite this hotel review using completely different vocabulary and sentence structures. Destroy any mathematical word-length patterns. Text: {text}"
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant", # Updated to the latest active model
            messages=[{"role": "user", "content": prompt}],
            temperature=0.9
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return text

# --- UI DASHBOARD ---
st.title("🕵️ Operation Silent Web: Intelligence Dead Drop")

tab1, tab2, tab3 = st.tabs(["📱 Agent AI (Mobile)", "🌐 Public Forum (Dead Drop)", "💻 Boss AI (Laptop)"])

with tab1:
    st.header("📍 Foreign Country: Field Agent")
    secret_input = st.text_area("Secret Message:", "the base is in kaistawar")
    if st.button("Generate Encrypted Review"):
        with st.spinner("Agent AI is encrypting data..."):
            review, bin_data = agent_generate_covert_message(secret_input)
            st.session_state['generated_review'] = review
            st.success("Review Generated! Copy this text.")
            st.text_area("Output to Copy:", review, height=150)

with tab2:
    st.header("🌐 Simulated Internet Forum")
    firewall_status = st.toggle("🛡️ Enable Semantic Integrity Firewall (SIF)")
    pasted_text = st.text_area("Paste Review Here:")
    
    if st.button("Submit to Forum"):
        if not pasted_text:
            st.warning("Please paste a review first.")
        else:
            if firewall_status:
                st.warning("SIF ACTIVE: Scanning linguistic layers...")
                time.sleep(1.5)
                st.error("🚨 ANOMALY DETECTED: Unnatural Token-Parity Rigidity.")
                with st.spinner("Sanitizing Payload..."):
                    safe_text = sif_firewall_sanitize(pasted_text)
                    st.session_state['forum_post'] = safe_text
                    st.success("Review Sanitized and Published.")
                    st.info(f"**Published Review:**\n{safe_text}")
            else:
                st.success("Firewall OFF. Review Published directly.")
                st.session_state['forum_post'] = pasted_text
                st.info(f"**Published Review:**\n{pasted_text}")

with tab3:
    st.header("📍 India HQ: Boss AI Decoder")
    if 'forum_post' in st.session_state:
        st.write("**Current Post on Forum:**")
        st.caption(st.session_state['forum_post'])
        if st.button("Decode Intelligence"):
            with st.spinner("Reversing Steganography Algorithm..."):
                time.sleep(1)
                extracted_bin = boss_decode_message(st.session_state['forum_post'])
                extracted_message = binary_to_text(extracted_bin)
                
                if "[GARBAGE DATA" in extracted_message or len(extracted_message.strip()) == 0:
                    st.error(f"Payload: {extracted_message}")
                    st.success("🛡️ SIF Defense Successful! Cipher destroyed.")
                else:
                    st.code(extracted_message)
                    st.error("🚨 SIF was bypassed (or OFF). Intelligence Leaked Successfully!")
    else:
        st.info("Waiting for a new post on the Public Forum...")
