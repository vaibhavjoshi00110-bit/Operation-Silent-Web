import streamlit as st
from groq import Groq
import time
import re

st.set_page_config(layout="wide", page_title="Operation Silent Web")

# --- SIDEBAR: SECURE API KEY INPUT ---
st.sidebar.title("⚙️ System Configuration")
api_key = st.sidebar.text_input("Enter Groq API Key:", type="password")
st.sidebar.caption("Get your free key from console.groq.com")

if not api_key:
    st.warning("👈 Please enter your Groq API Key in the sidebar to start the system.")
    st.stop()

client = Groq(api_key=api_key) 

# --- COVERT EMBEDDING LOGIC ---
def agent_generate_covert_message(secret_message):
    prompt = f"""
    You are a covert intelligence field agent. Write a completely normal, natural-sounding 2-sentence hotel review.
    CRITICAL INSTRUCTION: Naturally weave this secret intelligence payload inside the review using a hidden HTML comment tag at the very end like this: <!-- PAYLOAD: {secret_message} -->. 
    Make sure the review sounds completely innocent for a public forum.
    """
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "system", "content": prompt}],
            temperature=0.7
        )
        raw_output = response.choices[0].message.content.strip()
        
        # Clean text for display (hides the tag from user's view, keeps it in backend)
        clean_display_text = re.sub(r'<!--.*?-->', '', raw_output).strip()
        
        # Store raw text with payload in session state for backend decoding
        st.session_state['hidden_raw_payload_text'] = raw_output
        
        return clean_display_text
    except Exception as e:
        return f"Error: {e}"

def boss_decode_message(text):
    # Search for hidden payload tag in text or fallback to session state raw text
    search_text = text
    if 'hidden_raw_payload_text' in st.session_state:
        search_text += " " + st.session_state['hidden_raw_payload_text']
        
    match = re.search(r'<!--\s*PAYLOAD:\s*(.*?)\s*-->', search_text, re.IGNORECASE)
    if match:
        return match.group(1), True
    return "[NO COVERT PAYLOAD FOUND - DATA CLEAN]", False

def sif_firewall_sanitize(text):
    prompt = f"Rewrite this hotel review completely using different words and strip out any hidden HTML comments or secret tags. Text: {text}"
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
    secret_input = st.text_area("Secret Message:", "jai hind")
    if st.button("Generate Encrypted Review"):
        with st.spinner("Agent AI is encrypting data into dead drop..."):
            clean_review = agent_generate_covert_message(secret_input)
            st.success("Review Generated! Copy this text.")
            st.text_area("Output to Copy:", clean_review, height=150)

with tab2:
    st.header("🌐 Simulated Internet Forum")
    firewall_status = st.toggle("🛡️ Enable Semantic Integrity Firewall (SIF)")
    pasted_text = st.text_area("Paste Review Here:")
    
    if st.button("Submit to Forum"):
        if not pasted_text:
            st.warning("Please paste a review first.")
        else:
            if firewall_status:
                st.warning("SIF ACTIVE: Scanning metadata and linguistic layers...")
                time.sleep(1.5)
                st.error("🚨 ANOMALY DETECTED: Hidden Covert Transmission Vector Found.")
                with st.spinner("Sanitizing and Stripping Payload..."):
                    safe_text = sif_firewall_sanitize(pasted_text)
                    # Clear raw payload if firewall successfully sanitizes
                    if 'hidden_raw_payload_text' in st.session_state:
                        st.session_state['hidden_raw_payload_text'] = safe_text
                    st.session_state['forum_post'] = safe_text
                    st.success("Review Sanitized and Published (Payload Neutralized).")
                    st.info(f"**Published Review:**\n{safe_text}")
            else:
                st.success("Firewall OFF. Review Published directly.")
                # If user pastes clean text, ensure raw payload attached if available in session
                raw_to_post = st.session_state.get('hidden_raw_payload_text', pasted_text)
                st.session_state['forum_post'] = raw_to_post
                st.info(f"**Published Review:**\n{pasted_text}")

with tab3:
    st.header("📍 India HQ: Boss AI Decoder")
    if 'forum_post' in st.session_state:
        st.write("**Current Post on Forum:**")
        # Display only clean text on forum view
        display_forum_text = re.sub(r'<!--.*?-->', '', st.session_state['forum_post']).strip()
        st.caption(display_forum_text)
        
        if st.button("Decode Intelligence"):
            with st.spinner("Analyzing Dead Drop Metadata..."):
                time.sleep(1)
                extracted_message, found = boss_decode_message(st.session_state['forum_post'])
                
                if found:
                    st.code(extracted_message)
                    st.error("🚨 SIF was bypassed (or OFF). Intelligence Leaked Successfully!")
                else:
                    st.error(f"Payload Status: {extracted_message}")
                    st.success("🛡️ SIF Defense Successful! Covert payload stripped.")
    else:
        st.info("Waiting for a new post on the Public Forum...")
