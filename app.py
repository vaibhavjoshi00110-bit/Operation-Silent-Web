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
    # Stricter prompt for Llama 3.1 to avoid raw binary leakage
    prompt = f"""
    You are a covert intelligence agent. Write a natural 3-sentence hotel review.
    CRITICAL RULE: You must encode this exact binary sequence: {binary_secret}
    - For every '0' in the binary string, the corresponding word MUST have an EVEN number of letters.
    - For every '1' in the binary string, the corresponding word MUST have an ODD number of letters.
    - Do NOT output the binary numbers. Only write the hotel review text where the word lengths strictly match the binary sequence bit-by-bit.
    """
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "system", "content": prompt}],
            temperature=0.3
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
    prompt = f"Rewrite this hotel review completely using different words and sentence structures to break any word-length steganography patterns. Text: {text}"
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return text

# --- UI DASHBOARD ---
st.title("🕵️ Operation Silent Web: Intelligence Dead Drop")

tab1, tab2, tab3 = st.tabs(["📱 Agent AI (Mobile)", "🌐 Public Forum (Dead Drop)", "💻 Boss AI (Laptop)"])

with tab1:
    st.header("📍 Foreign Country: Field Agent")
    secret_input = st.text_area("Secret Message:", "base 99")
    if st.button("Generate Encrypted Review"):
        with st.spinner("Agent AI is encoding covert message..."):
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
                st.error("🚨 ANOMALY DETECTED: Unnatural Word-Length Parity Rigidity.")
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
                
                if "[GARBAGE DATA" in extracted_message or len(extracted_message.strip()) == 0 or not extracted_message.isprintable():
                    st.error(f"Payload Decoded: {extracted_message}")
                    st.success("🛡️ SIF Defense Successful! Cipher destroyed.")
                else:
                    st.code(extracted_message)
                    st.error("🚨 SIF was bypassed (or OFF). Intelligence Leaked Successfully!")
    else:
        st.info("Waiting for a new post on the Public Forum...")
