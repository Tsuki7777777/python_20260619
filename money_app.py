import streamlit as st
from datetime import date

# タイトル
st.title("お小遣い計算")

# セッションにリストがなければ作る
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# お手伝いの種類と金額
TASK_PRICE = {
    "ポンタの散歩": 300,
    "食器洗い": 300,
    "洗濯（洗って干す）": 300,
    "掃除機がけ": 300,
    "ゴミ捨て": 200,
    "料理": 1000,
    "トイレ掃除": 500,
    "お風呂掃除": 300
}

# UI
task = st.selectbox("お手伝いの種類を選んでください", list(TASK_PRICE.keys()))
price = TASK_PRICE[task]

selected_date = st.date_input("日付を選んでください", value=date.today())

st.write("このお手伝いの金額：", price, "円")

# 追加ボタン
if st.button("追加する"):
    st.session_state.tasks.append({
        "task": task,
        "price": price,
        "date": selected_date
    })
    st.success("追加しました")

# 履歴
st.subheader("お手伝い履歴")

if len(st.session_state.tasks) == 0:
    st.info("まだお手伝いが登録されていません")
else:
    total = 0
    for i, item in enumerate(st.session_state.tasks, start=1):
        st.write(str(i) + ". " + str(item["date"]) + "｜" + item["task"] + " - " + str(item["price"]) + "円")
        total += item["price"]

    st.subheader("合計お小遣い：" + str(total) + " 円")
