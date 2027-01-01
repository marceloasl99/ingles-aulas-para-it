# Aula 011 — Condicionais mistas e de terceiro tipo: analisando incidentes passados e decisões alternativas

*Fase 1 · Módulo 2*

## 📌 Resumo da regra

Em *post-mortems*, separe causas e efeitos: **3º tipo** (passado → passado): *If + had done, would/could/might have done*. **Mista A** (passado → presente): *If + had done, wouldn't be doing*. **Mista B** (estado → passado): *If + weren't / didn't, wouldn't have done*. Nunca use *would have* no *if*.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Gramática | *had done / would have* | igual |
| Inversão negativa | *if we hadn't caught* | *had we not caught* |
| Tom | direto | *understatement* |
| Duas semanas atrás | *two weeks ago* | *a fortnight ago* |
| Em apuros | *in a tough spot* | *in a proper pickle* |

## 💬 5 frases de ouro

1. **If we had isolated the segment sooner, the outage would have been contained.** — Se tivéssemos isolado antes, conteríamos a queda.
2. **Had we tested the rollback script in the lab, recovery would have taken five minutes.** — Testado o *rollback*, recuperar levaria cinco minutos.
3. **If we had patched that legacy host last quarter, we wouldn't be facing an audit finding today.** — Patch feito antes evitaria o achado hoje.
4. **If the plant weren't running unsupported firmware, the scan wouldn't have tripped the controller.** — Sem firmware obsoleto, o scan não derrubaria o CLP.
5. **Had we not caught the drift in staging, we would have been in a proper pickle over the holiday.** — Sem pegar o desvio, seria um baita apuro.

## ⚠️ Alerta de portunglês

- ❌ *If we would have tested...* → ✅ **If we had tested...**
- ❌ *would of* → ✅ **would have** (ou *would've*).

## ✍️ Mini-treino

1. Corrija: *If we would have blocked that port, nothing happened.*
2. Una: *We skipped telemetry last quarter, so we are reconstructing logs today.*
3. Modal para capacidade perdida?

**Gabarito:** 1) *If we had blocked that port, nothing would have happened.* · 2) *If we hadn't skipped telemetry last quarter, we wouldn't be reconstructing logs today.* · 3) *Could have*.
