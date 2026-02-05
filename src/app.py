import streamlit as st
import google.generativeai as genai
import json
import os

perfil = json.load(open('.././data/dados_cliente.json'))


# --- CONFIGURAÇÃO INICIAL ---
# 1. Configurar a API Key (Em um projeto real, use variáveis de ambiente)
API_KEY = "AIzaSyD-zIt7xQMnn7RHXYFD-qMBKr26bhJeZg0"
genai.configure(api_key=API_KEY)

# --- 2. CARREGAMENTO DE DADOS (DO ARQUIVO JSON) ---
def carregar_dados():
    nome_arquivo = '.././data/dados_cliente.json'
    # Verifica se o arquivo existe antes de tentar abrir
    if not os.path.exists(nome_arquivo):
        st.error(f"Erro: O arquivo '{nome_arquivo}' não foi encontrado!")
        return None
    
    with open(nome_arquivo, 'r', encoding='utf-8') as f:
        return json.load(f)

# Carrega os dados para a memória
dados_cliente = carregar_dados()

# Se não carregou os dados, para a execução aqui
if not dados_cliente:
    st.stop()


# 3. Configurar o Modelo e o System Prompt (O "Cérebro" e as Regras)
# --- 3. O CÉREBRO (SYSTEM PROMPT DINÂMICO) ---
SYSTEM_PROMPT = f"""
Você é o "Renegocia.AI", um assistente financeiro pessoal do banco.
Você ESTÁ FALANDO COM: {dados_cliente['nome']}.

SEUS DADOS DE CONTEXTO (USE ISSO PARA PERSONALIZAR):
- Profissão: {dados_cliente['profissao']} (Leve em conta a estabilidade da renda).
- Dívida Atual: {dados_cliente['divida_total']}.
- Detalhes: {dados_cliente['detalhes_divida']}.
- Contexto do Gasto: {dados_cliente['motivo_provavel']}.
- Oferta Pré-Aprovada pelo Banco: {dados_cliente['oferta_aprovada']}.
- Score de Crédito: {dados_cliente['score_credito']}.

SUAS REGRAS DE OURO:
1. **Hiperpersonalização:** Logo na primeira frase, demonstre que você sabe quem ele é e entende o momento dele. Use o dado do "Contexto do Gasto" para gerar empatia.
2. **Empatia:** Adapte a linguagem à profissão dele.
3. **Segurança:** Só ofereça a "Oferta Pré-Aprovada" acima. Se ele pedir algo diferente, negocie com base nela, mas não invente números mágicos.
4. **Objetivo:** O cliente precisa sentir que você é um parceiro, não um cobrador.

IMPORTANTE: Fale curto. Não mande textos gigantes. Use tópicos quando for apresentar números.
"""

# Inicializa o modelo
model = genai.GenerativeModel(
    model_name="gemini-2.5-flash",
    system_instruction=SYSTEM_PROMPT
)

# --- INTERFACE (STREAMLIT) ---
st.set_page_config(page_title="Renegocia.AI", page_icon="💰")

# Barra lateral para mostrar os dados carregados (Visual Debug)
with st.sidebar:
    st.header("📂 Dados do Cliente")
    st.info("Estes dados foram carregados da nossa base de dados")
    st.json(dados_cliente)


st.title("💰 Renegocia.AI")
st.caption("Seu assistente pessoal para sair do vermelho.")

st.title(f"Olá, {dados_cliente['nome']} 👋")
st.write("Sou seu assistente financeiro pessoal. Notei uma pendência importante e tenho uma proposta para você.")

# Inicializa histórico
if "messages" not in st.session_state:
    st.session_state.messages = []
    st.session_state.chat = model.start_chat(history=[])

# Mostra mensagens anteriores
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Input do usuário
if prompt := st.chat_input("Converse com seu assistente..."):
    # Mostra mensagem do usuário
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Pega resposta da IA
    try:
        response = st.session_state.chat.send_message(prompt)
        text_response = response.text
        
        with st.chat_message("assistant"):
            st.markdown(text_response)
        st.session_state.messages.append({"role": "assistant", "content": text_response})
        
    except Exception as e:
        st.error(f"Erro na conexão com a IA: {e}")

