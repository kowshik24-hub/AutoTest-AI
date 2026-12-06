import streamlit as st
import ollama

convo = []

# Function to interact with AI using Ollama
def stream_response(prompt):
    convo.append({'role': 'user', 'content': prompt})
    response = ''
    stream = ollama.chat(model='llama3.1:8b', messages=convo, stream=True)
    for chunk in stream:
        response += chunk['message']['content']
        print(chunk['message']['content'], end='', flush=True)
    convo.append({'role': 'assistant', 'content': response})
    return response

# Function to generate test cases using NLP insights
def generate_test_cases(requirement):
    prompt = f"Generate software test cases based on the following requirement: {requirement}"
    return stream_response(prompt)

# Function to analyze test coverage
def analyze_test_coverage(code_snippet):
    prompt = f"Analyze the following code snippet and determine test coverage gaps: {code_snippet}"
    return stream_response(prompt)

# Function to recommend bug fixes
def recommend_bug_fixes(error_log):
    prompt = f"Suggest bug fixes based on the following error logs: {error_log}"
    return stream_response(prompt)

# Streamlit UI
st.title("AutoTest AI: Automated Software Testing Framework")
st.header("Harnessing Deep Learning and NLP for Software Testing")

# Step 1: Input Software Requirement for Test Case Generation
st.subheader("Step 1: Generate Test Cases")
requirement = st.text_area("Enter software requirement:")
if st.button("Generate Test Cases"):
    if requirement:
        st.write("**Generated Test Cases:**")
        st.write(generate_test_cases(requirement))
    else:
        st.error("Please enter a software requirement.")

# Step 2: Analyze Test Coverage from Code Snippet
st.subheader("Step 2: Analyze Test Coverage")
code_snippet = st.text_area("Enter code snippet:")
if st.button("Analyze Test Coverage"):
    if code_snippet:
        st.write("**Test Coverage Analysis:**")
        st.write(analyze_test_coverage(code_snippet))
    else:
        st.error("Please enter a code snippet.")

# Step 3: Bug Detection and Fix Suggestions
st.subheader("Step 3: Bug Detection and Fixes")
error_log = st.text_area("Enter error logs:")
if st.button("Recommend Bug Fixes"):
    if error_log:
        st.write("**Suggested Bug Fixes:**")
        st.write(recommend_bug_fixes(error_log))
    else:
        st.error("Please enter error logs.")
