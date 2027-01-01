# Aula 062 — Relatórios executivos de incidentes e one-pagers: indo direto ao ponto (BLUF — Bottom Line Up Front)

*Fase 2 · Módulo 7 — Comunicação Técnica Escrita e Assíncrona*

## 📌 Resumo da regra

No **BLUF**, a conclusão abre o texto: **status**, **impacto de negócio** e **decisão pedida** nas primeiras linhas. Separe fatos confirmados de hipóteses (*under investigation*), use voz ativa e verbos diretos, e envie *logs* e cronologia ao apêndice técnico.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| BLUF / root cause | igual | igual |
| Documento | *one-pager / exec summary* | *briefing note / exec brief* |
| Ortografia | *defense, color* | *defence, colour* |
| Alerta sério | *critical outage* | *material disruption / non-trivial risk* |
| Franqueza | *to be direct* | *I must be candid* |

## 💬 5 frases de ouro

1. **Bottom line: line four was offline for ninety minutes, and service is fully restored.** — Resumo: linha quatro parou noventa minutos; serviço restaurado.
2. **Physical production continued uninterrupted, and no safety systems or customer data were exposed.** — Produção seguiu normal, sem impacto em segurança ou dados.
3. **Root cause remains under investigation pending vendor diagnostics, with a full update due Thursday.** — Causa raiz em investigação; atualização na quinta.
4. **The threat is contained and the impact is mitigated, though permanent remediation is still scheduled.** — Ameaça contida e impacto mitigado; correção definitiva ainda agendada.
5. **Decision needed by Friday: approve the redundant link or accept a single point of failure.** — Até sexta: aprovar link redundante ou aceitar ponto único de falha.

## ⚠️ Alerta de portunglês

- ❌ Tratar *contained* como *resolved* → ✅ **contido = dano estancado; resolvido = corrigido**.
- ❌ Eufemismo (*"minor anomaly"*) → ✅ **verbo direto** (*"stopped logging telemetry"*).

## ✍️ Mini-treino

1. O que abre um relatório BLUF?
2. Onde ficam capturas e *timestamps*?
3. O que é *"a non-trivial risk"* no Reino Unido?

**Gabarito:** 1) Status, impacto e decisão pedida · 2) Apêndice técnico · 3) Risco sério/relevante.
