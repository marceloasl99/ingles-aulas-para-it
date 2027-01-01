# Aula 087 — Conduzindo architecture reviews sem ego: alinhando engenheiros seniores com opiniões fortes

*Fase 3 · Módulo 9 — Negociação, Cultura Global e Liderança Técnica*

## 📌 Resumo da regra

Em *architecture reviews* tensos, tire o foco das pessoas e ancore em **restrições não negociáveis**, **modos de falha** e **reversibilidade** (*two-way* vs. *one-way door*). Peça que cada lado resuma o risco do outro (*steel-man*), estacione desvios (*rabbit holes*) e feche no **ADR** com *disagree and commit*.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Objeção | *I disagree with that design* | *a touch uneasy about...* |
| Desvio | *rabbit hole* | *tangent / side issue* |
| Coletivo *team* | singular (*is*) | plural comum (*are*) |
| Compromisso | *disagree and commit* | igual |
| Registro | *ADR / golden image* | igual |

## 💬 5 frases de ouro

1. **Before we debate implementations, let's align on the non-negotiable constraints: uptime, recovery time, and long-term support load.** — Alinhemos restrições antes da solução: disponibilidade, recuperação e suporte.
2. **Let's treat the schema as a two-way door and spend our energy locking down the unidirectional conduit.** — Trate o esquema como reversível e foque no conduíte unidirecional.
3. **Hold on, let's bring the temperature down and focus on the architecture, not the phrasing.** — Baixemos a temperatura: foco na arquitetura, não no tom.
4. **Before we pick a side, can you summarize the core risk the other team is trying to eliminate?** — Antes de decidir, resuma o risco central do outro time.
5. **I see the appeal of centralising everything, though I remain a touch uneasy about how gracefully it degrades offline.** — Entendo centralizar, mas sigo receoso com a degradação offline.

## ⚠️ Alerta de portunglês

- ❌ Atacar a pessoa (*your idea ignores reality*) → ✅ **apontar a restrição** (*degrades offline*).
- ❌ Deixar divergência solta → ✅ **registrar no ADR** e pedir *disagree and commit*.

## ✍️ Mini-treino

1. O que é uma decisão *two-way door*?
2. Como encerrar um *rabbit hole* com respeito?
3. Como EUA e Reino Unido usam *team*?

**Gabarito:** 1) reversível com baixo custo · 2) estacionar (*park it*) e voltar ao risco central · 3) EUA singular; Reino Unido aceita plural.
