from fastapi import FastAPI
from pydantic import BaseModel
import openai
import math

app = FastAPI()
history = []

openai.api_key = "your-openai-api-key"

class Query(BaseModel):
    input: str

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
