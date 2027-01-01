# Aula 060 — Revisão prática do Módulo 6: Simulação completa de crise cibernética entre Brasil, EUA e Reino Unido

*Fase 2 · Módulo 6 — Troubleshooting, Operações e Gestão de Crises*

## 📌 Resumo da regra

Integra o **Módulo 6**: *triage* (**pcaps/jitter**), *war room*, contenção OT, **IoCs**, resumo executivo, **DRP/RTO**, **blameless post-mortem**, **SLA/SLO/MTTR** e gestão de fornecedores. Fale em fato, impacto, controle e prazo.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Fornecedor / escala | *vendor, on-call rotation* | *supplier, on-call rota* |
| Decisão do conselho | *make a decision* | *take a decision* |
| Cópias isoladas / drill | *air-gapped, recovery drill* | *ring-fenced, rehearsal* |
| Pós-incidente | *post-mortem / hot wash* | *post-incident review / wash-up* |
| Cobrança educada | *not enough right now* | *not quite going to cut it* |
| Termos técnicos base | *IoC, RPO, RTO, SLA, SLO, MTTR* | igual |

## 💬 5 frases de ouro

1. **We are isolating the shared conduit now while keeping the production line safely on manual fallback.** — Isolando o conduit mantendo a linha em modo manual.
2. **Production remains safe on manual fallback, and containment stopped lateral movement within twelve minutes.** — Produção segura; movimento lateral contido em doze minutos.
3. **Object lock is untouched, and clean-room validation puts our verified RTO at four hours.** — *Object lock* íntegro; RTO verificado de quatro horas.
4. **Restoring within four hours avoids external SLA credits, yet consumes half our internal error budget.** — Evita créditos de SLA, mas consome meio *error budget*.
5. **Once service is stable, we shall run a blameless wash-up focused on systemic gaps and owned actions.** — Após estabilizar, faremos revisão sem culpabilização.

## ⚠️ Alerta de portunglês

- ❌ Pânico e siglas soltas → ✅ **fato, impacto, controle e prazo**.
- ❌ Ignorar *understatement* britânico → ✅ *not quite going to cut it*, *fob off* e *rather brave* exigem ação.

## ✍️ Mini-treino

1. Quatro itens de um check-in de *war room*?
2. Por que *manual fallback* precede *reboot*?
3. O que fecha o ciclo antes de RFCs/ADRs?

**Gabarito:** 1) Fato, impacto/contenção, responsável, prazo · 2) Segurança física/operacional · 3) *Blameless post-mortem*.
