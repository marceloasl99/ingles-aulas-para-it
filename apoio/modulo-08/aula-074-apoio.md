# Aula 074 — Privacidade de dados, propriedade intelectual e risco de terceiros em soluções de IA

*Fase 3 · Módulo 8 — IA na Indústria, Governança e Risco*

## 📌 Resumo da regra

Plano *enterprise* não elimina risco. Cheque **retenção** (*training opt-out* vs. *zero data retention*), **PI** (titularidade e *IP indemnity*), **terceiros** (*sub-processors*, residência, aviso de troca de modelo) e **exclusão** em índices vetoriais.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Contratos | *DPA, tenant isolation, IP indemnity* | igual |
| Dados pessoais | *PII* | *personal data* (GDPR) |
| Avaliação | *PIA* | *DPIA* |
| Grafia | *license, anonymization* | *licence, anonymisation* |
| Rejeição forte | *deal-breaker* | *take a rather dim view of* |
| Ponto de falha | *where it breaks down* | *where the wheels wobble* |

## 💬 5 frases de ouro

1. **Opting out of model training is only the baseline; we also require zero data retention and strict tenant isolation.** — Não treinar é básico; exija retenção zero e isolamento.
2. **We need contractual clarity that we retain full ownership of all outputs, backed by IP indemnity.** — Exija titularidade dos outputs e indenização de PI.
3. **Legal needs a complete sub-processor list confirming data residency, encryption boundaries, and notice rights for model swaps.** — Liste subprocessadores, residência e aviso de troca.
4. **The standard agreement disclaims third-party copyright risk and shifts full liability back onto our company.** — O contrato padrão transfere risco autoral para nós.
5. **Can you confirm how fast deletion requests purge records across vector indexes, cached histories, and backup snapshots?** — Confirme exclusão em vetores, históricos e backups.

## ⚠️ Alerta de portunglês

- ❌ *masked data is anonymous* → ✅ **pseudonymisation ≠ true anonymisation**: reidentificável continua dado pessoal.
- ❌ *no training = no storage* → ✅ **training opt-out ≠ zero data retention**.

## ✍️ Mini-treino

1. Diferencie *disclaim risk* e *IP indemnity*.
2. O que são *redlines*?
3. Por que *sub-processor* em página dinâmica é risco?

**Gabarito:** 1) *disclaim* rejeita responsabilidade; *indemnity* cobre reclamações · 2) Edições marcadas no contrato · 3) Mudanças ocorrem sem aviso contratual.
