import streamlit as st
import os
from datetime import datetime

# =========================
# カスタムCSS（UIを綺麗にする）
# =========================
st.markdown("""
<style>
.title {
    font-size: 28px;
    font-weight: bold;
    color: #2c3e50;
    text-align: center;
    margin-bottom: 20px;
}
.result-box {
    background: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #e0e0e0;
    box-shadow: 0px 2px 8px rgba(0,0,0,0.05);
    margin-top: 20px;
}
.stButton>button {
    background-color: #4a90e2;
    color: white;
    border-radius: 8px;
    padding: 10px 20px;
    border: none;
}
.stButton>button:hover {
    background-color: #357ABD;
}
</style>
""", unsafe_allow_html=True)

# =========================
# UI
# =========================

st.markdown('<div class="title">ファイル名変換（日付＋連番）</div>', unsafe_allow_html=True)

folder_path = st.text_input("フォルダのパスを入力してください")

today = datetime.now().strftime("%Y%m%d")
prefix = st.text_input("日付（変更したい場合は編集）", today)

start_num = st.number_input("連番の開始番号", min_value=1, value=1)

if st.button("リネームを実行する"):
    if not folder_path.strip():
        st.warning("フォルダパスを入力してください。")
    elif not os.path.exists(folder_path):
        st.error("指定されたフォルダが存在しません。")
    else:
        files = os.listdir(folder_path)
        count = 0

        for i, filename in enumerate(files, start=start_num):
            old_path = os.path.join(folder_path, filename)

            if os.path.isfile(old_path):
                name, ext = os.path.splitext(filename)
                new_filename = f"{prefix}_{i:03d}{ext}"
                new_path = os.path.join(folder_path, new_filename)
                os.rename(old_path, new_path)
                count += 1

        st.markdown('<div class="result-box">', unsafe_allow_html=True)
        st.subheader("完了")
        st.write(f"{count} 個のファイルをリネームしました。")
        st.markdown('</div>', unsafe_allow_html=True)
