# Aula 040 — Revisão prática do Módulo 4: Chamado urgente por queda de comunicação em linha de produção

*Fase 2 · Módulo 4 — Redes Corporativas, Industriais e Chão de Fábrica*

## 📌 Resumo da regra

Em quedas de comunicação na produção, siga esta ordem: **confirmar segurança local** (CLPs vs. HMI congelada), **isolar o *blast radius***, validar **Camada 2** (*trunk, VLAN, STP, QoS*), checar **protocolos/firewall** (*OPC UA, Modbus, ACL*) e executar **rollback** para a última configuração válida, confirmando *backfill* do *historian*.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Parada não planejada | *unplanned downtime / unscheduled outage* | igual |
| Chão de fábrica | *plant floor / shop floor* | igual |
| Diagnóstico | *troubleshooting* | *fault-finding* |
| Fibra / priorização | *fiber / prioritization* | *fibre / prioritisation* |
| VLAN, trunk, STP | igual | igual |
| Freio educado | *Hold off on...* | *slightly reluctant to...* |

## 💬 5 frases de ouro

1. **The PLCs are still holding the cycle safely, yet the HMI screens are showing stale values.** — CLPs seguros, mas HMI congelada.
2. **Line Four is completely clean, which narrows this fault strictly to the Line Three conduit.** — Linha Quatro limpa; falha isolada no conduit da Três.
3. **Traffic on port forty-eight forty is hitting an explicit deny rule after an unapproved change.** — Porta 4840 bloqueada após mudança sem aprovação.
4. **Let's roll back to the last known-good configuration rather than editing firewall rules live.** — Reverta à configuração válida; não edite ao vivo.
5. **I am slightly reluctant to fail over the firewall whilst the shop floor is running at full tilt.** — Relutante em fazer failover em plena produção.

## ⚠️ Alerta de portunglês

- ❌ *The line is down* se só a tela congelou → ✅ **communication drop** com CLPs automáticos.
- ❌ Editar regra sob pressão → ✅ **roll back** após aprovação verbal.

## ✍️ Mini-treino

1. Qual a primeira pergunta antes de reiniciar switches?
2. Por que comparar Linha Três e Quatro?
3. O que significa *slightly reluctant* no Reino Unido?

**Gabarito:** 1) Se os CLPs seguem controlando com segurança · 2) Isola o *blast radius* · 3) Alerta firme contra mudança prematura.
