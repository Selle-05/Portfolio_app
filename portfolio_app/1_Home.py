import streamlit as st

st.title("🏠 Home")

st.markdown("""
<style>
body {
    background-color: #ffe6f0;
}
h2 {
    color: #ff4da6;
}
h4 {
    color: #cc0066;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div style="text-align: center;">
    <img src="../image.jpg" width="180" style="border-radius: 50%;">
</div>
""", unsafe_allow_html=True)

st.markdown("<h2 style='text-align: center;'>Hi, I'm Villaruel Jeselle C 👋</h2>", unsafe_allow_html=True)

st.markdown("<h4 style='text-align: center;'>Code Learner Today | Future Developer Tomorrow 💻</h4>", unsafe_allow_html=True)

st.info("Welcome to my portfolio! Explore my work and skills.")