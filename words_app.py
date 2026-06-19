import streamlit as st
import re
from collections import Counter

# --- 機能1：箇条書き ---
def to_bullet_points(text):
    sentences = text.split("。")
    bullets = [f"・{s}。" for s in sentences if s.strip()]
    return "\n".join(bullets)

# --- 機能2：丁寧語変換（文末限定） ---
def to_polite(text):
    rules = {
"だ。": "です。",
"された。": "されました。",
"れた。": "れました。",
"と思う": "と思います",
"する。": "します。",
"できる": "できます",
"ない。": "ありません。",
"だろう。": "でしょう。",
"だよ。": "ですよ。",
"だね。": "ですね。",
"だな": "ですね",
"している": "しています",
"していない": "していません",
"しない": "しません",
"思った": "思いました",
"分かる": "分かります",
"分かった": "分かりました",
"だった": "でした",
"ではない": "ではありません",
"してほしい": "していただきたいです",
"してくれ": "してください",
"しよう": "しましょう",
"かな": "かもしれません",
"でも": "しかし",
"だから": "そのため",
"けど": "ですが",
"か？": "でしょうか？",
"と思っている": "と思っております",
"しよう": "しましょう",
    }
    for k, v in rules.items():
        text = text.replace(k, v)
    return text

# --- 機能4：キーワード抽出型要約 ---
def keyword_summary(text, top_n=2):
    sentences = [s.strip() for s in re.split(r"[。！？]", text) if s.strip()]
    words = re.findall(r"[一-龥ぁ-んァ-ンA-Za-z0-9]+", text)
    freq = Counter(words)

    scored = []
    for s in sentences:
        score = sum(freq[w] for w in freq if w in s)
        scored.append((score, s))

    top_sentences = [s for _, s in sorted(scored, reverse=True)[:top_n]]
    return "。".join(top_sentences) + "。"

# --- UI ---
st.title("文章変換")

option = st.selectbox(
    "実行したい処理を選んでください",
    ["要約", "箇条書き", "丁寧語に変換"]
)

text = st.text_area("文章を入力してください")

if st.button("実行する"):
    if not text.strip():
        st.warning("文章を入力してください。")
    else:
        if option == "要約":
            result = keyword_summary(text)
        elif option == "箇条書き":
            result = to_bullet_points(text)
        elif option == "丁寧語に変換":
            result = to_polite(text)
        else:
            result = translate_simple(text, option)

        st.subheader("結果")
        st.write(result)
