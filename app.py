import streamlit as st



def store_file(uploaded_file):
    st.write("Arquivo carregado com sucesso!")
    filename = uploaded_file.name
    # Aqui você pode adicionar a lógica para processar o arquivo, como salvar em um banco de dados ou enviar para um serviço de armazenamento
   
    
def configure_page():
    st.set_page_config(
        page_title="Bootcamp DIO - AI Documents - Upload de arquivos",
        page_icon=":books:",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    uploaded_file = st.file_uploader("Escolha um arquivo para upload", type=["png", "jpeg", "jpg", "pdf"])
    if uploaded_file is not None:
        st.write("Arquivo carregado com sucesso!")
        filename = uploaded_file.name
        store_file(uploaded_file)
        

if __name__ == "__main__":
    configure_page()