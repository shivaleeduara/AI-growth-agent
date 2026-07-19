import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def research_company(company_name):

    prompt = f"""
Research the company "{company_name}".

Return ONLY valid JSON in exactly this format:

{{
    "company": "",
    "industry": "",
    "website": "",
    "description": "",
    "why_good_sponsor": ""
}}
"""

    print(f"Researching {company_name}...")

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
        response_format={"type": "json_object"}
    )

    return json.loads(response.choices[0].message.content)