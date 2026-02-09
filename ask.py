from fastapi import FastAPI, Query, HTTPException
import requests

app = FastAPI()

PUBLIC_KEY = "hasib"

@app.get("/ask")
def ask_api(
    key: str = Query(...),
    ask: str | None = Query(None),
    question: str | None = Query(None)
):
    # 🔐 key check
    if key != PUBLIC_KEY:
        raise HTTPException(status_code=401, detail="invalid key")

    # ✅ accept ask OR question
    text_input = ask or question
    if not text_input:
        raise HTTPException(
            status_code=400,
            detail="ask or question parameter required"
        )

    prompt = f"{text_input}. Answer briefly in one short sentence."

    r = requests.get(
        f"https://text.pollinations.ai/{prompt}",
        headers={"x-public-key": PUBLIC_KEY},
        timeout=20
    )

    text = r.text.strip()

    return {
        "answer": text.split("\n")[0][:180]
    }
