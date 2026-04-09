import streamlit as st

st.set_page_config(page_title="俺のチャット", layout="centered")
st.title("Python リアルタイムチャット")

# メッセージを保存するリストを初期化
if "messages" not in st.session_state:
    st.session_state.messages = []

# 画面に過去のメッセージを表示
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# チャット入力欄
if prompt := st.chat_input("なにか送って！"):
    # 自分の入力を画面に出す
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # 履歴に保存
    st.session_state.messages.append({"role": "user", "content": prompt})

    # (本来はここに相手への送信処理が入るけど、まずは動作確認用)
    reply = f"「{prompt}」って言ったね！"
    with st.chat_message("assistant"):
        st.markdown(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})