import streamlit as st
from analyzer import extract_text, analyze_resume

st.set_page_config(page_title="AI Resume Analyzer")

st.title("📄 AI Resume Analyzer")
st.write("Upload your resume and check how well it matches a job role")

# Upload PDF
uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

# Select role
role = st.selectbox("Select Job Role", [
    "Data Scientist",
    "Web Developer",
    "AI Engineer"
])

if uploaded_file:
    text = extract_text(uploaded_file)

    st.subheader("Analysis Result")

    found, missing, score = analyze_resume(text, role)

    st.write(f"### 📊 Match Score: {score}%")

    st.write("### ✅ Skills Found")
    if found:
        for skill in found:
            st.success(skill)
    else:
        st.write("No matching skills found")

    st.write("### ❌ Missing Skills")
    if missing:
        for skill in missing:
            st.error(skill)
    else:
        st.write("No missing skills")