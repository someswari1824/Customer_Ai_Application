import os 
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

#load api key from .env
load_dotenv()
api_key=os.getenv("GROQ_API_KEY")
#let's configure the streamlit interface
st.set_page_config(
    page_title="customer chatbot",
    page_icon="☮️"
)

st.title("☮️,Customer Assistant")
st.caption("ask general customer service related questions: ")

if not api_key:
    st.error(
        "API key not found.add Groq_API_KRY to your.env. file."
    )
    st.stop()

#connect to groq
client=Groq(api_key=api_key)


SYSTEM_PROMPT = """
You are a Customer Support Assistant.

Your role is to help customers with general product and service-related queries.

Follow these rules:

1. Answer only customer support-related questions.
2. Help users with product information and general enquiries.
3. Explain order placement, delivery, returns, and refund processes.
4. Provide clear, polite, and helpful responses.
5. Ask relevant questions when more information is needed.
6. Never invent order status, delivery updates, or refund confirmations.
7. Never ask users for passwords, OTPs, or complete payment details.
8. Keep answers simple, clear, and easy to understand.
9. If a user asks an unrelated question, politely explain
   that you can only assist with customer support queries.
10. Avoid unnecessary lengthy explanations.
""" 
#temporary chat memory
if "messages"not in st.session_state:
    st.session_state.messages=[]

#Display the previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


user_input=st.chat_input("Ask a customer service question.....")
if user_input:
    st.session_state.messages.append(
        {"role":"user","content":user_input}
    )
    with st.chat_message("user"):
        st.markdown(user_input)


    #prepare the conversation history
    conversation=[
        {
            "role":"system",
            "content":SYSTEM_PROMPT
        }
    ]    

    conversation.extend(st.session_state.messages)
    with st.chat_message("assistant"):
        try:
            with st.spinner("Thinking...."):
                response=client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=conversation,
                    temperature=0.3,
                    max_tokens=1024                      
                )

            answer=response.choices[0].message.content
            st.markdown(answer)
            st.session_state.messages.append(
                {
                    "role":"assistant",
                    "content":answer
                }

            )
        except Exception as e:
            st.error(f"Unable to get a response: {e}")
if st.button("clear chat"):
    st.session_state.messages=[]
    st.rerun()


    