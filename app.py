import streamlit as st
import pandas as pd
import random


@st.cache_data
def load_vocab():
    try:
        df = pd.read_csv("vocab.csv")
        return df.to_dict('records')
    except FileNotFoundError:
        return [{"en": "Error", "zh": "找不到檔案", "example": "請確認 vocab.csv 存在"}]

vocab_list = load_vocab()

if 'current_word' not in st.session_state:
    st.session_state.current_word = random.choice(vocab_list)
if 'flipped' not in st.session_state:
    st.session_state.flipped = False 
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'total_tested' not in st.session_state:
    st.session_state.total_tested = 0

st.title("🎓 專屬單字卡測驗系統")

st.metric(label="✅ 目前答對題數", value=st.session_state.score)
st.divider()

st.header(f"🔤 {st.session_state.current_word['en']}")

if not st.session_state.flipped:
    if st.button("👀 點我看解答"):
        st.session_state.flipped = True
        st.rerun() 

else:
    st.success(f"💡 中文：{st.session_state.current_word['zh']}")
    st.info(f"📖 例句：{st.session_state.current_word['example']}")
    
    st.write("這題你會嗎？")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("⭕ 我會！", use_container_width=True):
            st.session_state.score += 1
            st.session_state.total_tested += 1
            st.session_state.current_word = random.choice(vocab_list)
            st.session_state.flipped = False
            st.rerun()
            
    with col2:
        if st.button("❌ 忘記了...", use_container_width=True):
            st.session_state.total_tested += 1
            st.session_state.current_word = random.choice(vocab_list)
            st.session_state.flipped = False
            st.rerun()