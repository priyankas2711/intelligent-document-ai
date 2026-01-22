import streamlit as st
import json
import subprocess
import os
import sys

# -------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------
st.set_page_config(
    page_title="Intelligent Document AI",
    page_icon="📄",
    layout="wide"
)

# -------------------------------------------------
# CUSTOM CSS (DARK PURPLE UI)
# -------------------------------------------------
st.markdown("""
<style>
.stApp {
    background: radial-gradient(circle at top left, #2b1055, #090014);
    color: white;
}

#MainMenu, footer, header {
    visibility: hidden;
}

.card {
    background: rgba(255,255,255,0.06);
    border-radius: 18px;
    padding: 20px;
    box-shadow: 0 0 25px rgba(160,80,255,0.2);
}

.section-title {
    font-size: 28px;
    font-weight: 700;
    margin: 30px 0 10px 0;
}

.subtitle {
    color: #c9b6ff;
    font-size: 16px;
}

.stButton>button {
    background: linear-gradient(90deg, #7f00ff, #e100ff);
    color: white;
    border-radius: 14px;
    padding: 0.7em 1.6em;
    border: none;
    font-weight: 600;
    font-size: 16px;
}

.stButton>button:hover {
    box-shadow: 0 0 20px #b14cff;
    transform: scale(1.03);
}
</style>
""", unsafe_allow_html=True)

# -------------------------------------------------
# HERO SECTION
# -------------------------------------------------
st.markdown("""
<div style="text-align:center; margin-top:40px;">
    <h1>📄 Intelligent Document AI</h1>
    <p class="subtitle">
        Automated invoice understanding for banking & finance
    </p>
</div>
""", unsafe_allow_html=True)

# STATS
m1, m2, m3, m4 = st.columns(4)
m1.metric("Documents Processed", "500+")
m2.metric("Accuracy", "95%+")
m3.metric("Avg Latency", "3.8s")
m4.metric("Cost / Doc", "$0.002")

# -------------------------------------------------
# UPLOAD SECTION
# -------------------------------------------------
st.markdown("<div class='section-title'>📤 Upload Invoice</div>", unsafe_allow_html=True)

st.markdown("<div class='card'>", unsafe_allow_html=True)

uploaded_file = st.file_uploader(
    "Upload invoice PDF",
    type=["pdf"]
)

run = st.button("🚀 Run Extraction")

st.markdown("</div>", unsafe_allow_html=True)

# -------------------------------------------------
# PROCESSING & RESULTS
# -------------------------------------------------
if uploaded_file and run:
    os.makedirs("input_docs", exist_ok=True)
    os.makedirs("sample_output", exist_ok=True)

    # Save uploaded PDF
    with open("input_docs/sample.pdf", "wb") as f:
        f.write(uploaded_file.read())

    # Run backend safely (NO check=True)
    with st.spinner("Processing document..."):
        process = subprocess.run(
            [sys.executable, "executable.py"],
            capture_output=True,
            text=True
        )

    # If backend failed, show real error
    if process.returncode != 0:
        st.error("❌ Extraction failed")
        st.subheader("Backend Error")
        st.code(process.stderr)
        st.stop()

    st.success("✅ Extraction completed successfully")

    # Load result
    try:
        with open("sample_output/result.json") as f:
            result = json.load(f)
    except Exception as e:
        st.error("❌ Could not read result.json")
        st.code(str(e))
        st.stop()

    fields = result["fields"]

    # -------------------------------------------------
    # RESULTS
    # -------------------------------------------------
    st.markdown("<div class='section-title'>🧾 Extracted Fields</div>", unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)

    c1.markdown(
        f"<div class='card'><b>Dealer Name</b><br>{fields['dealer_name']}</div>",
        unsafe_allow_html=True
    )
    c2.markdown(
        f"<div class='card'><b>Model Name</b><br>{fields['model_name']}</div>",
        unsafe_allow_html=True
    )
    c3.markdown(
        f"<div class='card'><b>Horse Power</b><br>{fields['horse_power']}</div>",
        unsafe_allow_html=True
    )
    c4.markdown(
        f"<div class='card'><b>Asset Cost</b><br>{fields['asset_cost']}</div>",
        unsafe_allow_html=True
    )

    # Signature & Stamp
    s1, s2 = st.columns(2)
    s1.markdown(
        f"<div class='card'>✍️ <b>Signature Present</b><br>{fields['signature']['present']}</div>",
        unsafe_allow_html=True
    )
    s2.markdown(
        f"<div class='card'>🟣 <b>Stamp Present</b><br>{fields['stamp']['present']}</div>",
        unsafe_allow_html=True
    )

    # -------------------------------------------------
    # METRICS
    # -------------------------------------------------
    st.markdown("<div class='section-title'>📊 Processing Metrics</div>", unsafe_allow_html=True)

    k1, k2, k3 = st.columns(3)
    k1.metric("Confidence Score", result["confidence"])
    k2.metric("Processing Time (s)", result["processing_time_sec"])
    k3.metric("Cost (USD)", result["cost_estimate_usd"])

    # -------------------------------------------------
    # DOWNLOAD
    # -------------------------------------------------
    st.markdown("<div class='section-title'>⬇️ Download Output</div>", unsafe_allow_html=True)

    st.download_button(
        label="Download result.json",
        data=json.dumps(result, indent=2),
        file_name="result.json",
        mime="application/json"
    )

else:
    st.info("👆 Upload a PDF and click **Run Extraction** to begin")
