import os
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

st.set_page_config(page_title="FAQチャットボット", page_icon="💬")

st.title("💬 社内FAQチャットボット")
st.write("社内ルールについて質問できます。")

faq_text = """
有給休暇は原則3営業日前までに申請してください。
残業する場合は、事前に上長へ申請してください。
交通費は月末までに経費精算システムへ登録してください。
在宅勤務は週2回まで可能です。
勤怠修正は当月内に申請してください。
"""

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_question = st.text_input("質問を入力してください")
submit = st.button("質問する")

if submit and user_question:
    st.session_state.messages.append({"role": "user", "content": user_question})

    with st.chat_message("user"):
        st.write(user_question)

    prompt = f"""
あなたは社内FAQチャットボットです。
以下のFAQ情報をもとに、ユーザーの質問に日本語で簡潔に答えてください。
FAQにない内容は「その情報はFAQにありません」と答えてください。

FAQ:
{faq_text}

質問:
{user_question}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    answer = response.choices[0].message.content

    st.session_state.messages.append({"role": "assistant", "content": answer})

    with st.chat_message("assistant"):
        st.write(answer)

st.divider()
st.subheader("登録されているFAQ")
st.write(faq_text)