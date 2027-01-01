# Aula 050 — Revisão prática do Módulo 5: Revisão de arquitetura de segurança IT/OT com times dos EUA e Reino Unido

*Fase 2 · Módulo 5 — Cibersegurança Industrial, Identidade e Defesa*

## 📌 Resumo da regra

Uma revisão executiva IT/OT integra o **Módulo 5**: **Zones & Conduits (62443)**, **inventário e monitoramento passivo**, **SRA/PAM (JIT)**, **IAM/SSO/MFA sem logins compartilhados**, **triagem KEV + compensating controls**, **IDMZ/mTLS** e **tabletop exercises**. Separe *hard go-live blockers* de *fast-follows* usando *conditional sign-off*.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Veto educado | *we cannot approve yet* | *slightly uncomfortable signing off* |
| Pacote final | *evidence package* | *evidence pack* |
| Artefato / programa | *artifact, program* | *artefact, programme* |
| Debrief | *hot wash* | *wash-up* |
| Verbo coletivo | *the team has scheduled* | *the team have scheduled* |
| Arquitetura base | *Zero Trust, Zones, mTLS* | igual |

## 💬 5 frases de ouro

1. **Let us separate hard go-live blockers from fast-follow improvements tracked ninety days post-launch.** — Separe bloqueadores de melhorias em noventa dias.
2. **Packet mirroring feeds our passive sensor to baseline east-west traffic without sending active probes to PLCs.** — Espelhamento mapeia tráfego sem sondar PLCs.
3. **Neither CVE appears in CISA KEV, so we apply compensating controls now and remediate at the turnaround.** — Sem KEV: mitigue agora, remedie na parada.
4. **We grant conditional sign-off pending three gates: individual logins, signed risk acceptance, and tabletop evidence.** — Dê aprovação condicional mediante três gates.
5. **I would be slightly uncomfortable signing off for full production until that shared login is sorted.** — Desconfortável em aprovar antes de resolver logins.

## ⚠️ Alerta de portunglês

- ❌ Apenas *rejected* → ✅ **conditional sign-off pending gates**.
- ❌ *slightly uncomfortable* como dúvida leve → ✅ **bloqueador firme**.

## ✍️ Mini-treino

1. *Go-live blocker* vs. *fast-follow*?
2. Três pilares protegendo nuvem/IIoT?
3. O que significa *put a bow on this review*?

**Gabarito:** 1) *Blocker* impede a entrada em produção; *fast-follow* pode concluir pós-lançamento com prazo · 2) Zones/Conduits, IDMZ *outbound-only*/mTLS, IAM sem contas compartilhadas, monitoramento passivo ou triagem KEV · 3) Encerrar a revisão com decisões claras.
