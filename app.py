import streamlit as st
import pandas as pd
import numpy as np

st.title("Double Chart Dashboard")


data1 = pd.DataFrame({'Sales': [100, 200, 150, 300]}, index=['Jan', 'Feb', 'Mar', 'Apr'])
st.subheader("Monthly Sales (Bar Chart)")
st.bar_chart(data1)

data2 = pd.DataFrame({'Users': [50, 80, 45, 90]}, index=['Jan', 'Feb', 'Mar', 'Apr'])
st.subheader("User Growth (Line Chart)")
st.line_chart(data2)

st.write("---") 
st.subheader("Comparison View (Columns)")


