import streamlit as st
import jieba
from collections import Counter

st.set_page_config(page_title="文本分析小工具", page_icon="📊")
st.title("中文文本分析小工具")

text = st.text_area(
    "粘贴一段中文文本",
    height=200,
    value="数据分析很有趣。学习Python让我很开心，Streamlit非常好用！",
)
words = [w for w in jieba.lcut(text) if len(w) > 1]
st.write(f"字符数：{len(text)} ｜ 词条数：{len(words)}")
st.bar_chart(dict(Counter(words).most_common(15)))
st.write("高频词：", Counter(words).most_common(15))
