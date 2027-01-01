# Aula 044 — Acesso Remoto Seguro (SRA) e PAM: controlando fornecedores externos sem travar a manutenção

*Fase 2 · Módulo 5 — Cibersegurança Industrial, Identidade e Defesa*

## 📌 Resumo da regra

VPNs abertas *24/7* expõem CLPs. A arquitetura madura une **SRA** e **PAM**: **jump host** na IDMZ (sem rota direta), acesso **just-in-time** ligado a chamado, **aprovação e kill switch** da operação, **cofre com rotação de senha**, **gravação de sessão** e **staging kiosk** para firmware.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Fornecedor | *vendor / contractor* | *supplier / OEM engineer* |
| Defesa / autorização | *defense / authorization* | *defence / authorisation* |
| Centralizado | *centralized* | *centralised* |
| Janela / férias | *schedule / vacation* | *maintenance slot / holiday* |
| Jump host / PAM / JIT | igual | igual |
| Recusa polida | *off the table* | *less than ideal* |

## 💬 5 frases de ouro

1. **External vendors never route straight to controllers; every session terminates on a hardened jump host.** — Nenhuma rota direta ao CLP; tudo termina no jump host.
2. **Access opens strictly against an approved maintenance ticket and expires automatically when the window closes.** — Abre só com chamado aprovado e expira ao fim.
3. **Plant operations holds final authority and retains a one-click kill switch to terminate any active session.** — Operação autoriza e mantém kill switch de um clique.
4. **PAM vaults and injects credentials transparently, then rotates each password automatically after session teardown.** — PAM injeta sem expor e rotaciona após encerrar.
5. **Permanent standing access feels rather indefensible from an audit standpoint, so we ought to phase it out straight away.** — Acesso permanente é indefensável; elimine já.

## ⚠️ Alerta de portunglês

- ❌ Pedir *free access* em crise → ✅ **break-glass workflow** (temporário e alertado ao SOC).
- ❌ Tratar segurança como bloqueio → ✅ **fast, auditable, revocable access**.

## ✍️ Mini-treino

1. Como o PAM elimina senhas compartilhadas?
2. Qual o papel do *kill switch*?
3. Para que serve o *staging kiosk*?

**Gabarito:** 1) Cofre, injeção transparente e rotação automática · 2) Permite à operação cortar a sessão na hora · 3) Varre firmware evitando malware de laptops externos.
