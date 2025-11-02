import json
from tqdm import tqdm
from google import genai
from dotenv import load_dotenv
import os

load_dotenv(".env")
API_KEY = os.environ.get("API_KEY")
client = genai.Client(api_key=API_KEY)

limit = 2
with open("decomps.json", "r") as f:
    prompts = json.load(f)
    prompts = prompts[:limit]

outputs = []
for entry in tqdm(prompts, desc="Generating responses"):
    full_question = entry["question"]
    subquestions = entry.get("subtasks", [])

    full_answer = client.models.generate_content(
        model="gemini-2.0-flash", contents=full_question
    ).text

    sub_answers = []
    for subq in subquestions:
        sub_response = client.models.generate_content(
            model="gemini-2.0-flash", contents=subq
        ).text
        sub_answers.append(sub_response)

    outputs.append({
        "question": full_question,
        "full_answer": full_answer,
        "sub_answers": sub_answers
    })

with open("answers.json", "w") as f:
    json.dump(outputs, f)
    print("Finished answering!")
