import streamlit as st

import requests

st.title("Resume Screener")

job_description = st.text_area(
    "Enter Job Description",
    height=200
)

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)
button_clicked = st.button("Analyze Resume")

if button_clicked:
    # Run all analysis code

    
    if uploaded_file is None:
        st.error("Please upload a resume")
    
    elif not job_description.strip():
        st.error("Please enter a Job Description")

    else:
        files = {
            "file": (
                uploaded_file.name,
                uploaded_file.getvalue(),
                "application/pdf"
            )
        }
        data = {
            "job_description": job_description
        }

        response = requests.post(
            "http://localhost:8000/upload-resume",
            files=files,
            data=data
        )

        st.write("Status:", response.status_code)
        st.write("Raw Response:", response.text)

        if response.status_code == 200:
            data = response.json()
            st.success("Resume Uploaded")
            st.write("Similarity Score:",round(data["similarity_score"] * 100, 2), "%")