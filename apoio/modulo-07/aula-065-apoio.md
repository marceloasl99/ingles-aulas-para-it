# Aula 065 — Escrevendo Change Requests e runbooks inequívocos: pré-condições, rollback plan e critérios de sucesso

*Fase 2 · Módulo 7 — Comunicação Técnica Escrita e Assíncrona*

## 📌 Resumo da regra

Em *Change Requests* e *runbooks*, ambiguidade para a planta. Cinco pilares: **escopo e janela exatos**, **pré-condições binárias** (backup, acesso fora de banda, papel necessário), **passos com verbo único e saída esperada**, **gatilho duplo de *rollback*** (limiar + horário-limite) e **critérios numéricos de sucesso**.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| CR / CAB / janela | igual | igual |
| Reversão | *rollback plan* | *rollback / backout plan* |
| Parada | *outage / planned downtime* | igual |
| Ortografia | *authorization* | *authorisation* |
| Liberar | *green-light* | *give the go-ahead* |
| Abortar | *abort and roll back* | *stand down and revert* |

## 💬 5 frases de ouro

1. **Export running configurations from both firewalls and verify that checksums match before starting.** — Exporte as configs e valide checksums antes de começar.
2. **Apply ACL policy version twelve. Expected output: rule count increases by six, and console remains up.** — Aplique ACL doze; esperado: mais seis regras e console ativo.
3. **Initiate rollback immediately if PLC polling latency exceeds fifty milliseconds for two consecutive minutes.** — Reverta se a latência do PLC passar de cinquenta ms.
4. **Abort and revert at two thirty am Central if post-change validation is not green.** — Aborte às duas e meia Central se a validação falhar.
5. **Proceed only once the plant lead gives the go-ahead; otherwise, stand down and restore the snapshot.** — Siga só com aval da planta; senão, cancele e restaure.

## ⚠️ Alerta de portunglês

- ❌ *"Restart it and check if ok"* → ✅ **nomeie ativo e métrica esperada**.
- ❌ *"Revert if needed"* → ✅ **gatilho técnico + horário-limite**.

## ✍️ Mini-treino

1. Quais dois gatilhos acionam um *rollback*?
2. Por que testar console fora de banda antes?
3. Diferença entre *standard* e *normal change* no CAB?

**Gabarito:** 1) Limiar técnico + horário-limite · 2) Evitar perda de gerência se cair SSH · 3) *Standard* é pré-aprovada; *normal* passa pelo CAB.
