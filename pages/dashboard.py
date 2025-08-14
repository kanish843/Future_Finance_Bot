import streamlit as st
import plotly.express as px
import pandas as pd
from utils.frontend_utils import load_sample_data
from components.sidebar import render_sidebar

render_sidebar()

st.header('Financial Analytics Dashboard ??')
st.markdown('Real-time insights powered by advanced visualizations.')

# Load sample data
data = load_sample_data()
df = pd.DataFrame(data['budget'])
trend = pd.DataFrame(data['trends'])

# Interactive pie chart
fig_pie = px.pie(df, values='Amount', names='Category', title='Budget Allocation',
                 color_discrete_sequence=px.colors.sequential.Blues_r)
fig_pie.update_traces(textinfo='percent+label', pull=[0.1 if i == 0 else 0 for i in range(len(df))])
st.plotly_chart(fig_pie, use_container_width=True)

# Line chart with annotations
fig_line = px.line(trend, x='Date', y='Value', title='Expense Trends Over Time',
                   markers=True, line_shape='spline')
fig_line.add_annotation(text='Peak Spending', x='2025-07', y=2500, showarrow=True)
st.plotly_chart(fig_line, use_container_width=True)

# AgGrid for data table
from st_aggrid import AgGrid, GridOptionsBuilder
gb = GridOptionsBuilder.from_dataframe(df)
gb.configure_pagination(paginationAutoPageSize=True)
grid_options = gb.build()
AgGrid(df, gridOptions=grid_options, height=200)
