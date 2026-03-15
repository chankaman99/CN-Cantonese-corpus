import streamlit as st
import sqlite3
import pandas as pd

st.set_page_config(page_title="粤语语料库", layout="wide")
st.title("粤语-普通话平行语料库检索")

# 连接数据库
conn = sqlite3.connect('corpus.db')
query_text = st.text_input("请输入查询关键词 (如：食饭):")

if query_text:
    # 模糊查询
    df = pd.read_sql(
        f"SELECT * FROM cantonese_data WHERE 粤语语料 LIKE '%{query_text}%' OR 普通话翻译 LIKE '%{query_text}%'", conn)

    if not df.empty:
        st.write(f"为您找到 {len(df)} 条结果：")
        st.dataframe(df, use_container_width=True)  # 这里会自动生成一个可排序、可过滤的表格
    else:
        st.write("没有找到相关语料。")