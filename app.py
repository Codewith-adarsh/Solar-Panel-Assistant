import streamlit as st
from PIL import Image
import time
import plotly.express as px
import pandas as pd

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Solar AI Dashboard",
    page_icon="☀️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Main Background */
.stApp {
    background: linear-gradient(
        135deg,
        #eff6ff 0%,
        #dbeafe 40%,
        #bfdbfe 100%
    );
    color: #0f172a;
}

/* Hide Streamlit Branding */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* Sidebar */
[data-testid="stSidebar"] {
    background: rgba(255,255,255,0.7);
    border-right: 1px solid rgba(255,255,255,0.5);
    backdrop-filter: blur(12px);
}

/* Hero Section */
.hero {
    text-align: center;
    padding: 30px 20px;
}

.hero-title {
    font-size: 58px;
    font-weight: 800;
    line-height: 1.2;
    background: linear-gradient(to right, #2563eb, #38bdf8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-subtitle {
    font-size: 18px;
    color: #475569;
    margin-top: 12px;
}

/* Glass Cards */
.glass-card {
    background: rgba(255,255,255,0.55);
    border-radius: 28px;
    padding: 28px;
    border: 1px solid rgba(255,255,255,0.6);
    backdrop-filter: blur(16px);
    box-shadow: 0 8px 30px rgba(59,130,246,0.12);
    transition: all 0.3s ease;
}

.glass-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 12px 40px rgba(59,130,246,0.18);
}

/* Upload Box */
.upload-box {
    border: 2px dashed #38bdf8;
    border-radius: 22px;
    padding: 55px;
    text-align: center;
    background: rgba(255,255,255,0.45);
    transition: 0.3s;
}

.upload-box:hover {
    box-shadow: 0 0 25px rgba(56,189,248,0.25);
    transform: scale(1.01);
}

/* Buttons */
.stButton > button {
    width: 100%;
    height: 52px;
    border-radius: 999px;
    border: none;
    background: linear-gradient(to right, #38bdf8, #2563eb);
    color: white;
    font-size: 17px;
    font-weight: 600;
    transition: all 0.3s ease;
    box-shadow: 0 8px 22px rgba(59,130,246,0.2);
}

.stButton > button:hover {
    transform: scale(1.03);
    box-shadow: 0 10px 28px rgba(59,130,246,0.3);
}

/* Radio Buttons */
div[role="radiogroup"] {
    gap: 18px;
}

/* Input Fields */
.stTextInput input,
.stNumberInput input {
    border-radius: 16px !important;
    border: 1px solid #bfdbfe !important;
    background: rgba(255,255,255,0.75) !important;
    color: #0f172a !important;
}

/* Metric Cards */
.metric-card {
    background: rgba(255,255,255,0.6);
    padding: 22px;
    border-radius: 22px;
    text-align: center;
    border: 1px solid rgba(255,255,255,0.5);
    margin-top: 10px;
}

.metric-title {
    color: #475569;
    font-size: 14px;
    margin-bottom: 8px;
}

.metric-value {
    font-size: 30px;
    font-weight: 700;
    color: #0f172a;
}

/* Footer */
.footer {
    text-align: center;
    color: #475569;
    padding-top: 50px;
    padding-bottom: 20px;
    font-size: 14px;
}

/* Section Title */
.section-title {
    font-size: 24px;
    font-weight: 700;
    margin-bottom: 18px;
    color: #0f172a;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
with st.sidebar:

    st.markdown("""
    <h1 style='text-align:center;'>☀️</h1>
    <h2 style='text-align:center;color:#2563eb;'>
    Solar AI
    </h2>
    """, unsafe_allow_html=True)

    st.markdown("---")

    menu = st.radio(
        "Navigation",
        ["🏠 Dashboard", "📂 Upload History", "⚙️ Settings"]
    )

    st.markdown("---")

    st.success("AI Engine Online")
    st.info("Light Blue Premium Theme")

# ---------------- HERO SECTION ----------------
st.markdown("""
<div class="hero">

<div class="hero-title">
☀️ Advanced Rooftop Solar Panel Feasibility Analyzer
</div>

<div class="hero-subtitle">
AI-powered rooftop solar feasibility and energy estimation platform
</div>

</div>
""", unsafe_allow_html=True)

# ---------------- MAIN LAYOUT ----------------
left, right = st.columns([1.3, 1])

# ---------------- LEFT PANEL ----------------
with left:

    st.markdown('<div class="glass-card">', unsafe_allow_html=True)

    st.markdown("""
    <div class="section-title">
    📤 Upload & Analysis
    </div>
    """, unsafe_allow_html=True)

    method = st.radio(
        "Select Input Method",
        ["📸 Upload Image", "📍 Coordinates"],
        horizontal=True
    )

    # -------- Upload Image --------
    if method == "📸 Upload Image":

        st.markdown("""
        <div class="upload-box">
            <h2>📸 Upload Rooftop Image</h2>
            <p>Drag & Drop rooftop image here</p>
            <p style='color:#64748b;'>
            Supported formats: JPG, JPEG, PNG
            </p>
        </div>
        """, unsafe_allow_html=True)

        uploaded_file = st.file_uploader(
            "",
            type=["jpg", "jpeg", "png"]
        )

        if uploaded_file:
            image = Image.open(uploaded_file)

            st.markdown("### 🖼️ Uploaded Preview")

            st.image(
                image,
                use_container_width=True
            )

    # -------- Coordinates --------
    else:

        st.markdown("### 📍 Location Coordinates")

        c1, c2 = st.columns(2)

        with c1:
            latitude = st.text_input(
                "Latitude",
                "28.6139"
            )

        with c2:
            longitude = st.text_input(
                "Longitude",
                "77.2090"
            )

        st.info("🌍 AI will estimate solar feasibility using geo-location.")

    st.markdown("##")

    # -------- Buttons --------
    b1, b2, b3 = st.columns(3)

    with b1:
        analyze = st.button("⚡ Analyze")

    with b2:
        clear = st.button("🗑️ Clear")

    with b3:
        download = st.button("⬇️ Report")

    st.markdown("</div>", unsafe_allow_html=True)

# ---------------- RIGHT PANEL ----------------
with right:

    st.markdown('<div class="glass-card">', unsafe_allow_html=True)

    st.markdown("""
    <div class="section-title">
    📊 AI Analysis Results
    </div>
    """, unsafe_allow_html=True)

    if analyze:

        with st.spinner("Analyzing rooftop with AI..."):
            time.sleep(2)

        # -------- Metrics --------
        m1, m2 = st.columns(2)

        with m1:
            st.markdown("""
            <div class="metric-card">
                <div class="metric-title">
                Solar Capacity
                </div>

                <div class="metric-value">
                12.4 kW
                </div>
            </div>
            """, unsafe_allow_html=True)

        with m2:
            st.markdown("""
            <div class="metric-card">
                <div class="metric-title">
                ROI Period
                </div>

                <div class="metric-value">
                4.2 Years
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("##")

        st.progress(85)
        st.caption("Feasibility Score: 85%")

        # -------- Chart --------
        data = pd.DataFrame({
            "Month": [
                "Jan","Feb","Mar","Apr",
                "May","Jun","Jul","Aug",
                "Sep","Oct","Nov","Dec"
            ],
            "Energy": [
                420,480,530,610,
                700,760,780,740,
                680,590,500,430
            ]
        })

        fig = px.line(
            data,
            x="Month",
            y="Energy",
            markers=True,
            title="Monthly Energy Generation"
        )

        fig.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font_color='#0f172a'
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # -------- Savings --------
        s1, s2 = st.columns(2)

        with s1:
            st.success("💰 Annual Savings: ₹1,24,000")

        with s2:
            st.info("🌱 CO₂ Reduction: 18 Tons/year")

    else:

        st.info("AI analysis results will appear here.")

    st.markdown("</div>", unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown("""
<div class="footer">
Powered by Gemini AI ✨ | Built with Streamlit
</div>
""", unsafe_allow_html=True)