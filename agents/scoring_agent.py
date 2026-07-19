import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def score_company(company_info):

    prompt = f"""
Rate this company from 0-100 for sponsorship potential.

Consider:

- Brand visibility
- Marketing budget
- Audience fit
- Growth stage
- Likelihood of replying

Company:

{company_info}

Return ONLY the integer.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content.strip()