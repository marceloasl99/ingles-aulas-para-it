# Aula 056 — Planos de Resposta a Incidentes, backups imutáveis, DRP e tomada de decisão em cenário de ransomware

*Fase 2 · Módulo 6 — Troubleshooting, Operações e Gestão de Crises*

## 📌 Resumo da regra

Em crise de ransomware, não basta ter backup: exija **imutabilidade** (*object lock* / WORM), **validação** em *clean room* e **RPO/RTO**. Em OT, priorize *manual fallback* e envolva jurídico e seguro antes de decidir.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Decidir | *make a decision* | *take a decision* |
| Backups isolados | *isolated / air-gapped backups* | *ring-fenced copies* |
| Teste de DRP | *recovery drill* | *recovery rehearsal* |
| Alerta suave | *dangerous precedent* | *rather brave precedent* |
| Termos técnicos | *DRP, RPO, RTO, failover* | igual |
| Verbo coletivo | *the board has decided* | *the board take a decision* |

## 💬 5 frases de ouro

1. **Before we authorize any restore, we must verify the cryptographic hash of our immutable snapshots.** — Valide o hash dos snapshots antes de restaurar.
2. **Our cloud vault has object lock enabled, so those snapshots cannot be altered or purged.** — *Object lock* impede alterar ou apagar snapshots.
3. **I am holding off on restoring the historian until we scan for dormant persistence.** — Segurando a restauração até checar persistência.
4. **Best estimate puts us at a six-hour RTO if we rebuild from clean golden images.** — RTO de seis horas reconstruindo limpo.
5. **We are escalating to legal counsel and our cyber insurer before touching any external channel.** — Escalonando ao jurídico e segurador antes de responder.

## ⚠️ Alerta de portunglês

- ❌ *recover the backup back* → ✅ **restore from backup** ou **invoke the DRP**.
- ❌ *rather brave* como elogio → ✅ em inglês britânico indica **risco grave ou imprudência**.

## ✍️ Mini-treino

1. Diferença prática entre RPO e RTO?
2. Por que *object lock* sozinho não elimina o risco de persistência dormente?
3. Traduza executivamente: *hold off on restoring*.

**Gabarito:** 1) RPO = perda máxima de dados; RTO = tempo máximo parado · 2) O invasor pode já estar dentro do snapshot anterior · 3) Segurar/adiar a restauração.
