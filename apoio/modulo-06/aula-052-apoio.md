# Aula 052 — War Room (Sala de Crise): assumindo o comando, delegando ações e reportando status sob pressão

*Fase 2 · Módulo 6 — Troubleshooting, Operações e Gestão de Crises*

## 📌 Resumo da regra

Numa *War Room*, declare o **Incident Commander**, nomeie um *scribe* e proteja o canal principal de ruído. Delegue com **dono único + entregável + prazo + readback**. Reporte **SITREP** separando fatos confirmados, não confirmados e horário exato da próxima atualização.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Termos-chave | *War Room, SITREP, sev-one* | igual |
| Status intermediário | *yellow* | *amber* |
| Quem registra | *scribe / incident logger* | *scribe / logger* |
| Abrir ponte | *spin up a War Room* | *stand up a major incident bridge* |
| Controle de voz | *let's park that* | *hold for a moment whilst...* |
| Estimativa | *ETA, deadline* | *rough ETA, half past* |

## 💬 5 frases de ouro

1. **Team, I am assuming the role of Incident Commander for this severity-one bridge.** — Time, assumo o papel de Comandante do Incidente nesta ponte sev-1.
2. **Good hypothesis, let's park that for now and stay laser-focused on active containment.** — Boa hipótese, vamos estacionar isso agora e focar na contenção.
3. **Give me a quick readback on your action and confirm you will not reboot the switch yet.** — Me dê um retorno rápido confirmando que não vai reiniciar o switch ainda.
4. **Confirmed: an unauthorized device is on bay four. Unconfirmed: whether any adjacent VLANs are affected.** — Confirmado: há um dispositivo não autorizado na baia 4. Não confirmado: impacto em VLANs vizinhas.
5. **Could I ask colleagues to hold for a moment whilst we take our round-robin update and confirm each ETA?** — Podem aguardar um instante enquanto fazemos a rodada de status e confirmamos prazos?

## ⚠️ Alerta de portunglês

- ❌ *"Can someone check the firewall?"* → ✅ **dono único, tarefa e prazo**.
- ❌ Interromper no improviso para parecer urgente → ✅ **estacionar em side thread e exigir readback**.

## ✍️ Mini-treino

1. Quais 4 elementos entram numa delegação de *War Room*?
2. O que significa *amber* no contexto britânico?
3. Para que serve o *readback*?

**Gabarito:** 1) Nome, ação, entregável e prazo · 2) Risco real de escalonamento · 3) Evitar erro/reinício acidental por mal-entendido.