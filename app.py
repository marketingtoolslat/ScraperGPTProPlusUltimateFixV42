from fastapi import FastAPI
from pydantic import BaseModel
import requests
from bs4 import BeautifulSoup

app = FastAPI()

@app.get("/")
def home():
    return {"message": "✅ ScraperGPT está activo y funcionando"}

class ScrapeRequest(BaseModel):
    url: str

@app.post("/scrape")
def scrape(data: ScrapeRequest):
    try:
        response = requests.get(data.url, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")
        title = soup.title.string if soup.title else "No se encontró título"
        return {
            "status": "success",
            "url": data.url,
            "title": title
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}
