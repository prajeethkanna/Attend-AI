import streamlit as st 
 
def header_home():
    st.markdown("""
        <div style = "display:flex; flex-direction: column; align-items: center; justify-content: center; margin-bottom: 30px">
            <h1 styel ='text-align: center; color: #E0E3FF'>SNAP<br/>CLASS</h1>
        </div>   
    """,           
    unsafe_allow_html=True)
    
def header_dashboard():
    st.markdown("""
        <div style = "display:flex;  align-items: center; justify-content: center; gap: 10px; ">
            <h2 styel ='text-align:left; color: #5865F2'>SNAP<br/>CLASS</h1>
        </div>   
    """,           
    unsafe_allow_html=True)