import os
import json
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

# Load the API key from the .env file
load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")
MODEL = "openai/gpt-oss-120b"

st.set_page_config(page_title="AI Study Notes & Quiz Generator", page_icon="📚")
st.title("📚 AI Study Notes & Quiz Generator")
st.write("Enter a topic to get short study notes and a 5-question quiz.")


def generate_content(topic):
    """Ask the AI for notes and 5 MCQs, and return them as a Python dict."""
    client = Groq(api_key=API_KEY)
    prompt = f"""
Create study material for the topic: "{topic}".
Return ONLY valid JSON in exactly this format:
{{
  "notes": "short study notes in 6-8 simple sentences",
  "questions": [
    {{
      "question": "question text",
      "options": ["option 1", "option 2", "option 3", "option 4"],
      "answer": "A"
    }}
  ]
}}
Include exactly 5 questions. The answer must be a single letter: A, B, C or D.
"""
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"},
        temperature=0.4,
    )
    return json.loads(response.choices[0].message.content)


topic = st.text_input("Study topic", placeholder="e.g. Artificial Intelligence")

if st.button("Generate Study Notes"):
    if not API_KEY:
        st.error("API key not found. Add GROQ_API_KEY to your .env file.")
    elif not topic.strip():
        st.warning("Please enter a topic first.")
    else:
        try:
            with st.spinner("Generating..."):
                data = generate_content(topic.strip())

            st.subheader("📝 Study Notes")
            st.write(data["notes"])

            st.subheader("❓ Quiz")
            for i, q in enumerate(data["questions"], start=1):
                st.markdown(f"**Q{i}. {q['question']}**")
                for letter, option in zip("ABCD", q["options"]):
                    st.write(f"{letter}. {option}")

            with st.expander("✅ Show Answer Key"):
                for i, q in enumerate(data["questions"], start=1):
                    st.write(f"Q{i}: {q['answer']}")

        except json.JSONDecodeError:
            st.error("The AI returned an unexpected format. Please try again.")
        except Exception as e:
            st.error(f"Something went wrong: {e}")