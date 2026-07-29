import streamlit as st
import re

st.set_page_config(page_title="Password Strength Analyzer", page_icon="🔒")

st.title("🔒 Password Strength Analyzer")

password = st.text_input("Enter your Password", type="password")

if st.button("Check Password"):

    score = 0
    feedback = []

    if len(password) >= 8:
        score += 20
    else:
        feedback.append("❌ Password should be at least 8 characters long.")

    if re.search(r"[A-Z]", password):
        score += 20
    else:
        feedback.append("❌ Add at least one uppercase letter.")

    if re.search(r"[a-z]", password):
        score += 20
    else:
        feedback.append("❌ Add at least one lowercase letter.")

    if re.search(r"\d", password):
        score += 20
    else:
        feedback.append("❌ Add at least one number.")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 20
    else:
        feedback.append("❌ Add at least one special character.")

    st.subheader("Result")

    st.progress(score)

    if score == 100:
        st.success("🟢 Strong Password")
    elif score >= 60:
        st.warning("🟡 Medium Password")
    else:
        st.error("🔴 Weak Password")

    st.write(f"**Score:** {score}/100")

    if feedback:
        st.subheader("Suggestions")
        for item in feedback:
            st.write(item)