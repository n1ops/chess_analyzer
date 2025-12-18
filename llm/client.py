import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def get_llm_insight(prompt):
    response = client.chat.completions.create(
        model="gpt-5-nano",
        messages=[
            {"role": "system", "content": "You are a concise, instructive chess coach."},
            {"role": "user", "content": prompt}
        ],
    )

    return response.choices[0].message.content.strip()
