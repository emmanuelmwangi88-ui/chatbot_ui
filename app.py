"""
    - input message
    - send message to backend(FASTAPI)
    - receive response from backend(FASTAPI)
    - display response
    - display history
"""


#import libraries
import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8000/"
headers = {
    "accept": "application/json",
    "Content-Type": "application/json",
}

# title
st.title("Chat with Sora ai")

st.divider()
st.status("Ready to chat with Sora ai 🤖")



# input message
message = st.text_area("Hello, how are you? What would you like to ask?:")

# send message to backend(FASTAPI)

response=None

if st.button("Send message" ):
    url = BASE_URL + "chat?message"
    payload = {"message": message}
    print(payload)
    response = requests.post(url, json=payload)
    print("Status:", response.status_code)
    print("Raw body:", repr(response.text))  # see what actually came back
    data = response.json()


    st.markdown(f"**Response:** {response.json()['response'] if response.json()['response'] is not None else 'No response' }")
# button
st.spinner("loading...")
st.divider()

