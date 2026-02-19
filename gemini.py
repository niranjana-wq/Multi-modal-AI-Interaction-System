import streamlit as st

# 1. Setup Page
st.set_page_config(layout="centered")

# 2. Define Custom CSS
# This CSS handles:
# - Hiding the default label of the input
# - Rounding the corners (Pill shape)
# - Adding the Search and Send icons as background images inside the input
# - Styling the Microphone button
custom_css = """
<style>
    /* Style the Text Input to look like a pill */
    div[data-testid="stTextInput"] input {
        border-radius: 50px;
        border: 1px solid #ccc;
        padding-left: 45px; /* Space for search icon */
        padding-right: 45px; /* Space for send icon */
        
        /* Add Search Icon (Left) and Send Icon (Right) via background images */
        background-image: 
            url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='black' width='18px' height='18px'%3E%3Cpath d='M0 0h24v24H0z' fill='none'/%3E%3Cpath d='M15.5 14h-.79l-.28-.27C15.41 12.59 16 11.11 16 9.5 16 5.91 13.09 3 9.5 3S3 5.91 3 9.5 5.91 16 9.5 16c1.61 0 3.09-.59 4.23-1.57l.27.28v.79l5 4.99L20.49 19l-4.99-5zm-6 0C7.01 14 5 11.99 5 9.5S7.01 5 9.5 5 14 7.01 14 9.5 11.99 14 9.5 14z'/%3E%3C/svg%3E"),
            url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='black' width='18px' height='18px'%3E%3Cpath d='M0 0h24v24H0z' fill='none'/%3E%3Cpath d='M2.01 21L23 12 2.01 3 2 10l15 2-15 2z'/%3E%3C/svg%3E");
        
        background-position: 15px center, calc(100% - 15px) center;
        background-repeat: no-repeat;
        background-size: 20px, 20px;
    }

    /* Style the focused input to keep the border generic */
    div[data-testid="stTextInput"] input:focus {
        border-color: #333;
        box-shadow: none;
    }

    /* Style the Microphone Button */
    div[data-testid="column"] button {
        border: none;
        background: transparent;
        font-size: 24px;
        padding-top: 5px;
    }
    
    div[data-testid="column"] button:hover {
        color: #333;
        border: none;
        background: transparent;
    }
    
    /* Align the columns vertically */
    [data-testid="column"] {
        display: flex;
        align-items: center;
    }
</style>
"""

# 3. Inject CSS
st.markdown(custom_css, unsafe_allow_html=True)

# 4. Render Layout
# We use columns to place the Mic icon next to the Input field
col1, col2 = st.columns([1, 12])

with col1:
    # Microphone Icon (Simulated with a button)
    mic_clicked = st.button("🎙️")

with col2:
    # Text Input (Styled by CSS above)
    user_query = st.text_input("Search", label_visibility="collapsed", placeholder="Ask anything...")

# 5. Logic (Optional demonstration)
if user_query:
    st.write(f"You searched for: **{user_query}**")
if mic_clicked:
    st.write("*Microphone clicked*")