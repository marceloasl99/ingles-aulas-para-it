# Aula 039 — Alta disponibilidade, redundância, SD-WAN e conectividade resiliente de plantas remotas

*Fase 2 · Módulo 4 — Redes Corporativas, Industriais e Chão de Fábrica*

## 📌 Resumo da regra

Separe **redundância** (extras contra *SPOF*), **HA** (*failover* automático), **tolerância a falhas** (zero parada) e **DR**. Evite **falsa diversidade** (duas operadoras no mesmo duto). **SD-WAN** monitora *underlays* e desvia *brownouts* pelo *overlay*. Em OT, garanta **sobrevivência local**, *store-and-forward* no *historian* e testes reais (*failover drill*).

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| *HA, SD-WAN, underlay, overlay* | igual | igual |
| Circuito dedicado | *dedicated fiber* | *leased line* |
| Backup móvel | *cellular backup* | *mobile data backup* |
| Duto subterrâneo | *conduit / trench* | *duct* |
| Escavadeira | *backhoe* | *digger* |

## 💬 5 frases de ouro

1. **SD-WAN detects a brownout within sub-second thresholds and steers critical traffic onto a cleaner underlay.** — SD-WAN desvia *brownouts* em menos de um segundo.
2. **Two different carriers sharing one underground conduit provide zero real physical diversity.** — Duas operadoras no mesmo duto = zero diversidade física.
3. **Never run an active-active cluster above fifty percent load per node, or the survivor collapses during failover.** — *Active-active*: máximo 50% por nó para aguentar *failover*.
4. **Nothing on the local control loop should depend on the WAN to keep production running safely.** — Controle local nunca pode depender da WAN.
5. **An untested failover plan is merely an optimistic assumption; schedule a pulled-plug drill before go-live.** — *Failover* não testado é só suposição; teste antes.

## ⚠️ Alerta de portunglês

- ❌ Confundir *blackout* e *brownout* → ✅ *blackout* = queda; *brownout* = degradação com link *up*.
- ❌ Chamar dois links no mesmo duto de redundância → ✅ é *false path diversity*.

## ✍️ Mini-treino

1. Diferencie *underlay* e *overlay* no SD-WAN.
2. Por que *active-active* a 70% por nó falha?
3. Como se diz *conduit* e *dedicated fiber* no Reino Unido?

**Gabarito:** 1) Circuitos físicos vs. túneis IPsec virtuais · 2) Zero *headroom* quando um nó cai · 3) *Duct* e *leased line*.
