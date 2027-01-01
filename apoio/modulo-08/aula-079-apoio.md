# Aula 079 — Comunicando incerteza estatística, viés e alucinações de IA para líderes de negócio

*Fase 3 · Módulo 8 — IA na Indústria, Governança e Risco*

## 📌 Resumo da regra

IA é **probabilística**. Troque garantias fixas por **faixas calibradas**, precifique **falsos positivos vs. falsos negativos**, explicite **viés de amostragem** e combine LLMs com **grounding, citações e abstenção** (*abstention*).

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Métricas | *false positive, recall, bias* | igual |
| Grafia | *skeptical, generalization* | *sceptical, generalisation* |
| Exagerar | *oversell* | *over-egg* |
| Ressalva | *lead with caveats* | *add a health warning* |
| Estimativa | *ballpark range* | *rough order of magnitude* |

## 💬 5 frases de ouro

1. **Raising the threshold cuts false alarms, yet it raises the risk of missing a genuine equipment failure.** — Subir o limiar reduz alarmes falsos, mas arrisca perder falha real.
2. **Because training logs came mainly from our oldest line, the model carries sampling bias on newer equipment.** — Logs da linha antiga geram viés de amostragem nas novas.
3. **Generative models optimize for fluency, not truth, so they can fabricate plausible citations unless firmly grounded.** — Modelos generativos otimizam fluência, não verdade, e fabricam citações sem base.
4. **We measure how reliably the system abstains and escalates whenever confidence falls below threshold.** — Medimos quão bem o sistema se abstém e escala sob baixa confiança.
5. **We must not over-egg what the pilot proves; treat that figure as a rough order of magnitude only.** — Não exagere o piloto; trate o número como ordem de grandeza.

## ⚠️ Alerta de portunglês

- ❌ *the AI got confused* → ✅ **hallucination / ungrounded fabrication**.
- ❌ *bias* solto → ✅ **sampling bias / historical bias**.

## ✍️ Mini-treino

1. Traduza *false positive* vs. *false negative* para planta.
2. Por que *abstention* protege a operação?
3. O que significa *over-egg*?

**Gabarito:** 1) Inspeção perdida vs. parada não planejada · 2) Evita inventar fatos sem evidência · 3) Exagerar ou superestimar.