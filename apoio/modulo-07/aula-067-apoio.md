# Aula 067 — Lidando com requisitos ambíguos: fazendo perguntas de esclarecimento precisas em texto e áudio

*Fase 2 · Módulo 7 — Comunicação Técnica Escrita e Assíncrona*

## 📌 Resumo da regra

Evite *"send more details"*. Quantifique adjetivos vagos (*real time, secure*), teste fronteiras e falhas (*offline, write-back*), dê opções fechadas e feche com **suposição padrão + prazo**.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Capacidade | *resources / capacity* | *resource* (incontável) |
| Fase / lote | *phase / wave* | *tranche / phase* |
| Estimativa | *ballpark target* | *indicative target* |
| Imediatamente | *right away* | *straightaway* |
| Aumento de escopo | *scope creep* | igual |
| Dúvida ambígua | *gap / open question* | *grey area* |

## 💬 5 frases de ouro

1. **When you say real time, do we need sub-second updates, or would five-minute batches meet the need?** — Subsegundo ou lotes de cinco minutos?
2. **Can we confirm this feed is strictly unidirectional, with no write-back path into operational systems?** — Fluxo unidirecional, sem escrita em OT?
3. **Are we scoping this solely for the Midwest plant in phase one, with European sites deferred to next quarter?** — Fase um só Midwest; Europa depois?
4. **Unless we hear otherwise by Thursday, we will scope read-only access and five-minute batches.** — Salvo retorno até quinta: só leitura e cinco minutos.
5. **Before we commit resource, could we pin down whether legacy assets are out of scope for this tranche?** — Legados ficam fora desta fase?

## ⚠️ Alerta de portunglês

- ❌ *"Need more details"* → ✅ **opções concretas + impacto**.
- ❌ Aceitar *"real-time"* vago → ✅ **pedir latência e direção do fluxo**.

## ✍️ Mini-treino

1. Que pergunta fecha a ambiguidade de *"keep it secure"* em telemetria OT?
2. Complete a suposição padrão: *"_____ we hear otherwise by Friday..."*
3. Qual o equivalente britânico comum para *phase* e *resources* em projetos?

**Gabarito:** 1) Fluxo unidirecional ou MFA + gravação · 2) *Unless* · 3) *Tranche* e *resource*.
