import openai
from config.settings import SETTINGS

openai.api_key = SETTINGS["openai_api_key"]

def prioritize_tasks(tasks):
    prompt = f"Rank these tasks by urgency and impact:\n{tasks}"
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content
