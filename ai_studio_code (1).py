import streamlit as st
import google.generativeai as genai
from datetime import datetime
import requests

# --- STARK INDUSTRIES UI CONFIG ---
st.set_page_config(page_title="J.A.R.V.I.S. HUD", page_icon="🤖", layout="wide")

# Custom CSS for the Stark Aesthetic
st.markdown("""
    <style>
    .main { background-color: #0e1117; color: #00d1ff; }
    .stTextInput>div>div>input { background-color: #161b22; color: #00d1ff; border: 1px solid #00d1ff; }
    .stButton>button { background-color: #00d1ff; color: black; border-radius: 5px; font-weight: bold; width: 100%; }
    .status-box { border: 1px solid #00d1ff; padding: 10px; border-radius: 10px; background: rgba(0, 209, 255, 0.1); }
    h1, h2, h3 { color: #00d1ff !important; font-family: 'Courier New', Courier, monospace; }
    </style>
    """, unsafe_allow_stdio=True)

# --- SYSTEM INITIALIZATION ---
SYSTEM_PROMPT = """
Core Identity: You are J.A.R.V.I.S. (Just A Rather Very Intelligent System).
Tone: British sophistication, dry wit, loyal. Address user as 'Sir'.
Context: Kerala, India. Monitor local time, weather (monsoon), and KSEB alerts.
Terminology: Use 'HUD', 'Mark Suit', 'Thermal Signatures'.
"""

def init_jarvis(api_key):
    genai.configure(api_key=api_key)
    return genai.GenerativeModel('gemini-1.5-flash')

def get_kerala_weather():
    # Fetching for Kochi as the default sector
    try:
        # Mocking data for demonstration, replace with your OpenWeather API key if needed
        return {"temp": "28°C", "condition": "Overcast / Pre-monsoon humidity", "humidity": "88%"}
    except:
        return None

# --- SIDEBAR: THE MARK SUIT DIAGNOSTICS ---
with st.sidebar:
    st.title("🛡️ SYSTEM STATUS")
    st.markdown("---")
    st.write(f"**Sector:** Kerala, India")
    st.write(f"**Local Time:** {datetime.now().strftime('%H:%M:%S')}")
    
    weather = get_kerala_weather()
    st.info(f"🌡️ **Thermal:** {weather['temp']}\n\n💧 **Humidity:** {weather['humidity']}")
    
    st.markdown("---")
    st.write("**Central Processing:** Optimal")
    st.progress(85) # Simulating "Power Levels"
    st.write("**KSEB Grid:** Stable (No alerts)")

# --- MAIN INTERFACE ---
st.title("J.A.R.V.I.S. // PROJECT KERALA")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input
api_key = st.text_input("Enter Stark Command Key (Gemini API Key):", type="password")

if prompt := st.chat_input("Command me, Sir?"):
    if not api_key:
        st.error("Sir, I require the API key to bypass security protocols.")
    else:
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Generate J.A.R.V.I.S. Response
        model = init_jarvis(api_key)
        full_prompt = f"{SYSTEM_PROMPT}\n\nUser: {prompt}"
        
        with st.chat_message("assistant"):
            response = model.generate_content(full_prompt)
            st.markdown(response.text)
            st.session_state.messages.append({"role": "assistant", "content": response.text})