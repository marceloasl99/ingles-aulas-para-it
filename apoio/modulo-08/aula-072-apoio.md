# Aula 072 — LLMs, agentes de IA e operational guardrails em fluxos de engenharia e suporte

*Fase 3 · Módulo 8 — IA na Indústria, Governança e Risco*

## 📌 Resumo da regra

Separe **LLM** (texto probabilístico), **RAG** (fontes curadas) e **AI agent** (aciona ferramentas). Em produção, combine controle determinístico, *least-privilege*, validação de *schema*, *rate limits*, aprovação humana, *evals* e *audit logs*.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Termos técnicos | *LLM, RAG, guardrails, toil* | igual |
| Limitar acesso | *scope permissions* | *ring-fence permissions* |
| Proteção dupla | *belt-and-suspenders* | *belt-and-braces* |
| Duas semanas | *two weeks* | *fortnight* |
| Alerta suave | *that feels risky* | *feels a bit spirited* |

## 💬 5 frases de ouro

1. **LLMs excel at synthesizing noisy incident threads, yet deterministic scripts should remain the gatekeeper for changes.** — LLMs sintetizam threads; scripts controlam mudanças.
2. **Because our RAG index was stale, the assistant cited a deprecated command and returned an ungrounded step.** — Índice RAG vencido gerou passo obsoleto e sem base.
3. **Before granting write permissions, we wrap every tool call in schema validation, rate limits, and an approval gate.** — Protegemos chamadas de escrita com validação, limites e aprovação.
4. **The agent must fail gracefully and escalate to an engineer whenever confidence drops or a tool times out.** — Deve falhar com segurança e escalar em baixa confiança.
5. **Before we promote a new prompt template, it must clear our offline evaluation suite covering historical tickets.** — Novo prompt passa por *evals* antes de subir.

## ⚠️ Alerta de portunglês

- ❌ *the AI lied* → ✅ **returned an ungrounded step / hallucinated a flag**: diagnóstico técnico.
- ❌ *bot* para tudo → ✅ **LLM / RAG / AI agent**: esclarece o raio de impacto.

## ✍️ Mini-treino

1. Equivalente britânico de *belt-and-suspenders*?
2. Quatro itens de um *audit log* de agente?
3. Quando o agente deve escalar ao humano?

**Gabarito:** 1) *belt-and-braces* · 2) Prompt, trecho recuperado, versão do modelo e resposta da ferramenta · 3) Baixa confiança ou *timeout* de API.
