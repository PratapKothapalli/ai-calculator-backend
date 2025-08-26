from fastapi import FastAPI
from pydantic import BaseModel
import openai
import math

app = FastAPI()
history = []

openai.api_key = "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"

class Query(BaseModel):
    input: str

# ✅ Welcome route
@app.get("/")
def read_root():
    return {"message": "Welcome to the AI Calculator API"}

@app.post("/calculate")
async def calculate(query: Query):
    user_input = query.input
    try:
        result = eval(user_input, {"__builtins__": None}, math.__dict__)
    except:
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role": "user", "content": f"Calculate: {user_input}"}]
        )
        result = response.choices[0].message.content.strip()
    
    history.append({"input": user_input, "result": result})
    return {"input": user_input, "result": result}

@app.get("/history")
def get_history():
    return history
