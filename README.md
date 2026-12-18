# AI Study Notes & Quiz Generator

A beginner-friendly web app that creates short study notes and a 5-question
multiple-choice quiz for any topic you type in.

Built for the DAKH EDU SOLUTIONS Generative AI internship.

**Author:** CHANGE THIS (your full name)

## Features
- Enter any study topic
- Generates short AI study notes
- Generates 5 multiple-choice questions
- Answer key that stays hidden until you click it
- Error handling for a missing API key, an empty topic and API errors

## Technologies Used
- Python
- Streamlit
- Groq API (model: openai/gpt-oss-120b)
- python-dotenv

## How to Run
1. Install Python.
2. Create a virtual environment: `py -m venv venv`
3. Activate it: `venv\Scripts\activate`
4. Install the packages: `python -m pip install -r requirements.txt`
5. Create a `.env` file (copy `.env.example`) and add your own key:
   `GROQ_API_KEY=your_key_here`
6. Run the app: `python -m streamlit run app.py`

## Security Note
The API key is kept in a `.env` file, which is listed in `.gitignore`.
Never upload your real key.

## Note
AI-generated content may contain mistakes. Check the answers before using them.