import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def run_agent(task):
    response = client.responses.create(
        model="gpt-4.1-mini",
        input=task
    )
    return response.output_text
