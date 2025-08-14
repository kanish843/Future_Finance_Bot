import streamlit as st
import pandas as pd
from utils.frontend_utils import load_sample_data
from components.sidebar import render_sidebar

render_sidebar()

st.header('Financial Reports ??')
st.markdown('Generate and download detailed financial summaries.')

data = load_sample_data()
df = pd.DataFrame(data['budget'])

# Custom report
st.subheader('Budget Summary')
st.dataframe(df)

# Downloadable report
csv = df.to_csv(index=False)
st.download_button('Download CSV', data=csv, file_name='budget_report.csv', mime='text/csv')
