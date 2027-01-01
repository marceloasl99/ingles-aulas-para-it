# Aula 048 — Segurança em Cloud, ambientes híbridos e IIoT: conectando a fábrica à nuvem com segurança

*Fase 2 · Módulo 5 — Cibersegurança Industrial, Identidade e Defesa*

## 📌 Resumo da regra

Nunca conecte um PLC direto à internet. A telemetria IIoT sobe por um **edge gateway** na **IDMZ** (Purdue 3.5), em conexões **outbound-only** (**MQTT/OPC UA** sobre **mTLS**) ou *data diode*. Na nuvem, o **shared responsibility model** exige *private endpoints*, *IAM roles* efêmeras, criptografia com *KMS* e *CSPM* contra *configuration drift*.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Rede móvel (dongle) | *cellular network / gateway* | *mobile network / dongle* |
| Centro de dados | *data center* | *data centre* |
| Grafia | *defense, analyze* | *defence, analyse* |
| *Cloud / IIoT* | *data diode, drift, queue* | igual |
| Crítica diplomática | *too risky to approve* | *a touch adventurous* |

## 💬 5 frases de ouro

1. **A PLC should never hold a direct route to the public internet; route telemetry through the Industrial DMZ.** — Nunca roteie um PLC direto à internet.
2. **Field telemetry streams outbound-only over MQTT with mutual TLS certificate authentication.** — Telemetria sai via MQTT com mTLS.
3. **The cloud provider secures the physical infrastructure; we own identity, encryption, and workload configuration.** — Nuvem protege hardware; nós cuidamos de IAM e config.
4. **We enforce private endpoints, short-lived IAM roles, and automated configuration drift detection.** — Use endpoints privados, papéis efêmeros e *drift checks*.
5. **Routing telemetry through the DMZ preserves predictive analytics while closing the back door completely.** — DMZ habilita analytics fechando portas dos fundos.

## ⚠️ Alerta de portunglês

- ❌ *cloud secures all my data* → ✅ **shared responsibility** (IAM/config são nossos).
- ❌ *read-only means safe* → ✅ túneis sem monitoramento seguem perigosos.

## ✍️ Mini-treino

1. Diferença entre *mTLS* e *HTTPS*?
2. Risco do *shadow IIoT* celular?
3. Cite dois controles na nuvem.

**Gabarito:** 1) *mTLS* autentica cliente e servidor via certificados X.509 · 2) Contornam a IDMZ e o monitoramento passivo · 3) *Private endpoints*, *IAM roles* efêmeras, *KMS*, *CSPM* ou *rate limiting*.
