from fastapi import APIRouter
from models import TextInput, SentimentResponse, BatchInput
from crud import middle_man
from newsapi import NewsApiClient
from config import news_api_key

router = APIRouter()

@router.get("/history")
def history():
    return {"message":"history will appear here"}

@router.post("/analyze", response_model=SentimentResponse)
def analyze(text:TextInput):
    result = middle_man(text.text)
    return result

@router.get('/news')
def get_news():
    api = NewsApiClient(api_key=news_api_key)
    results = api.get_top_headlines(language='en')
    return results['articles']

@router.post('/analyze-batch', response_model = list[SentimentResponse])
def analyze_batch(text:BatchInput):
    analyze_result = []
    for item in text.batch_input:
        result = middle_man(item)
        analyze_result .append(result)
    return analyze_result 