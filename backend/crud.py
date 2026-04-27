from models import SentimentResponse
from sentiment import sentiment_score

def middle_man(text):
    compound, label = sentiment_score(text)
    return SentimentResponse(compound_score=compound, label=label)