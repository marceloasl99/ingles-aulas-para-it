# Aula 046 — Identidade e Acesso (IAM, SSO, MFA, SAML, OIDC): eliminando contas compartilhadas na planta

*Fase 2 · Módulo 5 — Cibersegurança Industrial, Identidade e Defesa*

## 📌 Resumo da regra

Contas compartilhadas em HMIs e SCADA destroem **atribuição** e **não repúdio**. Combine **IAM** (*joiner-mover-leaver*, *RBAC/ABAC*, *least privilege*), **SSO** (**SAML** legado; **OAuth 2** autorização delegada; **OIDC** identidade moderna), **MFA resistente a phishing** (FIDO2/smart cards) e contas *break-glass* em cofre com alerta imediato ao SOC.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Chão de fábrica | *plant floor / shop floor* | *shop floor* |
| Férias (revogação) | *vacation / PTO* | *holiday* |
| Grafia técnica | *authorization, standardize* | *authorisation, standardise* |
| Duas semanas | *two weeks* | *fortnight* |
| Siglas (IAM/SSO/MFA) | igual | igual |
| Alerta suave | *quite risky / exposed* | *rather exposed* |

## 💬 5 frases de ouro

1. **Shared credentials destroy attribution and non-repudiation during an incident.** — Credenciais compartilhadas destroem atribuição e não repúdio.
2. **SAML handles enterprise single sign-on, while OIDC layers identity on top of OAuth two.** — SAML faz SSO; OIDC adiciona identidade ao OAuth 2.
3. **We should prioritize phishing-resistant MFA such as hardware security keys to prevent prompt bombing.** — Priorize MFA resistente a phishing contra *prompt bombing*.
4. **Operators tap their facility badge for fast user switching, keeping changeover under two seconds.** — Crachás permitem troca rápida de turno em HMIs.
5. **Checking out the vaulted break-glass account fires an immediate alert to the SOC.** — Uso de *break-glass* alerta imediatamente o SOC.

## ⚠️ Alerta de portunglês

- ❌ *OAuth two authenticates* → ✅ **OAuth 2 authorizes**; **OIDC/SAML** autenticam.
- ❌ *make login* → ✅ **log in** (verbo em duas palavras).

## ✍️ Mini-treino

1. APIs modernas usam SAML ou OIDC?
2. Como mitigar *MFA fatigue*?
3. Solução prática de login para HMIs?

**Gabarito:** 1) OIDC (sobre OAuth 2) · 2) Excesso de *push prompts*; use chaves físicas FIDO2 ou certificados combinados a credencial do usuário · 3) Troca rápida por crachá (*badge switching*) com PIN local.
