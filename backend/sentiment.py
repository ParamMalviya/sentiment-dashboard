from nltk.sentiment.vader import SentimentIntensityAnalyzer

sia = SentimentIntensityAnalyzer()

def sentiment_score(text):
    score = sia.polarity_scores(text)
    if score['compound'] > 0.05:
        return score['compound'], 'positive'
    elif score['compound'] < -0.05:
        return score['compound'], 'negative'
    else:
        return score['compound'], 'neutral'
    