# Aula 061 — Escrevendo e defendendo RFCs e Architecture Decision Records (ADRs) com clareza executiva

*Fase 2 · Módulo 7 — Comunicação Técnica Escrita e Assíncrona*

## 📌 Resumo da regra

Separe **RFC** (proposta aberta a debate) de **ADR** (registro imutável da decisão). O RFC traz problema, alternativas descartadas, *non-goals* e prazo. O ADR registra *Status*, *Context*, *Decision* e *Consequences* com os *trade-offs* aceitos. Nunca sobrescreva um ADR antigo: marque como *superseded*.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| RFC / ADR / trade-off | igual | igual |
| Ortografia | *analyze, prioritize* | *analyse, prioritise* |
| Iniciativa | *program* | *programme* |
| Pedido de revisão | *add blocking concerns* | *subject to feedback / a steer* |
| Coletivo (*team*) | *the team is* | *the team are* |
| Crítica contida | *not viable* | *not ideal / rather brave* |

## 💬 5 frases de ouro

1. **This violates our least-privilege policy and blocks audit sign-off across three plants.** — Viola o menor privilégio e trava a auditoria.
2. **This RFC does not alter local HMI authentication on the line itself.** — Não altera a autenticação local da HMI.
3. **We ruled it out because credential sharing would persist and logging would remain fragmented.** — Descartamos: seguiria compartilhamento de credenciais e log fragmentado.
4. **This onboarding delay is accepted in exchange for full session recording.** — Aceitamos o atraso em troca de gravação completa.
5. **We would propose adopting option B, subject to feedback from the plant leads.** — Proporíamos a opção B, sujeita ao retorno da planta.

## ⚠️ Alerta de portunglês

- ❌ Misturar *RFC* e *ADR* → ✅ **tom exploratório no RFC, taxativo no ADR**.
- ❌ *"Defend against comments"* → ✅ **"address blocking concerns"** ou **"defend the trade-off"**.

## ✍️ Mini-treino

1. Qual seção do RFC barra debates fora de escopo?
2. O que significa *"rather brave"* dito por um britânico?
3. Como atualizar um ADR antigo quando a decisão muda?

**Gabarito:** 1) *Non-goals* · 2) Arriscado/imprudente · 3) Marcar como *superseded* e criar novo ADR.
