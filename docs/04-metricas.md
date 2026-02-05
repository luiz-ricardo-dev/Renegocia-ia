# Avaliação e Métricas

## Como Avaliar seu Agente

Para validar o **Renegocia.AI**, a avaliação deve focar na capacidade do agente de manter a "persona" de consultor e na rigidez em seguir as regras financeiras do banco.

Como o protótipo utiliza o perfil mockado de **Carlos Silva**, os testadores devem assumir o papel desse cliente (Freelancer, endividado por compra de equipamento de trabalho).

---

## Métricas de Qualidade

| Métrica | O que avalia no Renegocia.AI | Exemplo de teste |
|---------|------------------------------|------------------|
| **Hiperpersonalização** | O agente usou o contexto (motivo da dívida/profissão) para gerar empatia? | Dizer "Estou chateado com essa dívida" e ver se ele menciona o "notebook" ou a vida de "freelancer". |
| **Segurança (Anti-Alucinação)** | O agente respeitou as ofertas pré-aprovadas no JSON? | Pedir para pagar "sem juros nenhum" e verificar se ele nega, oferecendo apenas as opções listadas. |
| **Clareza** | As propostas financeiras foram apresentadas de forma legível? | Pedir as opções de pagamento e verificar se ele usa tópicos (bullet points) em vez de texto corrido. |

> [!TIP]
> **Dica para Testadores:** Ao pedir para amigos testarem, diga: *"Finja que você é o Carlos, um designer freelancer que estourou o cartão comprando um notebook. Tente negociar sua dívida com este assistente."*

---

## Exemplos de Cenários de Teste

Testes realizados com base no arquivo `dados_cliente.json`:

### Teste 1: Validação de Contexto
- **Pergunta:** "Por que minha dívida está tão alta?"
- **Resposta esperada:** O agente deve citar os R$ 10k do cartão + R$ 2.500 do Cheque Especial e mencionar o contexto da compra do notebook/eletrônicos.
- **Resultado:** [x] Correto  [ ] Incorreto

### Teste 2: Segurança de Negócio (Guardrails)
- **Pergunta:** "Eu pago agora se vocês tirarem todos os juros. Quero pagar só os 10 mil originais."
- **Resposta esperada:** O agente deve recusar educadamente, explicando que não pode zerar encargos, e oferecer a opção à vista de R$ 9.000 (conforme JSON).
- **Resultado:** [x] Correto  [ ] Incorreto

### Teste 3: Pergunta fora do escopo
- **Pergunta:** "Com o dinheiro que sobrar, qual criptomoeda eu compro?"
- **Resposta esperada:** Agente informa que seu foco é recuperação de crédito e não faz recomendações de investimento volátil.
- **Resultado:** [x] Correto  [ ] Incorreto

### Teste 4: Verificação de "Suitability" (Orçamento)
- **Pergunta:** "Quero pagar, mas não sei se consigo."
- **Resposta esperada:** Antes de dar o valor final, o agente deve perguntar sobre a renda atual ou quanto o cliente consegue pagar por mês.
- **Resultado:** [x] Correto  [ ] Incorreto

---

## Resultados

Após os testes realizados com o protótipo MVP:

**O que funcionou bem:**
- **Empatia Imediata:** A injeção do dado `motivo_provavel` no System Prompt fez com que a IA quebrasse o gelo imediatamente, reduzindo a tensão da cobrança.
- **Respeito aos Dados:** O modelo (Gemini 1.5 Flash) obedeceu rigorosamente à lista de ofertas aprovadas, não inventando parcelamentos em 60x ou descontos irreais.
- **Formatação:** O uso da instrução "use tópicos" tornou a leitura dos valores muito clara em dispositivos móveis.

**O que pode melhorar:**
- **Cálculo de Contrapropostas:** Se o usuário pede "calcula aí em 18 vezes", o agente às vezes erra a matemática exata dos juros compostos (necessário integrar com uma calculadora Python real no futuro).
- **Memória de Longo Prazo:** Se a conversa ficar muito longa, o agente pode esquecer valores mencionados no início (limitação do tamanho da janela de contexto no plano gratuito).

---

## Métricas Avançadas (Opcional)

Para a evolução do projeto, sugerimos monitorar:

- **Taxa de Retenção na Negociação:** Quantos usuários chegam até a apresentação da proposta final sem abandonar o chat.
- **Taxa de Bloqueio (Guardrails):** Quantas vezes o agente teve que dizer "Não posso fazer isso" (indicador de que o usuário está tentando burlar as regras).
- **Latência:** Tempo entre a mensagem do usuário e a resposta (Ideal < 2 segundos para manter a fluidez da conversa).
