import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def generate_email(company):

    prompt = f"""
Write a professional sponsorship outreach email.

Company Information:

{company}

Requirements:

- Personalized
- Friendly
- Professional
- Around 150 words
- End with a clear call to action

Return only the email.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7
    )

    return response.choices[0].message.content