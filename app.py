import streamlit as st
from agent import run_agent

st.title("🚀 Business AI Agent")

task = st.text_area("Enter your business task")

if st.button("Run AI"):
    result = run_agent(task)
    st.write(result)
