# Aula 071 — IA na Indústria 4.0: manutenção preditiva, gêmeos digitais e riscos operacionais em OT

*Fase 3 · Módulo 8 — IA na Indústria, Governança e Risco*

## 📌 Resumo da regra

Separe manutenção reativa, preventiva e preditiva, conecte gêmeos digitais à telemetria real e mantenha *advisory mode* antes de automação *closed-loop*. Exponha omissões com *gloss over* e *phased gates*.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Conceitos | *predictive maintenance, digital twin* | igual |
| Isolamento OT | *data diode, read-only* | igual |
| Maturação | *soak period* | *bed in* |
| Parada | *unplanned downtime* | *unplanned stoppage* |
| Concordância | *the team is* | *the team are* |
| Alerta suave | *premature* | *rather ambitious / hardly comforting* |

## 💬 5 frases de ouro

1. **Predictive maintenance shifts repairs into planned downtime instead of triggering an emergency stoppage.** — Preditiva move reparos para parada planejada.
2. **Until the model proves stable, it operates strictly in advisory mode behind a read-only data diode.** — Até estabilizar, opera em modo consultivo via diodo unidirecional.
3. **Their proposal glossed over sensor drift and gave no plan for corrupted telemetry feeds.** — Ignorou deriva de sensores e falhas de telemetria.
4. **Moving to closed-loop actuation across a shared conduit introduces real safety and security exposure.** — Malha fechada compartilhada amplia risco físico e cibernético.
5. **We should benchmark every anomaly alert against actual work orders before approving the next phase.** — Compare cada alerta com ordens reais antes de avançar.

## ⚠️ Alerta de portunglês

- ❌ *zero downtime* → ✅ **reduce unplanned downtime**: absolutos quebram credibilidade técnica.
- ❌ *the vendor didn't talk about* → ✅ **glossed over**: preciso e executivo.

## ✍️ Mini-treino

1. Que expressão britânica indica um modelo "se firmar"?
2. Diferencie *advisory mode* de *closed-loop actuation*.
3. Suavize: "Your lab accuracy means nothing here."

**Gabarito:** 1) *bed in* · 2) Consultivo recomenda; malha fechada atua sozinha · 3) *Lab accuracy is hardly comforting once dust, heat, and variable loads enter the picture.*
