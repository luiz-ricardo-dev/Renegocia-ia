# 💰 Renegocia.AI - O Arquiteto da Saúde Financeira

> **Desafio:** Transformar a cobrança bancária em uma consultoria empática e eficiente usando IA Generativa.

![Status](https://img.shields.io/badge/Status-MVP%20Concluído-success)
![Python](https://img.shields.io/badge/Python-3.10+-blue)
![AI](https://img.shields.io/badge/Model-Gemini%201.5%20Flash-orange)

## 📋 Visão Geral
O **Renegocia.AI** é um agente inteligente que atua como um "Personal Trainer de Dívidas". Diferente de chatbots tradicionais, ele utiliza o contexto de vida do cliente (ex: compras recentes, profissão) para cocriar um plano de pagamento realista, aumentando a recuperação de crédito e mantendo a fidelidade do cliente.

## 🚀 Diferenciais
1.  **Antecipação:** Sabe o motivo do atraso antes do cliente falar (ex: compra de equipamentos de trabalho).
2.  **Hiperpersonalização:** Adapta a negociação ao fluxo de caixa (ex: Freelancer vs CLT).
3.  **Segurança (Guardrails):** Segue estritamente as políticas de crédito do banco (JSON), eliminando alucinações de taxas.

## 🛠️ Instalação e Uso

1.  Clone o repositório.
2.  Instale as dependências: `pip install google-generativeai streamlit`
3.  Adicione sua API Key no arquivo `app.py`.
4.  Execute: `streamlit run app.py`

## 🧠 Arquitetura
* **Frontend:** Streamlit
* **LLM:** Google Gemini 1.5 Flash
* **Dados:** JSON Estruturado (Simulação de Core Bancário)

---
*Desenvolvido para o Desafio de IA Financeira.*