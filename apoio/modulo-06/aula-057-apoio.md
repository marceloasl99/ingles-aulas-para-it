# Aula 057 — Blameless Post-Mortems e Análise de Causa Raiz (RCA): conduzindo lições aprendidas sem caça às bruxas

*Fase 2 · Módulo 6 — Troubleshooting, Operações e Gestão de Crises*

## 📌 Resumo da regra

*Blameless* não significa ausência de responsabilidade: significa separar **erro humano (sintoma)** de **lacunas sistêmicas (causa)**. Reconstrua a linha do tempo em **UTC**, distinga **trigger** de **contributing factors** e converta achados em ações com dono único, prazo e verificação automatizada.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Reunião pós-incidente | *post-mortem / hot wash* | *post-incident review / wash-up* |
| Acusar pessoas | *finger-pointing / witch hunt* | *apportioning blame / blame game* |
| Ações corretivas | *action items* | *remediation actions* |
| Franqueza / grafia | *candor, recognize* | *candour, recognise* |
| Criticar controle | *the process broke down* | *a slight gap in sign-off* |
| Verbo coletivo | *our team is happy* | *our team are happy* |

## 💬 5 frases de ouro

1. **This is a blameless post-mortem; our goal is to uncover systemic gaps, not put anyone on trial.** — Esta revisão é sem culpabilização: buscamos lacunas sistêmicas, não julgar pessoas.
2. **What allowed an expired exception to remain active without triggering an automated alert?** — O que permitiu uma exceção vencida seguir ativa sem gerar alerta?
3. **The expired certificate was the immediate trigger, while missing checks were the contributing factors.** — O certificado vencido foi o gatilho; a falta de checagens, os fatores contribuintes.
4. **During peak turnaround season, manual spreadsheet tracking falls straight through the cracks.** — Na parada programada, o controle manual em planilha cai no esquecimento.
5. **Every remediation item needs a named owner, a firm deadline, and an automated verification check.** — Toda ação exige dono nominal, prazo firme e checagem automatizada.

## ⚠️ Alerta de portunglês

- ❌ *find who is the guilty / culpable* → ✅ **identify systemic root causes**.
- ❌ *be more careful next time* como ação → ✅ **enforceable guardrail + verification check**.

## ✍️ Mini-treino

1. Diferença entre *trigger* e *contributing factors*?
2. O que significa *falls through the cracks*?
3. Equivalente britânico para *hot wash*?

**Gabarito:** 1) Evento imediato vs. fraquezas que ampliaram a falha · 2) Passar despercebido/cair no esquecimento · 3) *Wash-up*.
