import streamlit as st

def app():
    st.set_page_config(page_title="Welcome", layout="centered")

    # Inject CSS
    st.markdown("""
        <style>
            .main {
                background-color: skyblue !important;
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                flex-direction: column;
                padding-top: 2rem;
                transition: background-color 0.5s ease;
            }
            h1 {
                text-align: center;
                color: white;
                font-family: 'Arial', sans-serif;
                text-shadow: 1px 1px 3px rgba(0,0,0,0.5);
            }
            small {
                display: block;
                font-size: 0.6em;
                color: #f0f0f0;
                margin-top: -10px;
            }
        </style>
    """, unsafe_allow_html=True)

    # Display heading
    st.markdown("<h1>Welcome to Streamlit<br><small>(Brief introduction with Jessica)</small></h1>", unsafe_allow_html=True)

