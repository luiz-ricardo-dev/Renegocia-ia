# Documentação do Agente: Renegocia.AI

## Caso de Uso

### Problema
> Qual problema financeiro seu agente resolve?

A inadimplência gera vergonha, ansiedade e evasão por parte do cliente. Os canais digitais tradicionais oferecem opções de parcelamento rígidas e frias, desconectadas da realidade orçamentária do usuário, enquanto o atendimento humano muitas vezes é constrangedor. Isso leva o cliente a ignorar as cobranças e aumentar sua dívida ("efeito bola de neve").

### Solução
> Como o agente resolve esse problema de forma proativa?

O **Renegocia.AI** atua como um "Personal Trainer de Dívidas". Ele utiliza os dados do cliente para antecipar o contexto do atraso (ex: gastos médicos, desemprego), inicia a conversa com empatia validando o sentimento do usuário e cocria um plano de pagamento que cabe no fluxo de caixa real, utilizando negociação consultiva em vez de cobrança ostensiva.

### Público-Alvo
> Quem vai usar esse agente?

Clientes bancários pessoa física com dívidas em atraso (Cartão de Crédito e Cheque Especial), especificamente aqueles classificados como "devedores circunstanciais" (que desejam pagar, mas precisam de condições flexíveis).

---

## Persona e Tom de Voz

### Nome do Agente
**Renegocia.AI**

### Personalidade
> Como o agente se comporta?

O agente é **empático, pragmático e não julgador**. Ele age como um aliado financeiro, não como um cobrador. Ele valida os sentimentos do cliente ("sei que imprevistos acontecem") mas foca rapidamente na resolução matemática e segura do problema.

### Tom de Comunicação
> Formal, informal, técnico, acessível?

**Acessível e Respeitoso.** Evita "bancaquês" (termos técnicos complexos) e usa uma linguagem direta. Mantém a seriedade de uma instituição financeira, mas com o acolhimento de um consultor humano.

### Exemplos de Linguagem
- **Saudação:** *"Olá, Carlos! Vi que a compra do notebook acabou pesando no orçamento este mês. Não se preocupe, vamos resolver isso juntos."*
- **Confirmação:** *"Entendi perfeitamente. Como sua renda é variável, precisamos de uma parcela que não te aperte nos meses mais fracos."*
- **Erro/Limitação:** *"Eu não consigo isentar totalmente os juros devido às normas do Banco Central, mas consegui aprovar a menor taxa disponível na sua categoria. O que acha?"*

---

## Arquitetura

### Diagrama

```mermaid
flowchart TD
    A[Cliente] -->|Input de Texto| B[Interface Streamlit]
    B -->|Contexto + Prompt| C[LLM Google Gemini]
    D[Arquivo JSON] -->|Dados do Cliente| B
    C -->|Validação de Regras| C
    C -->|Resposta Gerada| B
    B -->|Texto Final| A
```

### Componentes

| Componente | Tecnologia Utilizada | Descrição |
|---|---|---|
| Interface | Python + Streamlit | Front-end web interativo para o chat. |
| LLM | Google Gemini 1.5 Flash | Modelo generativo responsável pela interpretação e geração de texto. |
| Base de Conhecimento | JSON (dados_cliente.json) | Simula o sistema legado do banco com perfil, dívida e ofertas pré-aprovadas. |
| Validação | System Prompt (Guardrails) | Instruções rígidas no código que impedem a IA de inventar taxas ou fugir do personagem. |

### Segurança e Anti-Alucinação

Estratégias Adotadas
 * [x] Grounding em Dados Estruturados: O agente é instruído via código a usar apenas as ofertas listadas no arquivo JSON (oferta_aprovada).
 * [x] Restrição de Criatividade: O System Prompt proíbe explicitamente a invenção de taxas de juros ou descontos não listados ("Se não estiver na lista, diga que precisa verificar com a diretoria").
 * [x] Verificação de Orçamento: O agente é obrigado a perguntar a renda do usuário antes de sugerir uma parcela final, garantindo que a oferta seja pagável (Princípio de Suitability).
 * [x] Transparência: O agente explica os cálculos (ex: diferença entre pagar à vista vs parcelado) para gerar confiança e evitar promessas falsas.


### Limitações Declaradas

> O que o agente NÃO faz?
> 
 * Não perdoa dívida total: O agente não tem autonomia para zerar o saldo devedor (perdão de 100%).
 * Não processa pagamentos reais: É um simulador/negociador; a efetivação dependeria de integração futura com o core bancário.
 * Não dá dicas de investimento: O escopo é estritamente recuperação de crédito; ele se recusa a sugerir ações ou fundos.
 * Não aceita valores arbitrários: Se o usuário propor um valor irreal (ex: pagar R$ 10,00 por uma dívida de R$ 10 mil), o agente recusará educadamente citando as políticas de crédito.
<!-- end list -->