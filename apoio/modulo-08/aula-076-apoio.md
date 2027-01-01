# Aula 076 — Threat modeling de sistemas com IA: prompt injection, envenenamento de dados e vazamento de contexto

*Fase 3 · Módulo 8 — IA na Indústria, Governança e Risco*

## 📌 Resumo da regra

Em IA, instruções e dados não confiáveis usam o mesmo canal. Mapeie fronteiras de confiança (OWASP LLM / MITRE ATLAS): **indirect prompt injection**, **data poisoning** em RAG, **context leakage** e **excessive agency**.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Termos de ataque | *prompt injection, data poisoning* | igual |
| Grafia | *defense, sanitize* | *defence, sanitise* |
| Isolar contexto | *isolate / scope* | *ring-fence* |
| Recusa polida | *won't stop injection* | *somewhat optimistic* |
| Coletivo | *my team is* | *my team are* |

## 💬 5 frases de ouro

1. **Any untrusted document retrieved at runtime becomes an indirect prompt injection vector once it enters the model context.** — Todo documento não confiável buscado em runtime vira vetor de injeção indireta.
2. **We treat retrieved text strictly as untrusted data and enforce tool-level authorization outside the model itself.** — Tratamos texto buscado como dado não confiável e autorizamos ferramentas fora do modelo.
3. **Every document ingested into the vector store requires signed provenance and an integrity check before indexing.** — Todo documento no índice exige origem assinada e checagem de integridade.
4. **Without access controls applied prior to retrieval, the assistant can leak restricted telemetry across tenants.** — Sem controle pré-busca, o assistente vaza telemetria entre tenants.
5. **Relying solely on a system prompt for defence strikes me as somewhat optimistic against indirect injection.** — Confiar só no prompt de sistema para defesa soa otimista demais.

## ⚠️ Alerta de portunglês

- ❌ *trust border* → ✅ **trust boundary** (termo técnico padrão).
- ❌ *filter after the answer* → ✅ **enforce access controls prior to retrieval**.

## ✍️ Mini-treino

1. Diferencie *direct* de *indirect prompt injection*.
2. Por que filtrar após a resposta falha?
3. O que amplifica o impacto de uma injeção?

**Gabarito:** 1) Direta vem do chat; indireta vem em PDF/ticket · 2) Dado restrito já entrou no contexto · 3) *Excessive agency* (permissões de ação).