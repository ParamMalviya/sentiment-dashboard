from fastapi import APIRouter
from models import TextInput, SentimentResponse
from crud import middle_man

router = APIRouter()

@router.get("/history")
def history():
    return {"message":"history will appear here"}

@router.post("/analyze", response_model=SentimentResponse)
def analyze(text:TextInput):
    result = middle_man(text.text)
    return result