import streamlit as st

st.set_page_config(page_title="PC Configuration Advisor", page_icon="💻", layout="wide")

st.title("💻 Global PC & Laptop Configuration Advisor AI")
st.write("Welcome! Choose your budget, purpose, and country to get the best PC or laptop suggestions with performance scores and prices.")

st.header("🎯 Step 1: Select Your Requirements")
budget = st.slider("Select your budget (in USD)", 300, 5000, 1000)
purpose = st.selectbox("Select your main purpose", ["Gaming", "Video Editing", "Office Work", "AI / 3D Rendering"])
country = st.selectbox("Select your country", ["Pakistan", "USA", "UK", "India", "Germany"])

st.header("🧠 AI Recommendation (Demo Mode)")
st.info("This is a demo. AI recommendation will be added when connected to OpenAI API.")
if st.button("Generate Recommendation"):
    st.success(f"For **{purpose}**, under **${budget}**, a mid-tier configuration with Ryzen 5 or i5 CPU, 16GB RAM, and RTX 3060 GPU is ideal in **{country}**.")
    st.progress(80)

st.caption("🌍 Multi-language and real-time currency conversion coming soon!")
