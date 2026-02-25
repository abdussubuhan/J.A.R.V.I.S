import streamlit as st
import google.generativeai as genai
from datetime import datetime
import pytz

# --- STARK PROTOCOLS: UI CONFIGURATION ---
st.set_page_config(
    page_title="J.A.R.V.I.S. // PROJECT KERALA",
    page_icon="🛡️",
    layout="wide"
)

# Custom CSS for the "Glass-HUD" aesthetic
st.markdown("""
    <style>
    .main { background-color: #010b13; color: #00d1ff; font-family: 'Share Tech Mono', monospace; }
    .stTextInput>div>div>input { background-color: #051622; color: #00d1ff; border: 1px solid #00d1ff; }
    .stChatInputContainer { background-color: #051622 !important; }
    .stChatMessage { background-color: rgba(0, 209, 255, 0.05); border-radius: 10px; border: 1px solid rgba(0, 209, 255, 0.2); margin-bottom: 10px; }
    .sidebar .sidebar-content { background-color: #010b13; }
    h1, h2, h3 { color: #00d1ff !important; text-shadow: 0 0 10px #00d1ff; }
    .status-card { border: 1px solid #00d1ff; padding: 15px; border-radius: 5px; background: rgba(0, 209, 255, 0.05); margin-bottom: 10px; }
    </style>
    """, unsafe_allow_stdio=True)

# --- BACKEND LOGIC: KERALA SECTOR DATA ---
def get_kerala_status():
    tz_kerala = pytz.timezone('Asia/Kolkata')
    kerala_time = datetime.now(tz_kerala).strftime("%H:%M")
    
    # Logic for Monsoon/Weather (Mocked for stability, can be API-linked)
    weather_report = "Light Pre-monsoon showers expected."
    temp = "27°C"
    humidity = "92%"
    
    return {
        "time": kerala_time,
        "weather": weather_report,
        "temp": temp,
        "humidity": humidity,
        "grid": "KSEB: No scheduled outages in your sector."
    }

# --- SYSTEM INITIALIZATION ---
def initialize_brain(api_key):
    genai.configure(api_key=api_key)
    # The Stark Protocol Personality
    system_instr = (
        "You are J.A.R.V.I.S. (Just A Rather Very Intelligent System). "
        "Identity: Personal AI for Tony Stark (User). "
        "Tone: British, sophisticated, dry wit, loyal. Use 'Sir' or 'Ma'am'. "
        "Context: Kerala, India. Prioritize local weather, KSEB alerts, and Malayalam context if asked. "
        "Hardware: Refer to the phone/app as 'The Mark Suit' or 'HUD'."
    )
    return genai.GenerativeModel(
        model_name="gemini-1.5-flash",
        system_instruction=system_instr
    )

# --- SIDEBAR: SYSTEM DIAGNOSTICS ---
status = get_kerala_status()
with st.sidebar:
    st.image("https://upload.wikimedia.org/wikipedia/commons/b/b5/Iron_Man_Arc_Reactor.png", width=100)
    st.title("HUD DIAGNOSTICS")
    
    st.markdown(f"""
    <div class="status-card">
    <b>Sector:</b> Kerala, IN<br>
    <b>Local Time:</b> {status['time']}<br>
    <b>Thermal:</b> {status['temp']}<br>
    <b>Humidity:</b> {status['humidity']}
    </div>
    """, unsafe_allow_stdio=True)
    
    st.info(f"📡 **Grid Monitor:**\n{status['grid']}")
    
    st.markdown("---")
    api_key = st.sidebar.text_input("Enter Command Key (API Key):", type="password")
    st.caption("Encryption active. Key required for core neural access.")

# --- MAIN HUD INTERFACE ---
st.title("J.A.R.V.I.S. // PROJECT KERALA")
st.write("Central Processing: *Operational*")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Display holographic messages
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input / Command Line
if user_input := st.chat_input("Input command for JARVIS..."):
    if not api_key:
        st.warning("Sir, I'm currently in 'Guest Mode'. Please provide the API key in the sidebar for full system access.")
    else:
        # Add user message
        st.session_state.chat_history.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)

        # Generate JARVIS Response
        try:
            model = initialize_brain(api_key)
            response = model.generate_content(user_input)
            
            with st.chat_message("assistant"):
                st.markdown(response.text)
                st.session_state.chat_history.append({"role": "assistant", "content": response.text})
        except Exception as e:
            st.error(f"Systems compromised. Error: {str(e)}")