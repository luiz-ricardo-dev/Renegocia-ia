# Base de Conhecimento

## Dados Utilizados

Para este protótipo, utilizamos uma estrutura de dados mockada focada em **Recuperação de Crédito**.

| Arquivo | Formato | Utilização no Agente |
|---------|---------|---------------------|
| `dados_cliente.json` | JSON | Contém o perfil financeiro, detalhes da dívida, motivo do atraso (contexto) e regras de negociação aprovadas pelo banco. |

> [!TIP]
> **Por que JSON?** A estrutura hierárquica do JSON permite agrupar informações complexas (como listas de ofertas aprovadas) de forma que o LLM compreenda a relação entre os dados facilmente.

---

## Adaptações nos Dados

> Você modificou ou expandiu os dados mockados?

Sim. Em vez de utilizar apenas um histórico transacional bruto (que exigiria cálculos complexos por parte da IA), optamos por **dados pré-processados e enriquecidos com contexto**.

As principais adaptações foram:
1.  **Inclusão de Contexto Emocional:** Adicionamos o campo `motivo_provavel` (ex: "compra de notebook para trabalho") para permitir que o agente demonstre empatia e hiperpersonalização, atendendo ao requisito de "Antecipar Necessidades".
2.  **Regras de Negócio Embutidas:** O campo `oferta_aprovada` não é apenas um número, mas uma string descritiva que serve como *Guardrail* (barreira de segurança), impedindo que a IA invente taxas de juros irreais.
3.  **Variabilidade de Renda:** O campo `renda_media` inclui observações qualitativas (ex: "variável"), instruindo o agente a ser mais cauteloso na sugestão de parcelas fixas.

---

## Estratégia de Integração

### Como os dados são carregados?
O arquivo `dados_cliente.json` é lido pela biblioteca padrão `json` do Python no momento da inicialização da aplicação (`app.py`). O script verifica a integridade do arquivo antes de iniciar a interface do chat.

### Como os dados são usados no prompt?
Utilizamos a técnica de **Injeção de Contexto Estático (Prompt Injection)** via *f-strings* do Python.
Os dados não são consultados dinamicamente por ferramentas externas (RAG complexo) para este protótipo; eles são inseridos diretamente no **System Prompt** (Instrução do Sistema). Isso garante que o modelo "encarne" o consultor dedicado àquele cliente específico antes mesmo da primeira mensagem do usuário.

---

## Exemplo de Contexto Montado

Abaixo, um trecho de como os dados brutos do JSON são transformados em instruções de linguagem natural para o modelo Gemini:

```text
Você ESTÁ FALANDO COM: Carlos Silva.

SEUS DADOS DE CONTEXTO (USE ISSO PARA PERSONALIZAR):
- Profissão: Freelancer (Designer) (Leve em conta a estabilidade da renda).
- Dívida Atual: R$ 12.500,00.
- Detalhes: R$ 10.000 no Cartão de Crédito (Juros 14% a.m.) + R$ 2.500 no Cheque Especial.
- Contexto do Gasto: Gastos atípicos em eletrônicos detectados mês passado (compra de notebook).
- Oferta Pré-Aprovada pelo Banco: Parcelamento unificado em 24x de R$ 750,00 ou Quitação à vista por R$ 9.000.
- Score de Crédito: 450 (Baixo Risco de Inadimplência).
-