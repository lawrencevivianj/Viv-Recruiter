import streamlit as st
from google import genai

st.set_page_config(page_title="Viv — AI Recruiting", page_icon="🎯")

# 1. Setup API Key
with st.sidebar:
    api_key = st.text_input("Enter Google API Key", type="password")
    role = st.text_input("Target Role (Required)")
    company = st.text_input("Company Name")
    st.info("Get a free key at aistudio.google.com")

if api_key and role:
    client = genai.Client(api_key=api_key)
    
    st.title("Viv — AI Recruiting Assistant")
    
    # 2. Files
    jd_file = st.file_uploader("Upload Job Description", type=['txt', 'pdf'])
    cv_files = st.file_uploader("Upload CVs", type=['txt', 'pdf'], accept_multiple_files=True)

    # 3. Actions
    action = st.selectbox("Quick Actions", [
        "Select an action...",
        "🔍 Boolean Search",
        "📝 Write Job Description",
        "📋 Screen CVs",
        "💰 Salary Intel"
    ])

    if action != "Select an action...":
        # Build System Prompt
        instruction = f"You are Viv, an IT Recruiter. Role: {role}. Company: {company}."
        
        if st.button("Generate Response"):
            with st.spinner("Viv is thinking..."):
                response = client.models.generate_content(
                    model="gemini-1.5-flash",
                    contents=f"Perform this action: {action} for the role of {role}",
                    config={'system_instruction': instruction}
                )
                st.markdown(response.text)
else:
    st.warning("Please enter your API Key and a Role Name in the sidebar to start.")
