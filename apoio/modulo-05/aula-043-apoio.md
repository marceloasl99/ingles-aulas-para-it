# Aula 043 — Monitoramento passivo de tráfego OT, packet mirroring, baseline comportamental e triagem de anomalias

*Fase 2 · Módulo 5 — Cibersegurança Industrial, Identidade e Defesa*

## 📌 Resumo da regra

O monitoramento passivo coleta cópias do tráfego **fora de banda**, sem injetar pacotes na planta. **SPAN port** não exige hardware extra, mas pode perder quadros sob pico de CPU; **hardware TAP** entrega cópia *full-duplex* dedicada sem carga no switch. O **baseline** aprende o padrão normal (*read* vs. *write*) para a **triagem** separar ruído, violação de política e ameaça real.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| SPAN port / TAP / mirroring | igual | igual |
| Analisar / comportamental | *analyze / behavioral* | *analyse / behavioural* |
| Zona cinzenta | *gray area* | *grey area* |
| Alertas ruidosos | *noisy alerts / chatter* | *spurious alerts* |
| Imediatamente | *right away* | *straight away* |

## 💬 5 frases de ouro

1. **SPAN ports are fine for opportunistic visibility, yet critical conduits warrant a properly sized hardware TAP.** — Conduits críticos exigem TAP físico dimensionado em vez de SPAN.
2. **Our baseline expects read-only polling every two seconds, so unexpected write commands stand out immediately.** — Baseline espera leituras; escritas saltam imediatamente.
3. **An anomaly is not automatically an attack; we verify operational context with plant engineering first.** — Anomalia não é ataque; valide contexto primeiro.
4. **Let's suppress expected maintenance chatter without weakening detection on high-risk write commands.** — Silencie ruído sem cegar escritas críticas.
5. **Rather than dismissing this as a false positive, let's log it as a high-priority policy violation.** — Registre laptops não autorizados como violação, não falso positivo.

## ⚠️ Alerta de portunglês

- ❌ Chamar toda anomalia de *attack* → ✅ use **anomaly** até validar contexto.
- ❌ Laptop não autorizado = *false positive* → ✅ **policy violation**.

## ✍️ Mini-treino

1. Vantagem do *hardware TAP* sobre *SPAN*?
2. Por que *baseline* funciona bem em OT?
3. Diferencie *false positive* de *policy violation*.

**Gabarito:** 1) Cópia *full-duplex* sem carga na CPU do switch e com perda mínima de pacotes · 2) Tráfego OT é previsível e repetitivo (*polling* e horários fixos) · 3) Ruído esperado vs. acesso não autorizado mesmo sem malware.
