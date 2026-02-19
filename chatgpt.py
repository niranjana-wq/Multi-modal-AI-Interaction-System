import streamlit as st

st.set_page_config(page_title="Search UI", layout="centered")

st.markdown(
    """
    <style>
    .search-container {
        display: flex;
        align-items: center;
        border: 1.5px solid #cfcfcf;
        border-radius: 30px;
        padding: 8px 12px;
        width: 100%;
        max-width: 600px;
        margin: auto;
        background-color: white;
    }

    .search-container input {
        border: none;
        outline: none;
        flex: 1;
        font-size: 16px;
        padding: 6px 10px;
    }

    .icon {
        font-size: 18px;
        color: #555;
        cursor: pointer;
        padding: 0 8px;
    }

    .icon:hover {
        color: black;
    }
    </style>

    <div class="search-container">
        <span class="icon">🎤</span>
        <input type="text" placeholder="Search..." />
        <span class="icon">➤</span>
    </div>
    """,
    unsafe_allow_html=True
)
