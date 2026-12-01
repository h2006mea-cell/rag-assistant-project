import os
import requests
import streamlit as st

API_URL = os.getenv('API_URL', 'http://localhost:8000') + '/ask'

st.title('NLP Notes Assistant')
st.write('Ask a question about the NLP lecture notes.')

question = st.text_input('Your question')

if st.button('Ask') and question.strip():
    with st.spinner('Thinking...'):
        r = requests.post(API_URL, json={'question': question})
    data = r.json()
    st.subheader('Answer')
    st.write(data['answer'])
    st.subheader('Sources')
    for s in data['sources']:
        with st.expander('[' + str(s['id']) + '] ' + s['source']):
            st.write(s['text'])
