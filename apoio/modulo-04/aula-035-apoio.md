# Aula 035 — Descrevendo diagramas e topologias de rede verbalmente durante compartilhamento de tela

*Fase 2 · Módulo 4 — Redes Corporativas, Industriais e Chão de Fábrica*

## 📌 Resumo da regra

Em compartilhamento de tela, não dependa do cursor (*"this box talks to that box"*). Siga três passos: **oriente o canvas** (direção, cores e legendas); vá do **macro ao micro** com nomes exatos e verbos direcionais (*traverse, terminate, upstream, downstream, hairpin*); **cheque alinhamento** sem condescendência.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| *Upstream, downstream, failover, hairpin* | igual | igual |
| Guiar na tela | *walk you through* | *talk / walk you through* |
| Colorido / esmaecido | *color-coded / grayed out* | *colour-coded / greyed out* |
| Linha tracejada | *dashed line* | *pecked / broken line* |
| Pausa no zoom | *hang on while I zoom* | *bear with me whilst* |

## 💬 5 frases de ouro

1. **This diagram reads bottom to top, with active fiber links in solid blue and standby failover paths in dashed gray.** — Direção e legenda claras desde o início.
2. **Let me give you the thirty-thousand-foot view first, then drill down into the right-hand branch.** — Do macro ao detalhe no ramo direito.
3. **Traffic enters at the WAN edge, traverses the boundary firewall pair, and terminates inside the Industrial DMZ.** — Caminho WAN → firewall → DMZ Industrial.
4. **Inter-VLAN traffic currently hairpins through the corporate core, which explains the latency spike.** — Tráfego inter-VLAN dá volta pelo *core* remoto.
5. **Before I drill into the conduit rules, does that perimeter flow line up with what you have on site?** — Checagem executiva de alinhamento.

## ⚠️ Alerta de portunglês

- ❌ Dizer *"this box goes up there"* → ✅ **nomeie o nó** (*"upstream of the PLC ring"*).
- ❌ Perguntar *"do you understand?"* → ✅ *"does that flow line up with your site?"*

## ✍️ Mini-treino

1. O que significa *"hairpins through the corporate core"*?
2. Como pedir para voltar uma etapa no diagrama?
3. O que é *"pecked line"* no Reino Unido?

**Gabarito:** 1) Sai e volta pelo *core* remoto sem necessidade · 2) *"Could you back up one hop?"* · 3) Linha tracejada (*dashed line*).
