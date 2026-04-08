import streamlit as st
import pandas as pd

datos= pd.read_csv('Desarrollos_de_software_20260407.csv')
def main(): 
    
    st.sidebar.header("configuration")
    persona= st.sidebar.text_input("escribe tu nombre", "persona")
    st.title(f"mi primer hola mundo 🗺️, bienvenido *{persona}*")
    st.header("mis datos")
    st.dataframe(datos)
    
if __name__ == '__main__':
        main()
    
    