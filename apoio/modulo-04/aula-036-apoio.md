# Aula 036 — Vocabulário avançado de chão de fábrica: linhas de produção, CLPs (PLCs), SCADA, HMI, historians e paradas programadas

*Fase 2 · Módulo 4 — Redes Corporativas, Industriais e Chão de Fábrica*

## 📌 Resumo da regra

Na planta, a hierarquia vai da **production line** (células e sensores) ao **PLC** (*scan cycle* em milissegundos, I/O), **HMI** (painel local da máquina), **SCADA** (supervisão, alarmes e *setpoints*) e **historian** (*deadband compression* para MES/OEE). Diferencie *changeover*, *planned outage*, *turnaround* (parada geral) e *unplanned trip / line-down event*.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| PLC, SCADA, HMI, historian | igual | igual |
| Parada programada | *planned outage / turnaround* | *planned shutdown / maintenance slot* |
| Válvula de retenção | *check valve* | *non-return valve* |
| Chave fixa / alumínio | *wrench / aluminum* | *spanner / aluminium* |
| Programa (PLC) | *program* | *program* (obra/plano: *programme*) |

## 💬 5 frases de ouro

1. **Line three is running a changeover right now before the morning shift handover.** — A linha três troca de lote antes da passagem de turno.
2. **The PLC scan cycle jumped after we added a new analog input card to the remote rack.** — O ciclo do PLC subiu após incluir cartão analógico.
3. **We hit an alarm flood on SCADA while the local HMI only showed one interlock.** — Enxurrada no SCADA; HMI mostrou um intertravamento.
4. **Deadband compression lets the historian record real drifts without flooding storage.** — Banda morta registra desvios sem lotar o disco.
5. **We are pushing that upgrade into the annual turnaround rather than risking a line-down event.** — Levamos o upgrade para a parada geral anual.

## ⚠️ Alerta de portunglês

- ❌ *CLP* e *IHM* em inglês → ✅ **PLC** e **HMI**.
- ❌ *programmed stop* → ✅ **planned outage / scheduled maintenance window**.

## ✍️ Mini-treino

1. Diferencie *HMI* e *SCADA*.
2. Quando usar *turnaround* vs. *changeover*?
3. No UK, como pedir *check valve* e *wrench*?

**Gabarito:** 1) HMI é local na máquina; SCADA supervisiona várias linhas · 2) *Turnaround* é parada geral longa; *changeover* é troca de lote · 3) *Non-return valve* e *spanner*.
