# Aula 041 — Normativa ISA/IEC 62443: Zones, Conduits, Security Levels e requisitos de maturidade

*Fase 2 · Módulo 5 — Cibersegurança Industrial, Identidade e Defesa*

## 📌 Resumo da regra

A **ISA/IEC 62443** estrutura segurança OT em **Zones** (agrupamento por risco, não só local físico), **Conduits** (fluxos lógicos com controles impostos), **Security Levels** (**SL-T** alvo, **SL-C** capacidade nativa, **SL-A** alcançado) e **Maturity Levels** (repetibilidade de processo). *Compensating controls* fecham lacunas em legado.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Zone, conduit, SL | igual | igual |
| Programa / defesa | *program / defense* | *programme / defence* |
| Norma voluntária | *compliance / conformance* | prefere *conformance* |
| Crítica educada a SL 4 | *too costly without risk data* | *a rather bold ask* |
| Coletivo (*the plant*) | singular (*has*) | aceita plural (*have got*) |

## 💬 5 frases de ouro

1. **We should group these controllers into a separate zone based on shared risk and consequence.** — Agrupe controladores em zonas por risco compartilhado.
2. **Every conduit crossing into the control zone must enforce protocol-aware filtering and least privilege.** — Todo conduit deve impor filtragem e menor privilégio.
3. **When native capability falls short of target, compensating controls bridge the gap to achieved security.** — Controles compensatórios cobrem lacunas até o alvo.
4. **Have we run a formal risk assessment to justify SL-T four across non-critical lines?** — Há avaliação de risco justificando SL-T quatro?
5. **Technically the controls are solid, yet repeatable cross-shift procedures remain our biggest maturity gap.** — Procedimentos repetíveis entre turnos são nossa maior lacuna.

## ⚠️ Alerta de portunglês

- ❌ *physical zone* como único critério → ✅ **zone by shared risk**.
- ❌ Misturar *compliance* e *conformance* → ✅ **conformance** (norma voluntária); *compliance* (lei/contrato).

## ✍️ Mini-treino

1. Diferencie SL-T, SL-C e SL-A.
2. Por que proximidade física não define *zone*?
3. O que significa *a rather bold ask*?

**Gabarito:** 1) SL-T = alvo por risco; SL-C = capacidade nativa; SL-A = nível alcançado · 2) Ativos no mesmo prédio podem ter criticidades muito diferentes · 3) Pedido caro ou irrealista sem justificativa de risco.
