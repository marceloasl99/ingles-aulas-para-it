# Aula 031 — Roteamento corporativo em inglês: BGP, OSPF, prefixos, failover e peering explicados com clareza

*Fase 2 · Módulo 4 — Redes Corporativas, Industriais e Chão de Fábrica*

## 📌 Resumo da regra

Em reuniões de roteamento, separe plano de controle e tráfego: diga se um prefixo é *advertised*, *withdrawn* ou *preferred*. Explicite *inbound* vs. *outbound*; lembre que *longest prefix match* vence *AS path prepending*; ligue *failover* a BFD e *hold timers*.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| BGP, OSPF, peering, failover | igual | igual |
| Pronúncia de *route / router* | *rowt / row-ter* | *root / roo-ter* |
| *Data center / fiber* | *data center, fiber* | *data centre, fibre* |
| Verbos em *-ize* | *stabilized, summarize* | *stabilised, summarise* |
| Alerta suave de risco | *let's hold off until...* | *feels a touch optimistic* |

## 💬 5 frases de ouro

1. **Longest prefix match trumped AS path prepending every time.** — Prefixo mais específico sempre vence *prepending*.
2. **We raised local preference for outbound traffic and prepended our AS path to discourage inbound traffic.** — *Local pref* na saída; *prepending* desencoraja entrada.
3. **With BFD enabled, we detect a silent upstream failure in milliseconds instead of waiting out the hold timer.** — BFD detecta falha silenciosa em ms sem esperar *hold timer*.
4. **The adjacency over the new tunnel got stuck in exstart because of an MTU mismatch.** — Adjacência travou em *exstart* por MTU.
5. **Mutual redistribution without strict tagging creates a real risk of routing loops and suboptimal paths.** — Redistribuição mútua sem *tags* gera *loops* e rotas ruins.

## ⚠️ Alerta de portunglês

- ❌ Dizer *"prepending guarantees inbound routing"* → ✅ **use *discourage / influence***: o provedor remoto pode sobrescrever com *local preference*.
- ❌ *"The link fell"* (tradução literal de "caiu") → ✅ ***the circuit flapped* ou *dropped***: preciso para engenheiros de rede.

## ✍️ Mini-treino

1. Qual verbo indica remover um prefixo anunciado no BGP?
2. Por que *AS path prepending* falhou contra um `/24` mais específico?
3. Em inglês britânico, como se escreve *data center* e *fiber*?

**Gabarito:** 1) *withdraw* · 2) Porque *longest prefix match* sempre prevalece · 3) *data centre* e *fibre*.
