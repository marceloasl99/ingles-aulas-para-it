# Aula 077 — Operações SOC e OT assistidas por IA: human-in-the-loop e automação com responsabilidade

*Fase 3 · Módulo 8 — IA na Indústria, Governança e Risco*

## 📌 Resumo da regra

Separe **enriquecimento assistivo** de **contenção autônoma**: **human-in-the-loop** (aprovação prévia), **human-on-the-loop** (exceções com *kill switch*) e **human-out-of-the-loop** (evitado em OT). Mitigue *alert fatigue*, *automation bias* e *false negatives*.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Termos de SOC | *SOC, alert fatigue* | igual |
| Troca de turno | *shift handoff* | *shift handover* |
| Fila no SOC | *alert queue / triage queue* | igual |
| Procedimento | *playbook* | *operating procedure* |
| Salvaguarda dupla | *belt-and-suspenders* | *belt-and-braces* |
| Recusa polida | *premature* | *feels rather bold* |

## 💬 5 frases de ouro

1. **We use the AI copilot to correlate alerts and enrich indicators, leaving containment strictly human-in-the-loop.** — O copiloto correlaciona e enriquece alertas; contenção segue humana.
2. **Isolating a laptop carries low risk; auto-blocking a SCADA conduit can trip an entire production line.** — Isolar notebook tem baixo risco; bloquear conduíte SCADA pode parar linha.
3. **Every AI triage recommendation must display underlying evidence and a one-click path back to raw logs.** — Toda recomendação mostra evidência e acesso direto aos logs brutos.
4. **We should track false-negative escape rates in shadow mode rather than celebrating alert reduction alone.** — Meça falsos negativos em *shadow mode*, não só queda de alertas.
5. **Keeping OT containment strictly human-in-the-loop gives us a sensible belt-and-braces safeguard during shift handover.** — Contenção OT humana garante salvaguarda dupla na troca de turno.

## ⚠️ Alerta de portunglês

- ❌ *excess of notifications* → ✅ **alert fatigue**.
- ❌ *cancel the AI decision* → ✅ **override an action / revert a rule**.

## ✍️ Mini-treino

1. Que risco *automation bias* traz à noite?
2. Por que recusar *human-out-of-the-loop* em OT?
3. Diferencie *shift handoff* de *handover*.

**Gabarito:** 1) Carimbar alertas sem checar logs · 2) Pode parar linha e gerar risco físico · 3) Regionalismo EUA vs. Reino Unido.