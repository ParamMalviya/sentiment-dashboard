import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="Sentiment Dashboard")

if "history" not in st.session_state:
    st.session_state["history"] = []

st.title("Sentiment Dashboard")

text_input = st.text_area('Write text here')

if st.button("Enter"):
    if text_input.strip():
        response = requests.post("http://localhost:8000/analyze", json={"text": text_input})
        result = response.json()

        sentiment = result['label']
        compound_score = result['compound_score']
        
        st.session_state["history"].append({'text': text_input, 'label': sentiment, 'compound_score':compound_score})

        if sentiment == 'positive':
            st.success("Sentiment is positive")
        elif sentiment == 'negative':
            st.error("Sentiment is negative")
        else:
            st.warning("Sentiment is neutral")

        st.metric('Sentiment_score', compound_score)
        
    else:
        st.warning('Please write Text')
    
if st.button("Fetch Live News Sentiment"):
    response1 = requests.get("http://localhost:8000/news")
    result1 = response1.json()
    titles = [article['title'] for article in result1]
    response = requests.post("http://localhost:8000/analyze-batch", json={"batch_input": titles})
    results = response.json()

    for i, result in enumerate(results):
        title = titles[i]
        label = result['label']
        score = result['compound_score']

        st.write(f"**{title}**")
        if label == 'positive':
            st.success(f"Positive — {score}")
        elif label == 'negative':
            st.error(f"Negative — {score}")
        else:
            st.warning(f"Neutral — {score}")

        st.session_state["history"].append({
            'text': title,
            'label': label,
            'compound_score': score
        })

if st.session_state["history"]:
    st.dataframe(pd.DataFrame(st.session_state["history"]))