# Aula 066 — Comentários de design review, configuração e revisão de código: rigor técnico com respeito

*Fase 2 · Módulo 7 — Comunicação Técnica Escrita e Assíncrona*

## 📌 Resumo da regra

Separe pessoa do artefato. Use etiquetas (**blocker, question, suggestion, nit**), explique o risco concreto e reconheça acertos. Em times britânicos, *understatement* educado costuma ser bloqueio real.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Comentário menor | *nit / nitpick* | *minor comment* |
| Impedimento | *blocker / must-fix* | *showstopper* |
| Bloqueio polido | *"violates baseline"* | *"slightly uneasy / might we"* |
| Aprovação curta | *LGTM* | *happy with this* |
| PR / *sign-off* | *pull request / sign-off* | igual |

## 💬 5 frases de ouro

1. **My concern is that this rule bypasses our least-privilege baseline. Could we restrict it to explicit ports?** — Fura o mínimo privilégio; restringimos a portas explícitas?
2. **Question: what happens if the historian fails to respond during a shift change?** — O que ocorre se o *historian* travar na troca de turno?
3. **Suggestion: consider adding units to this variable so future operators do not misread the threshold.** — Sugiro incluir unidades para evitar leitura errada.
4. **Good call splitting production and staging into separate inventories. That keeps the diff easy to audit.** — Ótimo separar produção e *staging*; facilita auditar.
5. **I am a touch concerned about leaving a wildcard rule here. Might we tighten that before sign-off?** — Regra aberta preocupa; podemos apertá-la antes da aprovação?

## ⚠️ Alerta de portunglês

- ❌ Ordem seca (*"You forgot timeout"*) → ✅ **risco + pergunta** (*"What happens if...?"*).
- ❌ Ler *slightly uneasy* como dica opcional → ✅ **tratar como *blocker***.

## ✍️ Mini-treino

1. Transforme *"You forgot the timeout"* em pergunta técnica respeitosa.
2. Qual prefixo evita travar a entrega por ajuste de estilo?
3. O que Oliver quer dizer com *"Might we lock that down before sign-off?"*?

**Gabarito:** 1) *"Question: what happens if the service hangs?"* · 2) *Nit / suggestion* · 3) Bloqueio educado.
