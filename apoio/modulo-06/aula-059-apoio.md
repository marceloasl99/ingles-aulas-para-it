# Aula 059 — Escalonamento crítico e gestão de fornecedores (vendors) em chamadas de emergência

*Fase 2 · Módulo 6 — Troubleshooting, Operações e Gestão de Crises*

## 📌 Resumo da regra

Em chamadas P1, ancore a cobrança em **severidade**, **evidência (logs/pcaps)**, **ponto focal único**, **updates a cada trinta minutos** e **SLA**. Separe *workaround* de *certified fix* e proteja acesso/NDA.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Fornecedor | *vendor* | *supplier* (também *vendor* em TI) |
| Escala de plantão | *on-call rotation / roster* | *on-call rota* |
| Enrolar / desconversar | *stall / pass the buck* | *fob us off* |
| Cobrança firme | *we need Tier 3 right now* | *not quite going to cut it* |
| Contato comercial | *executive sponsor* | *account director* |
| Termos de suporte | *escalation, ticket, workaround* | igual |

## 💬 5 frases de ouro

1. **This is a severity-one outage; we need your on-call engineering lead on this bridge immediately.** — É uma queda severidade um; precisamos do seu líder de engenharia na chamada agora.
2. **An automated ticket acknowledgment does not satisfy our contractual thirty-minute response window.** — Confirmação automática de chamado não cumpre a janela contratual de trinta minutos.
3. **Let's stop passing the buck and troubleshoot in parallel using the shared packet capture.** — Vamos parar de empurrar a culpa e investigar em paralelo com a captura de pacotes.
4. **I need a single point of contact and written status updates every thirty minutes.** — Preciso de um ponto focal único e atualizações por escrito a cada trinta minutos.
5. **With respect, the standard queue is not quite going to cut it; please escalate to your duty manager.** — Com respeito, a fila padrão não resolve; escale para o gerente de plantão.

## ⚠️ Alerta de portunglês

- ❌ *give full access to go faster* → ✅ **sanitized logs + supervised, recorded session**.
- ❌ Misturar *acknowledgment* com *resolution* → ✅ **exija workaround/rollback ou SLA de resposta técnica**.

## ✍️ Mini-treino

1. Diferença entre *workaround* e *certified release*?
2. O que significa *being fobbed off*?
3. Equivalente britânico para *on-call rotation*?

**Gabarito:** 1) Contorno temporário vs. versão validada para produção · 2) Ser enrolado com desculpas prontas · 3) *On-call rota*.
