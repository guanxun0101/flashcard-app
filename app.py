import streamlit as st
import pandas as pd
import random

# --- 1. 讀取題庫 ---
# 使用 @st.cache_data 讓程式不用每次點擊都重新讀取檔案，加快速度
#@st.cache_data
def load_vocab():
    try:
        # 讀取剛剛建立的 csv 檔案
        df = pd.read_csv("vocab.csv")
        return df.to_dict('records')
    except FileNotFoundError:
        # 如果找不到檔案，先給一組預設單字避免程式崩潰
        return [{"en": "Error", "zh": "找不到檔案", "example": "請確認 vocab.csv 存在"}]

vocab_list = load_vocab()

# --- 2. 初始化 Session State (記分板與狀態) ---
# 這些變數會幫助網頁記住使用者的測驗進度
if 'current_word' not in st.session_state:
    st.session_state.current_word = random.choice(vocab_list)
if 'flipped' not in st.session_state:
    st.session_state.flipped = False  # 記錄卡片是否翻開
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'total_tested' not in st.session_state:
    st.session_state.total_tested = 0

# --- 3. 網頁介面設計 ---
st.title("🎓 專屬單字卡測驗系統")

# 顯示目前分數
st.metric(label="✅ 目前答對題數", value=st.session_state.score)
st.divider()

# 顯示英文單字
st.header(f"🔤 {st.session_state.current_word['en']}")

# --- 4. 翻轉與測驗邏輯 ---
# 如果卡片還沒翻開，顯示「看答案」按鈕
if not st.session_state.flipped:
    if st.button("👀 點我看解答"):
        st.session_state.flipped = True
        st.rerun() # 重新整理網頁來顯示答案

# 如果卡片已經翻開，顯示中文解答與計分按鈕
else:
    st.success(f"💡 中文：{st.session_state.current_word['zh']}")
    st.info(f"📖 例句：{st.session_state.current_word['example']}")
    
    st.write("這題你會嗎？")
    
    # 排版：把兩個按鈕並排
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("⭕ 我會！", use_container_width=True):
            st.session_state.score += 1
            st.session_state.total_tested += 1
            # 換下一題並把卡片蓋回去
            st.session_state.current_word = random.choice(vocab_list)
            st.session_state.flipped = False
            st.rerun()
            
    with col2:
        if st.button("❌ 忘記了...", use_container_width=True):
            st.session_state.total_tested += 1
            # 換下一題並把卡片蓋回去
            st.session_state.current_word = random.choice(vocab_list)
            st.session_state.flipped = False
            st.rerun()