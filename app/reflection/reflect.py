import cohere
import os
import json
from dotenv import load_dotenv

load_dotenv()

co = cohere.ClientV2(os.getenv("COHERE_API_KEY"))

def reflect_on_output(task_type: str, input_text: str, output_text: str) -> dict:
    prompt = "You are an AI reflection engine. Analyze this AI task and its output.\n\n"
    prompt += f"Task type: {task_type}\n"
    prompt += f"Input: {input_text}\n"
    prompt += f"Output: {output_text}\n\n"
    prompt += "Respond with a JSON object containing exactly these fields:\n"
    prompt += "- importance_score: a number from 1 to 10\n"
    prompt += "- is_worth_remembering: true or false\n"
    prompt += "- category: one word like science, business, creative, technical, general\n"
    prompt += "- reason: one sentence explaining your rating\n\n"
    prompt += "Respond with only the JSON object. No other text."

    response = co.chat(
        model="command-r7b-12-2024",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    raw = response.message.content[0].text.strip()

    try:
        raw = raw.replace("```json", "").replace("```", "").strip()
        result = json.loads(raw)
    except:
        result = {
            "importance_score": 5,
            "is_worth_remembering": False,
            "category": "general",
            "reason": "Could not parse reflection response."
        }

    return result