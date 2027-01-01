# Aula 045 — Arquitetura Zero Trust adaptada para convergência IT/OT e restrições industriais

*Fase 2 · Módulo 5 — Cibersegurança Industrial, Identidade e Defesa*

## 📌 Resumo da regra

Princípios de **Zero Trust** (*verify explicitly, least privilege, assume breach*) cabem em OT, mas **lift-and-shift** de TI falha por quatro limites: **latência determinística**, legado **brownfield**, **sobrevivência offline sem WAN** e **segurança física governando a revogação**. Aplique na fronteira dos *conduits* (*wrapper*), com PDPs locais e fases.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Defesa / priorizado | *defense / prioritized* | *defence / prioritised* |
| Padronizado / modelado | *standardized / modeled* | *standardised / modelled* |
| Catálogo / fábrica | *catalog / plant floor* | *catalogue / shop floor* |
| Zero Trust / brownfield | igual | igual |
| Prazo irreal | *will fail* | *rather ambitious* |

## 💬 5 frases de ouro

1. **We are not asking for an exemption from Zero Trust; we are proposing an OT-native architecture.** — Não pedimos exceção; propomos Zero Trust nativo para OT.
2. **Rather than installing agents on legacy controllers, we enforce Zero Trust at the conduit boundary.** — Sem agentes em legado; aplicação na fronteira do conduit.
3. **Policy enforcement points must remain on-premises so production keeps running safely if the WAN drops.** — PEPs locais mantêm a planta segura sem WAN.
4. **For brownfield hardware, we verify behavior continuously on the wire through passive monitoring and proxies.** — Em legado, verificamos na rede com monitoramento passivo.
5. **Physical safety governs automatic revocation, so expired tokens must not abruptly sever active production loops mid-batch.** — Segurança física governa a revogação; token expirado não deve cortar loop ativo.

## ⚠️ Alerta de portunglês

- ❌ Explicar *Zero Trust* como desconfiança pessoal → ✅ **explicit verification** técnica.
- ❌ Recusar a diretoria (*we can't*) → ✅ **OT-native phased roadmap**.

## ✍️ Mini-treino

1. Por que o PDP não pode depender só da nuvem?
2. O que é *verify on the wire*?
3. Qual a ordem do roadmap em três fases?

**Gabarito:** 1) Sobrevivência local se a WAN cair · 2) Verificar comportamento na rede via monitoramento passivo e proxies · 3) Norte-sul, leste-oeste e certificados em *greenfield*.
