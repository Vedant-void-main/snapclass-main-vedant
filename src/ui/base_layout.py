import streamlit as st
def style_base_layout():
    st.markdown("""
    <style>

    @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');

    #MainMenu,
    footer,
    header{
        visibility:hidden;
    }

    .block-container{
        padding-top:1.5rem !important;
    }

    h1{
        font-family:'Climate Crisis',sans-serif !important;
        font-size:3.5rem !important;
        line-height:1.1 !important;
        margin-bottom:0rem !important;
        color:white !important;
    }

    div[data-testid="stMarkdownContainer"] h2{
        font-family:'Climate Crisis',sans-serif !important;
        font-size:2rem !important;
        line-height:0.9 !important;
        margin-bottom:0rem !important;
        color:black !important;
    }

    h3,h4,p{
        font-family:'Outfit',sans-serif;
    }

    button{
        border-radius:1.5rem !important;
        background:#5865F2 !important;
        color:white !important;
        border:none !important;
        transition:transform .25s ease-in-out !important;
    }

    button[kind="secondary"]{
        background:#EB459E !important;
    }

    button[kind="tertiary"]{
        background:black !important;
    }

    button:hover{
        transform:scale(1.05);
    }

    /* -------- INPUTS -------- */

    div[data-baseweb="input"]{
        background:white !important;
        border-radius:12px !important;
    }

    div[data-baseweb="input"] input{
        background:white !important;
        color:black !important;
    }

    div[data-baseweb="input"] input::placeholder{
        color:gray !important;
    }

    div[data-baseweb="base-input"]{
        background:white !important;
    }

    div[data-baseweb="base-input"] input{
        background:white !important;
        color:black !important;
    }

    div[data-baseweb="input"]>div{
        background:white !important;
    }

    </style>
    """, unsafe_allow_html=True)