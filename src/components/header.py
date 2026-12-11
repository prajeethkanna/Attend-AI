import streamlit as st 
 
def header_home():
    st.markdown("""
        <div style = "display:flex; flex-direction: column; align-items: center; justify-content: center; margin-bottom: 30px">
            <h1 styel ='text-align: center; color: #E0E3FF'>SNAP<br/>CLASS</h1>
        </div>   
    """,           
    unsafe_allow_html=True)