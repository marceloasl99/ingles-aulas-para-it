# Aula 034 — Modelo Purdue e microsegmentação: defendendo os Níveis zero a cinco e a DMZ Industrial

*Fase 2 · Módulo 4 — Redes Corporativas, Industriais e Chão de Fábrica*

## 📌 Resumo da regra

O **Modelo Purdue** separa camadas verticais (*north-south*): Níveis 0 (físico), 1 (PLCs/SIS), 2 (HMI/SCADA), 3 (MES/*historian*), **3.5 (DMZ Industrial)**, 4 (TI) e 5 (externo/nuvem). Regra: nenhuma sessão direta cruza 4/5 para 0–3 sem *broker*. A **microsegmentação** isola o tráfego *east-west* entre células para conter o *blast radius*.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Purdue, IDMZ, microsegmentação | igual | igual |
| *Demilitarized / defense* | *demilitarized / defense* | *demilitarised / defence* |
| Isolar célula | *isolate / segment* | *ring-fence / segregate* |
| Rede plana | *way too flat* | *a touch too flat* |
| Recusa direta | *hard no* | *a non-starter* |

## 💬 5 frases de ouro

1. **No network session from Level four or Level five should ever terminate directly inside Levels zero through three.** — Sem sessões diretas de 4/5 para 0–3.
2. **Purdue governs north-south traffic, while microsegmentation restricts east-west movement between production cells.** — Purdue: *north-south*; microsegmentação: *east-west*.
3. **Microsegmenting each cell behind dedicated firewall policies contains the blast radius to one line.** — Microsegmentar células contém o impacto em uma linha.
4. **On a flat Level two VLAN, a single infected laptop can pivot laterally across the entire plant floor.** — VLAN plana facilita movimento lateral total.
5. **For our highest-consequence furnace line, we pair the Industrial DMZ with a unidirectional data diode.** — Linha crítica: DMZ + diodo unidirecional.

## ⚠️ Alerta de portunglês

- ❌ *"Close the factory network"* → ✅ ***ring-fence / microsegment each cell***.
- ❌ Tratar *Purdue* como proibição de nuvem → ✅ integre via *broker* no Nível 3.5.

## ✍️ Mini-treino

1. Qual camada atua como *buffer* entre TI e OT?
2. Qual tráfego a microsegmentação isola?
3. O que significa *"a touch too flat"* no Reino Unido?

**Gabarito:** 1) Nível 3.5 (DMZ Industrial) · 2) *East-west* (lateral) · 3) Rede plana demais, alto risco.
