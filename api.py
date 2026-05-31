from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from groq import Groq
import os

app = FastAPI()

# Grab your Groq key from the hosting environment settings
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
client = Groq(api_key=GROQ_API_KEY)

MODEL = "meta-llama/llama-4-scout-17b-16e-instruct"

class WatchPayload(BaseModel):
    prompt: str

@app.post("/watch_chat")
async def watch_chat(payload: WatchPayload):
    try:
        sys_msg = "YOU ARE DAVE AI. CREATED BY CHARLIE EDWARD. NO FINANCE. NO RAMSEY. NO EMOJIS."
        
        # Call Groq directly
        completion = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": sys_msg},
                {"role": "user", "content": payload.prompt}
            ]
        )
        ai_response = completion.choices[0].message.content
        return {"response": ai_response}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
