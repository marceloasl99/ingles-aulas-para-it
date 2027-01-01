# Aula 037 — Protocolos industriais (Modbus, OPC UA, PROFINET, EtherNet/IP) e o trade-off entre disponibilidade e segurança

*Fase 2 · Módulo 4 — Redes Corporativas, Industriais e Chão de Fábrica*

## 📌 Resumo da regra

Em OT, a tríade vira **AIC** (*availability, integrity, confidentiality*): *latency/jitter* e varreduras ativas podem derrubar PLCs. **Modbus TCP** (502): texto claro, sem autenticação nativa. **OPC UA** (4840): suporta certificados X.509 e criptografia quando configurado. **PROFINET RT**: Camada 2 determinística. **EtherNet/IP**: encapsula CIP sobre TCP 44818 e UDP 2222.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Protocolos, *latency, jitter, trade-off* | igual | igual |
| Autorização / priorizar | *authorization / prioritize* | *authorisation / prioritise* |
| Comportamento / catálogo | *behavior / catalog* | *behaviour / catalogue* |
| Alerta educado de risco | *too risky to run live* | *rather brave whilst running* |
| Avaliação positiva | *good catch / all set* | *spot-on / sorted* |

## 💬 5 frases de ouro

1. **Classic Modbus TCP sends everything in plaintext with zero native authentication or encryption.** — Modbus TCP trafega em claro sem autenticação.
2. **OPC UA lets us enforce certificate-based authentication without punching wide dynamic port ranges through the firewall.** — OPC UA permite certificados sem faixas amplas de portas.
3. **Cyclic PROFINET traffic bypasses the normal TCP IP stack for speed and low jitter.** — PROFINET cíclico evita TCP/IP para baixo jitter.
4. **Introducing unexpected latency can trip the PLC watchdog faster than a manual stop.** — Latência inesperada dispara rápido o watchdog do PLC.
5. **We rely on passive monitoring and segmented firewalls instead of probing live production subnets.** — Usamos monitoramento passivo em vez de sondar produção.

## ⚠️ Alerta de portunglês

- ❌ Confundir *safety* e *security* → ✅ **safety** = física; **security** = cibernética.
- ❌ *IP* em EtherNet/IP = *Internet Protocol* → ✅ é **Industrial Protocol**.

## ✍️ Mini-treino

1. Qual protocolo usa porta 502 em texto claro?
2. Por que evitar *active scanning* em PLCs vivos?
3. O que significa *"rather brave"* no UK?

**Gabarito:** 1) Modbus TCP · 2) Pode travar pilhas TCP embarcadas e parar a linha · 3) Arriscado demais; evite agora.
