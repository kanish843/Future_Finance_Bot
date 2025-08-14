import streamlit as st
from utils.model_utils import generate_response
from utils.processing import format_response
from utils.visualization import create_budget_chart
from components.sidebar import render_sidebar

render_sidebar()

st.header('Intelligent Finance Chat with Local Granite 🤖')
st.markdown('Engage with FinBuddy for personalized advice (powered by local IBM Granite).')

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": "You are FinBuddy, an enterprise-grade financial AI powered by local Granite. Provide detailed, professional advice with data-driven insights and future projections."}]

tab1, tab2 = st.tabs(['Live Chat', 'Future Insights'])
with tab1:
    prompt = st.chat_input('Enter your financial query (e.g., "Optimize my $5000 budget")')
    if prompt:
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.spinner('Analyzing with Granite...'):
            response = generate_response(st.session_state.messages)
            response = format_response(response)
            extras = {}
            if any(kw in prompt.lower() for kw in ['budget', 'expense']):
                extras['chart'] = create_budget_chart(['Savings', 'Rent', 'Food'], [30, 40, 30])
            st.chat_message('assistant').markdown(response)
            if extras:
                st.image(extras['chart'], caption='Budget Analysis')
            st.session_state.messages.append({"role": "assistant", "content": response, "extras": extras})

    for msg in st.session_state.messages[1:]:
        st.chat_message(msg['role']).markdown(msg["content"])
        if 'chart' in msg.get('extras', {}):
            st.image(msg['extras']['chart'], caption='Visualization')

with tab2:
    with st.expander('Generate Future Projection'):
        if st.button('Project 5-Year Goals'):
            future_prompt = 'Provide a 5-year financial projection based on a $5000 income and $1000 savings goal.'
            st.session_state.messages.append({"role": "user", "content": future_prompt})
            response = generate_response(st.session_state.messages)
            response = format_response(response)
            st.markdown(f'**5-Year Outlook:** {response}')
            st.session_state.messages.append({"role": "assistant", "content": response})