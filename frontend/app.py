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
if st.session_state["history"]:
    st.dataframe(pd.DataFrame(st.session_state["history"]))