# Aula 075 — Avaliando fornecedores de IA: separando hype de valor mensurável e fazendo perguntas técnicas duras

*Fase 3 · Módulo 8 — IA na Indústria, Governança e Risco*

## 📌 Resumo da regra

Avalie fornecedores em três frentes: **dados reais** (contra *baseline*, não *cherry-picked demo*), **arquitetura e custo total** (evitando *thin wrapper* e custo oculto de inferência) e **saída limpa** (*exit clause* e teste de exportação).

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Termos centrais | *PoC, vendor lock-in, thin wrapper* | igual |
| Teste lado a lado | *bake-off / head-to-head trial* | igual |
| Preços e termos | *pricing and terms* | *commercials* |
| Sob medida | *custom* | *bespoke* |
| Retorno | *ROI* | *ROI / value for money* |
| Cobrança suave | *show the real metrics* | *remarkably polished; grateful to see...* |

## 💬 5 frases de ouro

1. **Before we advance past discovery, we need to validate those claims on a messy, representative dataset.** — Valide alegações em dados reais e imperfeitos.
2. **We will tie the pilot to triage cycle time, precision against engineer review, and total token spend.** — Atrele o piloto a tempo, precisão e custo de tokens.
3. **How portable are our fine-tuned workflows, embeddings, and audit histories if we switch vendors next year?** — Confirme portabilidade de fluxos, embeddings e logs.
4. **Under the hood, it looks largely like a thin wrapper around a commercial API, which raises lock-in questions.** — Parece casca fina sobre API comercial, com risco de lock-in.
5. **Let us define a written walk-away threshold before the trial begins, including a clean data export test.** — Defina critério de desistência e teste de exportação.

## ⚠️ Alerta de portunglês

- ❌ *smoke and mirrors* diante do fornecedor → ✅ **unverified claims / cherry-picked demo**: técnico e firme.
- ❌ *we quit if it fails* → ✅ **written walk-away threshold**.

## ✍️ Mini-treino

1. O que é um *thin wrapper*?
2. Por que testar exportação no dia vinte e cinco?
3. O que significa *commercials* no Reino Unido?

**Gabarito:** 1) Interface simples sobre API comercial · 2) Provar saída limpa antes de assinar · 3) Preços e termos contratuais.
