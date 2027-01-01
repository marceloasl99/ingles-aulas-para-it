# Aula 047 — Gestão de vulnerabilidades em OT: compensating controls e priorização baseada em risco real

*Fase 2 · Módulo 5 — Cibersegurança Industrial, Identidade e Defesa*

## 📌 Resumo da regra

Em OT, escore **CVSS bruto** e *active scanning* agressivo geram risco operacional. Priorize pela combinação de **CVSS + exploração ativa (CISA KEV/EPSS) + alcançabilidade + criticidade de segurança**. Sem patch viável, aplique **compensating controls** (segmentação, ACLs, *allowlisting*, *virtual patching*, trava física no PLC) e exceção formal com prazo até a próxima parada.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Parada programada | *turnaround / scheduled outage* | *planned shutdown / maintenance window* |
| Grafia | *prioritize, catalog* | *prioritise, catalogue* |
| Fim do expediente | *end of day (EOD)* | *close of play* |
| Controles/exceções | *compensating controls* | igual |
| *Application control* | *allowlisting* | igual |
| Pressão diplomática | *hard to justify* | *rather difficult to defend to the insurers* |

## 💬 5 frases de ouro

1. **Raw CVSS severity alone does not drive our remediation queue; we prioritize by active exploitation and reachability.** — Priorize por exploração ativa e alcance, não só CVSS.
2. **We rely on passive inventory and SBOM matching instead of aggressive active scanning on production networks.** — Use inventário passivo e SBOM em produção.
3. **When we cannot patch immediately, we deploy compensating controls until the next scheduled turnaround.** — Aplique controles compensatórios até a próxima parada.
4. **We have mitigated the immediate exposure through segmentation, and full remediation is scheduled for the turnaround.** — Exposição mitigada; remediação fica para a parada.
5. **Any residual risk requires a time-bound exception signed off by both the asset owner and plant leadership.** — Risco residual exige exceção assinada com prazo.

## ⚠️ Alerta de portunglês

- ❌ *remediated with firewall rule* → ✅ **mitigated the exposure**.
- ❌ *whitelisting* → ✅ **allowlisting**.

## ✍️ Mini-treino

1. Diferencie *mitigate* e *remediate*.
2. Cite três *compensating controls* em OT.
3. Traduza *outside our risk appetite*.

**Gabarito:** 1) *Mitigate* reduz exposição/impacto; *remediate* corrige a causa raiz · 2) Segmentação/ACLs, *allowlisting*, *virtual patching* ou chave física em RUN · 3) Estar fora da nossa tolerância (apetite) a risco.
