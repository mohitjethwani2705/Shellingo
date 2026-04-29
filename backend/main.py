from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from huggingface_hub import InferenceClient
from dotenv import dotenv_values
from pathlib import Path

env = dotenv_values(Path(__file__).parent / ".env")
HF_API_TOKEN = env.get("HF_API_TOKEN")

client = InferenceClient(
    model="zai-org/GLM-5.1",
    token=HF_API_TOKEN
)

app = FastAPI()

class PromptRequest(BaseModel):
    input: str

SYSTEM_PROMPT = """You are a command generation assistant.
Given a natural language description, return ONLY the raw command or SQL query with no explanation, no markdown, no code blocks.
If it's an OS task, return the shell command.
If it's a database task, return the SQL query.
Only output the command itself, nothing else."""

@app.post("/generate")
async def generate(request: PromptRequest):
    try:
        response = client.chat_completion(
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": request.input}
            ],
            max_tokens=256
        )
        command = response.choices[0].message.content.strip()
        return {"data": command}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
