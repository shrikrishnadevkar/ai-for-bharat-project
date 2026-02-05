import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import time
import random
from datetime import datetime, timedelta

# --- 1. PAGE CONFIGURATION ---
st.set_page_config(
    page_title="IndiCreator AI | The Bharat-First Content Engine",
    page_icon="🇮🇳",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- 2. ADVANCED CSS FOR SPACED & PROFESSIONAL UI ---
st.markdown("""
    <style>
    /* Main App Background */
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 100%);
        color: #f8fafc;
    }
    
    /* Metrics Spacing & Border */
    [data-testid="stMetric"] {
        background-color: rgba(30, 41, 59, 0.7);
        border: 1px solid #4f46e5;
        border-radius: 12px;
        padding: 25px !important;
        margin: 10px 0px !important;
        box-shadow: 0 4px 15px rgba(0,0,0,0.3);
    }
    
    /* Global Spacing for Blocks */
    [data-testid="stVerticalBlock"] {
        gap: 1.5rem !important;
    }

    /* Custom Container Borders */
    div[data-testid="stVerticalBlockBorderWrapper"] > div {
        border: 1px solid rgba(79, 70, 229, 0.3) !important;
        border-radius: 15px;
        padding: 20px;
        background-color: rgba(30, 41, 59, 0.3);
    }

    .stButton>button {
        width: 100%;
        border-radius: 8px;
        font-weight: 600;
        background: linear-gradient(90deg, #4f46e5 0%, #7c3aed 100%);
        border: none;
        color: white;
        transition: 0.3s;
        height: 3em;
    }
    
    .stButton>button:hover {
        transform: scale(1.02);
        box-shadow: 0 5px 15px rgba(124, 58, 237, 0.4);
    }
    
    .stTextArea textarea {
        background-color: #1e293b !important;
        color: #e2e8f0 !important;
        border: 1px solid #334155;
    }
    
    thead tr th {
        background-color: #4f46e5 !important;
        color: white !important;
    }

    /* Unique Trending Card Design */
    .trend-card {
        background: rgba(255, 255, 255, 0.05);
        border-left: 4px solid #7c3aed;
        padding: 10px 15px;
        margin-bottom: 8px;
        border-radius: 4px;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    .trend-rank {
        font-weight: bold;
        color: #7c3aed;
        font-size: 1.2em;
    }

    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: #0f172a !important;
        border-right: 1px solid #334155;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 3. SESSION STATE INITIALIZATION ---
if 'logged_in' not in st.session_state: st.session_state['logged_in'] = False
if 'script_output' not in st.session_state: st.session_state['script_output'] = ""
if 'hook_ideas' not in st.session_state: st.session_state['hook_ideas'] = []
if 'image_history' not in st.session_state: st.session_state['image_history'] = []
if 'chat_history' not in st.session_state: st.session_state['chat_history'] = []
if 'plan_data' not in st.session_state:
    st.session_state['plan_data'] = pd.DataFrame([
        {"Content Title": "Organic Farming Tips", "Platform": "YouTube", "Time": "2026-02-01 10:00", "Status": "Draft"},
        {"Content Title": "Digital Payments 101", "Platform": "WhatsApp", "Time": "2026-02-05 18:30", "Status": "Scheduled"}
    ], columns=["Content Title", "Platform", "Time", "Status"])

# --- 4. LOGIC ENGINES ---
def generate_ai_script(topic, lang, tone):
    templates = {
        "Hindi": f"नमस्ते! '{topic}' पर यह स्क्रिप्ट विशेष रूप से तैयार है। [Hook] क्या आप जानते हैं कि {topic} भारत को बदल रहा है?",
        "Hinglish": f"Hey guys! Aaj hum '{topic}' cover karenge. [Hook] Seriously, you won't believe how {topic} works!",
        "Marathi": f"नमस्कार! '{topic}' या विषयावर तुमची Script तयार आहे. [Hook] {topic} मुळे होणारे बदल तुम्हाला माहित आहेत का?",
        "Tamil": f"வணக்கம்! '{topic}' பற்றிய ஸ்கிரிப்ட். [Hook] {topic} பாரதத்தை எப்படி மாற்றுகிறது என்று உங்களுக்குத் தெரியுமா?",
        "Bengali": f"নমস্কার! '{topic}' নিয়ে আপনার স্ক্রিপ্ট তৈরি। [Hook] আপনি কি জানেন {topic} আমাদের দেশ পরিবর্তন করছে?",
        "Gujarati": f"નમસ્તે! '{topic}' પર આ સ્ક્રિપ્ટ તૈયાર છે. [Hook] શું તમે જાણો છો કે {topic} ભારતને બદલી રહ્યું છે?"
    }
    base = templates.get(lang, f"Hello! Here is your professional script on {topic}...")
    return f"{base}\n\n[Intro: 0:00-0:20]\nHigh energy greeting + Hook statement to grab attention.\n\n[Body: 0:20-2:30]\n1. Why {topic} matters in the current Indian economy.\n2. Visual walkthrough of the core concept.\n3. Local case study: How a small town creator used this.\n\n[Closing]\nCall to action: Subscribe and comment 'Bharat' if you enjoyed this!"

def get_hooks(topic):
    return [
        f"🔥 Why everyone in India is talking about {topic} right now...",
        f"💡 The secret behind {topic} that big brands don't want you to know.",
        f"🛑 Stop scrolling! This {topic} insight will save you hours of work.",
        f"🚀 From Tier-3 cities to Global: How {topic} is the new goldmine.",
        f"🤯 I tried {topic} for 30 days and the results were shocking...",
        f"🇮🇳 How {topic} is empowering the youth of new Bharat."
    ]

# --- 5. DASHBOARDS ---

def login_signup_page():
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.image("https://img.icons8.com/fluency/96/india.png", width=80)
        st.title("IndiCreator AI")
        st.subheader("Solving for the Next Billion Users.")
        t1, t2 = st.tabs(["Secure Login", "Join Bharat's Elite Creators"])
        with t1:
            st.text_input("Creator ID / Email")
            st.text_input("Password", type="password")
            if st.button("Enter Dashboard"):
                st.session_state['logged_in'] = True
                st.rerun()
        with t2:
            st.text_input("Full Name")
            st.text_input("Work Email")
            c1, c2 = st.columns(2)
            with c1: st.text_input("Set Password", type="password")
            with c2: st.text_input("Confirm Password", type="password")
            st.selectbox("Main Content Niche", ["AgriTech", "FinTalk", "Education", "Lifestyle", "Tech Review", "Local Business"])
            if st.button("Register & Get 100 Free Credits"):
                st.success("Account Created Successfully! Welcome to the revolution.")

def dashboard_analytics():
    st.title("📊 Bharat Analytics Hub")
    st.markdown("Detailed cross-platform performance metrics and regional engagement data.")
    
    # ROW 1: KEY PERFORMANCE INDICATORS
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Lifetime Reach", "2.4M", "+12.5% Growth")
    m2.metric("Sentiment Score", "92.4%", "Positive 😊")
    m3.metric("Regional Impact", "Indore/Pune", "Tier-2 Peak")
    m4.metric("AI Credit Balance", "850/1000", "Gold Tier")

    st.divider()
    
    col_main, col_side = st.columns([2, 1], gap="large")
    
    with col_main:
        with st.container(border=True):
            st.subheader("🚀 AI-Generated Content Strategy (Top 6 Suggestions)")
            sug_df = pd.DataFrame({
                "Content Topic": ["Solar Pumps in UP", "5G for Rural Students", "Local SEO for Kirana", "Modern Farming Tech", "Handmade Craft Exports", "AI for Local Shops"],
                "Viral Match": ["99%", "96%", "91%", "88%", "82%", "79%"],
                "Effort": ["Low", "Medium", "Low", "High", "Medium", "Medium"],
                "Expected ROI": ["⭐⭐⭐⭐⭐", "⭐⭐⭐⭐", "⭐⭐⭐⭐⭐", "⭐⭐⭐", "⭐⭐⭐⭐", "⭐⭐⭐⭐"]
            })
            st.table(sug_df)
        
        st.write("") 
        with st.container(border=True):
            st.subheader("📈 Regional Engagement Pulse")
            st.caption("Tracking Reach, Language Retention, and Shareability Index across 10 vernacular zones.")
            chart_data = pd.DataFrame(
                np.random.rand(15, 4), 
                columns=['Hindi Zone', 'Marathi/Tamil', 'Retention Rate', 'Share Index']
            )
            st.line_chart(chart_data)
            
            # --- NEW ADDITION: FILLING THE EMPTY SPACE ---
            st.markdown("#### 📍 Top Regional Hubs (Hotspots)")
            reg_col1, reg_col2 = st.columns(2)
            with reg_col1:
                st.write("**City Activity**")
                st.dataframe({
                    "City": ["Indore", "Pune", "Lucknow", "Coimbatore", "Patna"],
                    "Growth": ["+45%", "+32%", "+28%", "+22%", "+19%"],
                    "Status": ["🔥 High", "📈 Steady", "📈 Steady", "⚖️ Stable", "⚖️ Stable"]
                }, hide_index=True)
            with reg_col2:
                st.write("**Language Retention Time**")
                st.bar_chart(np.random.randint(5, 15, 5))

    with col_side:
        with st.container(border=True):
            st.subheader("💰 Predictive Revenue Model")
            fig = go.Figure(go.Indicator(
                mode = "gauge+number",
                value = 48500,
                domain = {'x': [0, 1], 'y': [0, 1]},
                title = {'text': "Est. Monthly Income (INR)", 'font': {'size': 18}},
                gauge = {
                    'axis': {'range': [None, 100000], 'tickwidth': 1},
                    'bar': {'color': "#4f46e5"},
                    'bgcolor': "white",
                    'steps': [
                        {'range': [0, 50000], 'color': '#1e293b'},
                        {'range': [50000, 100000], 'color': '#334155'}]}))
            fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', font={'color': "white"}, height=280, margin=dict(t=50, b=10, l=10, r=10))
            st.plotly_chart(fig, use_container_width=True)
            st.info("💡 Kannada-language content is yielding 20% higher CPM this week.")

        with st.container(border=True):
            st.subheader("🔥 Trending in Bharat")
            # --- UNIQUE TRENDING DESIGN ---
            trends = [
                ("#AIforIndia", "High"), ("#AgriGrowth", "Very High"), ("#DigitalGully", "Medium"), 
                ("#StartupIndore", "Medium"), ("#BudgetVibe", "Viral"), ("#RegionalPride", "High"), 
                ("#MakeInIndia", "High"), ("#SkillBharat", "Medium"), ("#FarmerFirst", "High"), ("#NewIndiaTech", "Medium")
            ]
            for i, (t, vol) in enumerate(trends):
                st.markdown(f"""
                    <div class="trend-card">
                        <div>
                            <span class="trend-rank">#{i+1}</span>
                            <span style="margin-left:15px; font-weight:500;">{t}</span>
                        </div>
                        <span style="background:#4f46e5; padding:2px 8px; border-radius:10px; font-size:0.7em;">{vol}</span>
                    </div>
                """, unsafe_allow_html=True)

def script_genius_page():
    st.title("✍️ Multilingual Script Genius")
    c1, c2 = st.columns([1, 1.2], gap="large")
    
    with c1:
        with st.container(border=True):
            st.subheader("Configuration Engine")
            topic = st.text_input("Content Topic", placeholder="e.g. Benefits of PM-Kisan Scheme")
            lang = st.selectbox("Choose Language", ["Hindi", "Hinglish", "English", "Marathi", "Tamil", "Bengali", "Gujarati", "Kannada"])
            tone = st.select_slider("Vibe", ["Funny", "Casual", "Professional", "Urgent", "Inspirational"])
            
            if st.button("Generate Script & Hooks"):
                with st.spinner("AI is crafting your story..."):
                    time.sleep(1.5)
                    st.session_state['script_output'] = generate_ai_script(topic, lang, tone)
                    st.session_state['hook_ideas'] = get_hooks(topic)
            
            if st.session_state['hook_ideas']:
                st.divider()
                st.subheader("🪝 Viral Hook Suggestions")
                for hook in st.session_state['hook_ideas']:
                    st.write(hook)

    with c2:
        with st.container(border=True):
            st.subheader("📝 Script Storyboard Editor")
            script_area = st.text_area("Live Editor", value=st.session_state['script_output'], height=520, key="editor_text")
            
            col_b1, col_b2, col_b3 = st.columns(3)
            with col_b1: 
                if st.button("✨ Auto-Refine"):
                    with st.spinner("Polishing language..."):
                        time.sleep(1)
                        st.session_state['script_output'] = st.session_state['script_output'].replace("[Hook]", "[MODIFIED VIRAL HOOK]")
                        st.success("Script optimized for engagement!")
                        st.rerun()
            with col_b2: 
                if st.button("🔊 Voiceover Preview"):
                    with st.spinner("Generating AI Audio..."):
                        time.sleep(2)
                        st.audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3")
                        st.info("Sample AI Voiceover generated based on your script.")
            with col_b3: st.button("📥 Export PDF")

def visual_studio_page():
    st.title("🎨 AI Visual Studio")
    st.write("Generate high-conversion thumbnails tailored for the Indian viewer.")
    
    with st.container(border=True):
        prompt = st.text_area("Describe your visual concept:", placeholder="An Indian youth using a laptop in a bright village field, modern vibe, high saturation...")
        
        col1, col2, col3 = st.columns(3)
        with col1: style = st.selectbox("Design Style", ["Cinematic", "Anime-Bharat", "Minimalist", "3D Render", "Watercolor"])
        with col2: mood = st.selectbox("Lighting", ["Golden Hour", "Studio Bright", "Neon Tech", "Natural"])
        with col3: ratio = st.radio("Format", ["16:9 (YouTube)", "9:16 (Reels)", "1:1 (Post)"])
        
        if st.button("Generate Masterpiece"):
            with st.spinner("Painting with AI..."):
                time.sleep(2)
                url = f"https://picsum.photos/seed/{random.randint(1,999)}/1280/720"
                st.session_state['image_history'].insert(0, url)
            
    if st.session_state['image_history']:
        st.write("")
        st.image(st.session_state['image_history'][0], caption="AI Generated Result", use_container_width=True)
        st.subheader("History")
        st.image(st.session_state['image_history'][:4], width=260)

def smart_planner_page():
    st.title("📅 Smart Content Calendar")
    c1, c2 = st.columns([1, 2], gap="large")
    with c1:
        with st.container(border=True):
            st.subheader("Schedule Post")
            t = st.text_input("Video/Post Title")
            p = st.selectbox("Select Platform", ["YouTube", "Instagram", "WhatsApp Channel", "LinkedIn", "Facebook", "ShareChat"])
            dt = st.date_input("Date")
            tm = st.time_input("AI Suggested Peak Time")
            if st.button("Sync to Calendar"):
                new_entry = {"Content Title": t, "Platform": p, "Time": f"{dt} {tm}", "Status": "Ready"}
                st.session_state['plan_data'] = pd.concat([st.session_state['plan_data'], pd.DataFrame([new_entry])], ignore_index=True)
                st.success("Calendar Updated!")
    with c2:
        with st.container(border=True):
            st.subheader("Your Content Pipeline")
            st.table(st.session_state['plan_data'])

def trend_radar_page():
    st.title("📡 Trend Radar")
    st.write("Live analysis of trending topics across Bharat's digital landscape.")
    
    with st.container(border=True):
        df_t = pd.DataFrame({
            'Topic': ['Govt Schemes', 'AI Learning', 'Smart Farming', 'UPI Lite', 'Village Vlogs', 'Crypto India', '5G Tech', 'Jobs 2026'],
            'Momentum': np.random.randint(40, 100, 8),
            'Volume': np.random.randint(1000, 50000, 8)
        })
        fig = px.scatter(df_t, x="Momentum", y="Volume", size="Volume", text="Topic", 
                         title="Market Sentiment Clusters", color="Momentum", template="plotly_dark")
        fig.update_layout(height=450)
        st.plotly_chart(fig, use_container_width=True)
    
    st.warning("🚨 Alert: 'Digital Shiksha' momentum is rising in West Bengal and Odisha.")

def engagement_optimizer_page():
    st.title("🚀 Engagement Optimizer")
    with st.container(border=True):
        text = st.text_area("Paste your draft caption or post here:", height=200)
        if st.button("Run AI Diagnostics"):
            st.subheader("Diagnostic Results")
            col_res1, col_res2 = st.columns(2)
            with col_res1:
                st.success("Readability Score: 8.5/10 (High)")
                st.info("Language: Perfect mix of Regional + English")
                st.write("✅ Uses relatable local idioms.")
            with col_res2:
                st.error("CTA Missing: Add 'Follow for more' at the end.")
                st.warning("Visual Cue: Add more emojis for Instagram reach.")
                st.write("⚠️ Hook is slightly too long (12 words).")

def brand_kit_page():
    st.title("🛡️ Brand Identity Kit")
    with st.container(border=True):
        st.text_input("Creator Name", "BharatInfluencer_AI")
        col_cp1, col_cp2 = st.columns(2)
        with col_cp1: st.color_picker("Brand Primary Color", "#4f46e5")
        with col_cp2: st.color_picker("Accent Color", "#10b981")
        st.file_uploader("Upload Profile Logo/Watermark")
        st.divider()
        st.subheader("Standard Taglines")
        st.text_input("Tagline 1", "Empowering Bharat with Tech")
        st.text_input("Tagline 2", "Digital Growth for Every Village")
        st.button("Save Brand Vault")

def settings_page():
    st.title("⚙️ System Settings")
    with st.container(border=True):
        st.subheader("AI Model Preferences")
        st.toggle("Use GPT-4o for High-Precision Scripts", value=True)
        st.toggle("Auto-generate Marathi/Tamil subtitles")
        st.toggle("Cloud Sync for Visual Studio")
        st.divider()
        st.subheader("Account & Security")
        st.write("Current Plan: **Enterprise Bharat Pro**")
        if st.button("Logout of Session"):
            st.session_state['logged_in'] = False
            st.rerun()

# --- 6. NAVIGATION LOGIC ---
if not st.session_state['logged_in']:
    login_signup_page()
else:
    st.sidebar.title("🇮🇳 IndiCreator AI")
    st.sidebar.caption("v4.0.2 Stable | Bharat-First")
    st.sidebar.markdown("---")
    
    nav_choice = st.sidebar.radio("Navigation", [
        "📊 Analytics Hub", "✍️ Script Genius", "🎨 Visual Studio", 
        "📅 Smart Planner", "📡 Trend Radar", "🚀 Engagement Optimizer",
        "🛡️ Brand Kit", "⚙️ Settings"
    ])
    
    st.sidebar.markdown("---")
    st.sidebar.subheader("AI Quota")
    st.sidebar.progress(85, text="850 / 1000 Credits")
    
    if nav_choice == "📊 Analytics Hub": dashboard_analytics()
    elif nav_choice == "✍️ Script Genius": script_genius_page()
    elif nav_choice == "🎨 Visual Studio": visual_studio_page()
    elif nav_choice == "📅 Smart Planner": smart_planner_page()
    elif nav_choice == "📡 Trend Radar": trend_radar_page()
    elif nav_choice == "🚀 Engagement Optimizer": engagement_optimizer_page()
    elif nav_choice == "🛡️ Brand Kit": brand_kit_page()
    elif nav_choice == "⚙️ Settings": settings_page()

# --- FOOTER ---
st.markdown("---")
st.caption("Built with ❤️ for the Next 100M Creators | © 2026 IndiCreator AI")