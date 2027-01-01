# Revisão editorial — Módulo 08 (aulas 071–080)

## aula-076 — correções técnicas
- linhas ~13, ~37, ~41: confusão entre **data poisoning** (adulteração persistente
  de dados/modelos) e **prompt injection** (instruções maliciosas em conteúdo
  recuperado) — categorias distintas na OWASP → separadas; "isolar documentos"
  reduz propagação, mas não "previne" sozinho essas ameaias.

## aula-077 — 1 correção
- linha ~115: "fail open to manual operating procedures" — uso incorreto de
  *fail open* (que pode significar permitir acesso na falha) → *fail safely* /
  *degrade gracefully*, coerente com o conceito de *graceful degradation* usado
  no restante da aula.

## aula-078 — correções regulatórias
- linhas ~35–37, ~87: "human review" apresentado como exigência da LGPD —
  incorreto. O Art. 20 vigente **removeu** "por pessoa natural"; revisão humana
  é **salvaguarda recomendada pela empresa**, não mandato legal → reformulado.
  Verificado no texto oficial da LGPD.
- EU AI Act: adicionada ressalva sobre o adiamento das obrigações de alto risco
  (Regulation (EU) 2026/1744: Annex III → 2 dez 2027; Annex I → 2 ago 2028).
- Apoio sincronizado: frase de ouro 3 ("human review paths" → "review paths") e
  gabarito do mini-treino.

## aula-080 — correções técnicas
- linha ~155: mesma confusão data poisoning vs. prompt injection da aula 076 →
  corrigida (versão [LENTO] e repetição, via replace_all).
- EU AI Act: distinção de escopo UE/Reino Unido mantida com datas atualizadas.

## Observações gerais
- Aulas sem achados: 071, 072, 073, 074, 075, 079.
- Bloco de IA/regulação (076–080) é o mais sensível do curso: recomenda-se
  revisão humana das citações normativas antes da gravação.

## Rodada 2 — Auditoria completa linha a linha

- **aula-071** (roteiro): L59 — esclarecido que `"shop floor"` funciona igualmente nos dois países e `"line stoppages"` é o uso britânico contrastado a `"unplanned downtime"`; L69 — `"falso cognato clássico"` → `"uma armadilha clássica de tradução literal"`; L231 (`[EMMA|en-US]`) — `"beds in"` → `"stabilizes"`.
- **aula-072** (roteiro): L109 (`[EMMA|en-US]`) — `"for a fortnight"` → `"for two weeks"`; L125 (NARRADOR) — ajustada nota que comentava o uso britânico de `fortnight` por Emma; L193 e L197 (`[EMMA|en-US]`) — `"after a fortnight"` → `"after two weeks"`.
- **aula-073** (roteiro + apoio): L63 (NARRADOR) — removida frase circular e substituída pela orientação sobre escolha de verbo preciso de governança; L247 (`[OLIVER|en-GB]`) — `"toward"` → `"towards"`; apoio L13/L15 — `blanket ban` marcado como compartilhado (`igual`) e linha 15 trocada pelo contraste real do roteiro (`burn down / clear the queue` vs. `work through the queue`).
- **aula-074** (roteiro): L189, L193 e L241 (`[EMMA|en-US]`) — `"pseudonymisation"` / `"anonymisation"` → `"pseudonymization"` / `"anonymization"`.
- **aula-075** (roteiro + apoio): L51 e apoio L14 — esclarecido que `"bake-off"` e `"head-to-head trial"` são comuns nos dois mercados (`igual`), mantendo foco de contraste UK em `"bespoke"` vs. `"custom"` e `"commercials"`.
- **aula-076** (roteiro): L109 (`[EMMA|en-US]`) — `"privacy theatre"` → `"privacy theater"`.
- **aula-077** (roteiro + apoio): L59 e apoio L15 — esclarecido que ambas as regiões usam `alert queue` e `triage queue` em SOCs (`igual`).
- **aula-078** (roteiro): L111 — ajustado comentário para `"Fifth, catch Oliver's authentic British usage in the dialogue: my team strongly believe with a plural verb, and take a dim view."`; L127–129 — inserida a pergunta de Mark (L77) no replay antes de Emma responder `"Good question, Mark."`.
- **aula-079** (roteiro): L127 — `"error trade-offs and abstention"` → `"error trade-offs and risk appetite"`.
- **Frases de ouro (071–080)**: conferidas todas as 50 frases (10 apoios × 5) literalmente contra os respectivos roteiros; 100% em conformidade sem divergências adicionais.
