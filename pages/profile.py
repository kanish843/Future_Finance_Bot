import streamlit as st
import json
from components.sidebar import render_sidebar

render_sidebar()

st.header('User Profile & Settings ??')
st.markdown('Manage your financial identity securely.')

if 'user_profile' not in st.session_state:
    st.session_state.user_profile = {'name': 'User', 'email': 'user@finbuddy.ai', 'monthly_income': 5000, 'savings_goal': 1000, 'expenses': []}

# Authentication (basic placeholder)
name = st.text_input('Full Name', value=st.session_state.user_profile['name'])
email = st.text_input('Email', value=st.session_state.user_profile['email'])
income = st.number_input('Monthly Income ($)', value=st.session_state.user_profile['monthly_income'])
savings_goal = st.number_input('Savings Goal ($)', value=st.session_state.user_profile['savings_goal'])

if st.button('Save Changes'):
    st.session_state.user_profile.update({'name': name, 'email': email, 'monthly_income': income, 'savings_goal': savings_goal})
    st.success('Profile saved!')

with st.expander('Expense Tracker'):
    expense_name = st.text_input('Expense Name')
    expense_amount = st.number_input('Amount ($)')
    if st.button('Add Expense'):
        st.session_state.user_profile['expenses'].append({'name': expense_name, 'amount': expense_amount})
        st.success('Expense added!')

st.json(st.session_state.user_profile)

# Export profile
if st.download_button('Export Profile', data=json.dumps(st.session_state.user_profile), file_name='profile.json', mime='application/json'):
    st.success('Profile exported!')
