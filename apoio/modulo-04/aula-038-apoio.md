# Aula 038 — Hardening de ativos legados e gestão de mudanças em estações de engenharia (engineering workstations)

*Fase 2 · Módulo 4 — Redes Corporativas, Industriais e Chão de Fábrica*

## 📌 Resumo da regra

Sem *patch* possível em ativos legados, use **controles compensatórios**: isolamento por firewall, menos serviços (sem SMBv1/Telnet), *allowlisting*, bloqueio USB e **golden backups** *offline*. Na **EWS** (*engineering workstation*): zero *dual-homing*, mídia via *scanning kiosk* com hash SHA-256, acesso privilegiado temporário, revisão de *diff* e plano de *rollback*.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| *Hardening, allowlisting, EWS, CAB* | igual | igual |
| Plano de reversão | *rollback plan* | *back-out / rollback plan* |
| Roteador celular | *cellular hotspot* | *mobile hotspot* |
| *Authorized / minimization* | *authorized / minimization* | *authorised / minimisation* |
| Proteção dupla | *layered safeguards* | *belt and braces* |

## 💬 5 frases de ouro

1. **Because upgrading the HMI would void vendor certification, we are wrapping it in strict compensating controls.** — Sem upgrade possível, aplicamos controles compensatórios.
2. **Application allowlisting stops unapproved binaries cold without relying on daily cloud signature updates.** — *Allowlisting* bloqueia binários não aprovados *offline*.
3. **Dual-homing an engineering workstation onto a cellular hotspot bridges straight around our Industrial DMZ.** — *Dual-homing* em *hotspot* contorna a DMZ Industrial.
4. **Route every vendor firmware package through the scanning kiosk and verify its hash before touching an EWS.** — Firmware: quiosque de varredura e hash primeiro.
5. **No standing local admin accounts; contractors check out elevated access under an approved change request.** — Sem admin permanente; acesso só sob mudança aprovada.

## ⚠️ Alerta de portunglês

- ❌ Usar *"whitelisting"* → ✅ prefira ***allowlisting*** em relatórios atuais.
- ❌ Exigir *"just patch the Windows 7 HMI"* → ✅ cite o OEM e use controles compensatórios + *golden image*.

## ✍️ Mini-treino

1. Por que *dual-homing* em EWS é grave?
2. Qual fluxo substitui pendrive pessoal direto na EWS?
3. O que significa *"belt and braces"*?

**Gabarito:** 1) Contorna a DMZ Industrial · 2) *Scanning kiosk*, hash SHA-256 e pendrive criptografado gerenciado · 3) Controles redundantes combinados.
