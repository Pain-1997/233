import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Python 数据分析小应用", layout="wide")

st.title("Python 数据分析小应用")
st.write("使用 Streamlit 构建的简单数据分析网页")

st.sidebar.header("参数设置")
num = st.sidebar.slider("选择数据数量", 5, 50, 20)

np.random.seed(42)
x = np.arange(1, num + 1)
y = np.random.randint(1, 100, size=num)

df = pd.DataFrame({
    "序号": x,
    "数值": y
})

st.subheader("数据表格")
st.dataframe(df, use_container_width=True)

st.subheader("折线图")
st.line_chart(df.set_index("序号"))

st.subheader("柱状图")
st.bar_chart(df.set_index("序号"))

st.subheader("统计结果")
st.write("平均值：", round(df["数值"].mean(), 2))
st.write("最大值：", df["数值"].max())
st.write("最小值：", df["数值"].min())

name = st.text_input("请输入你的名字")
if name:
    st.success(f"你好，{name}！欢迎使用数据分析小应用。")
