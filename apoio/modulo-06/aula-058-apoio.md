# Aula 058 — Métricas de confiabilidade: SLA, SLO, MTTR, MTTD e uptime explicados com precisão

*Fase 2 · Módulo 6 — Troubleshooting, Operações e Gestão de Crises*

## 📌 Resumo da regra

Separe **SLI** (sinal), **SLO** (meta interna com folga) e **SLA** (contrato com *service credits*). O **error budget** é a indisponibilidade permitida pelo SLO. Defina qual **R** seu **MTTR** mede (*restore* vs. *resolve*) e diferencie de **RPO/RTO**.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Métricas-chave | *SLA, SLO, SLI, MTTR, MTTD, uptime* | igual |
| Matemática | *math* | *maths* |
| Zero decimal | *zero point one percent* | *nought point one per cent* |
| Manutenção | *planned maintenance* | *planned works* |
| Remédio contratual | *service credits* | *service credits* (evitar *penalty*) |
| Anual | *per year* | *per annum / per year* |

## 💬 5 frases de ouro

1. **Our contractual SLA guarantees ninety-nine point nine percent uptime, while our internal SLO targets ninety-nine point nine five percent to preserve a buffer.** — SLA de 99,9% vs. SLO interno de 99,95%.
2. **We burned nearly the entire quarterly error budget, so non-critical changes are temporarily frozen.** — Quase esgotamos o error budget; mudanças congeladas.
3. **Three nines allows roughly eight point seven six hours of unplanned downtime each year.** — Três noves permitem ~8,76 horas/ano fora.
4. **When I quote MTTR, I mean mean time to restore service, not full root-cause resolution.** — MTTR aqui é restauração, não causa raiz.
5. **The maths leaves minimal headroom before another outage triggers service credits under the contract.** — Margem mínima antes de créditos de serviço.

## ⚠️ Alerta de portunglês

- ❌ *MTTR* sem definir o R → ✅ **especifique *time to restore* vs. *full resolution***.
- ❌ *contractual penalty* em todo contexto → ✅ **service credits** (termo contratual seguro).

## ✍️ Mini-treino

1. Indisponibilidade anual aproximada de *four nines* (99,99%)?
2. Por que o SLO deve ser mais rígido que o SLA?
3. Equivalente britânico para *zero point one percent*?

**Gabarito:** 1) Cerca de 52,6 minutos/ano · 2) Para manter margem/error budget antes da quebra contratual · 3) *Nought point one per cent*.
