import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

from utils.persona import detect_persona
#from utils.rag import get_answer
from utils.escalation import should_escalate, handoff_summary

# ---------------------------
# Load API Key
# ---------------------------
load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# ---------------------------
# Streamlit Page
# ---------------------------
st.set_page_config(
    page_title="Persona Adaptive Customer Support Agent",
    page_icon="🤖"
)

st.title("🤖 Persona Adaptive Customer Support Agent")

st.write("AI-powered Customer Support using Gemini + RAG")

# ---------------------------
# User Input
# ---------------------------
user_query = st.text_area(
    "Enter your question"
)

# ---------------------------
# Submit Button
# ---------------------------
if st.button("Submit"):

    if user_query.strip() == "":
        st.warning("Please enter a question.")

    else:

        # Persona Detection
        persona = detect_persona(user_query)

        st.subheader("Detected Persona")
        st.success(persona)

        # Retrieve Knowledge
        context, sources = get_answer(user_query)

        st.subheader("Retrieved Sources")

        if len(sources) == 0:
            st.write("No sources found.")
        else:
            for source in sources:
                st.write("•", source)

        # Prompt
        prompt = f"""
You are a helpful customer support assistant.

Detected Persona:
{persona}

Use ONLY the context below to answer.

Context:
{context}

User Question:
{user_query}

Instructions:
- Do not make up information.
- If the answer is not present in the context, reply:
'I couldn't find this information in the support documents.'
"""

        # Gemini Response
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        st.subheader("Generated Response")
        st.write(response.text)

        # Escalation
        if should_escalate(user_query, context):

            st.error("Escalated to Human Support")

            summary = handoff_summary(
                persona,
                user_query,
                sources
            )

            st.subheader("Human Handoff Summary")
            st.json(summary)