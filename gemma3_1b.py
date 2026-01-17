
import streamlit as st

# inicializando o modelo Gemma3
from langchain_community.chat_models import ChatOllama
llm = ChatOllama(
    model="gemma3:1b",
    system_prompt="Você é um assistente útil que sempre responde em português."
)

# Configuração da página
st.set_page_config(
    page_title="Bora fazê?",  # Título da aba do navegador
    page_icon="icon.png",  # icon.png
    layout="wide",  # experimente trocar por "centered"
    initial_sidebar_state="auto",  # experimente trocar por "expanded" ou "collapsed"
    menu_items={
        'Get Help': 'https://www.example.com/help',  # link de ajuda
        'Report a bug': "https://www.example.com/bug",  # link de bug report
        # sobre a aplicação}
        'About': "# Esta é uma aplicação de exemplo construída com Streamlit!"
    }
)


# Título visível na página
st.title("Não sabe o que fazer no tempo livre?")
# descrição
st.markdown(
    "Você pode contar comigo para sugestões de atividades simples e criativas")


def clear_chat():    # Função para limpar o chat
    st.session_state.history = []


# Configurações da sidebar

st.sidebar.title("Personalize aqui")  # Título da sidebar
st.sidebar.markdown("Deixe o app do seu jeito")  # descrição
st.sidebar.divider()  # separador

# Elementos interativos na sidebar

st.sidebar.subheader("Tema")
tema = st.sidebar.radio(
    "Escolha o tema:", ["Claro", "Escuro"])  # Opção de tema
st.sidebar.write("Tema selecionado:", tema)  # mostra o tema escolhido
st.sidebar.divider()  # separador

st.sidebar.subheader("Histórico")
# botão para limpar histórico
# on_click chama "clear_chat"
st.sidebar.button("🧹 Limpar histórico", on_click=clear_chat)
st.sidebar.divider()  # separador

st.sidebar.subheader("Modo")
opcao = st.sidebar.selectbox("Você prefere meu modo:", [
                             "Econômico", "Moderado", "Gastador"])  # Dropdown
st.sidebar.divider()


# cria ambiente, precisa do with
# with st.sidebar.expander("⚙️ Configurações avançadas"):
# st.slider("Temperatura da IA", 0.0, 1.0, 0.7)
# st.number_input("Limite de tokens", 50, 1000, 200)
# st.checkbox("Modo detalhado", value=True)
# st.sidebar.divider()
st.sidebar.markdown("© 2024 Bora fazê? - Fernanda Araújo")  # rodapé

# Inicializa o histórico
if "history" not in st.session_state:
    st.session_state.history = []


# Função para adicionar mensagem


def add_message():
    user_msg = st.session_state.user_input
    if user_msg:
        st.session_state.history.append({"Você": user_msg, "Eu": ""})

        user_msg = f"Responda em português: {st.session_state.user_input}"

        # envia para o modelo
        response = llm.invoke(user_msg)

        # extrai só o conteúdo
        bot_msg = getattr(response, "content", str(response))

        # atualiza histórico
        st.session_state.history[-1]["Eu"] = bot_msg

        # limpa input
        st.session_state.user_input = ""

        # Exibe o histórico principal
for chat in st.session_state.history:
    st.markdown(f"**Você:** {chat['Você']}")
    st.markdown(f"**Bot:** {chat['Eu']}")


st.markdown("---")  # separador

# Área de input + botões
input_col, btn_col1, btn_col2 = st.columns([6, 0.5, 0.5], gap="small")

with input_col:
    st.text_input(
        "Digite sua mensagem:",
        key="user_input",
        placeholder="Escreva aqui...",
        on_change=add_message
    )

with btn_col1:
    arquivo = st.file_uploader(
        "Envie um arquivo:", type=["pdf"])  # Upload de arquivo
if arquivo:
    # Confirmação de upload
    st.success(f"Arquivo enviado: {arquivo.name}")

with btn_col2:

    st.button("Enviar", on_click=add_message, use_container_width=True)
