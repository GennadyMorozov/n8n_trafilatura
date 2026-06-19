from fastapi import FastAPI
from pydantic import BaseModel
import requests
import trafilatura

app = FastAPI()

class RequestData(BaseModel):
    url: str

@app.post("/parse")
def parse(data: RequestData):
    try:
        response = requests.get(
            data.url,
            timeout=20,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        downloaded = response.text

        text = trafilatura.extract(downloaded)

        return {
            "success": True,
            "text": text
        }

    except requests.exceptions.Timeout:
        return {
            "success": False,
            "error": "timeout"
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }