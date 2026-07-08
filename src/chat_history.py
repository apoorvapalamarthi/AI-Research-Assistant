"""
Chat History
"""

import streamlit as st


def initialize_chat():

    if "messages" not in st.session_state:
        st.session_state.messages = []


def add_message(role, message):

    st.session_state.messages.append(
        {
            "role": role,
            "message": message,
        }
    )


def get_chat():

    return st.session_state.messages


def clear_chat():

    st.session_state.messages = []