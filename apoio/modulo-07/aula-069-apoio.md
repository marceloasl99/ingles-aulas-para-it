# Aula 069 — Explicando trade-offs arquiteturais (custo, prazo, segurança e complexidade) para não técnicos

*Fase 2 · Módulo 7 — Comunicação Técnica Escrita e Assíncrona*

## 📌 Resumo da regra

Troque jargão por quatro alavancas: **custo, prazo, segurança e complexidade**. Traga **três opções** (mínima, recomendada e alvo), explicite o **risco residual** e indique decisões reversíveis (*two-way door*).

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Termos iguais | *trade-off / gold-plating* | igual |
| Estimativa | *ballpark figure* | *indicative cost* |
| Economia burra | *false economy* | igual (muito usado no UK) |
| Prazo irreal | *unrealistic timeline* | *rather optimistic timeline* |
| Risco | *buy down risk* | *mitigate residual risk* |
| *Schedule* | /sk-/ | /ʃ-/ (ou /sk-/) |

## 💬 5 frases de ouro

1. **We are trading speed today for higher outage risk and heavier manual cleanup later.** — Velocidade hoje por mais risco de parada depois.
2. **We consciously accept that residual risk for now and compensate with strict segmentation and live alerting.** — Aceitamos risco residual com segmentação e alertas.
3. **This pilot is a two-way door: we can swap it next quarter without rebuilding the plant network.** — Piloto reversível sem refazer a rede.
4. **Option two captures ninety percent of the risk reduction within our current budget envelope.** — Opção dois reduz noventa por cento do risco no orçamento.
5. **Given the hourly cost of an unplanned stoppage, cutting redundancy here is a classic false economy.** — Cortar redundância aqui é falsa economia.

## ⚠️ Alerta de portunglês

- ❌ Dizer *"No, we must do it"* → ✅ **opções + risco residual** para decisão.
- ❌ Prometer *"zero risk"* → ✅ **dizer o que fica mitigado** e o que resta.

## ✍️ Mini-treino

1. Qual termo britânico define um corte barato que sai caro?
2. O que é *two-way door* em arquitetura?
3. Como devolver ao *sponsor* um pedido de prazo apertado?

**Gabarito:** 1) *False economy* · 2) Decisão reversível · 3) Aceitar prazo se o *sponsor* assinar o risco residual.
