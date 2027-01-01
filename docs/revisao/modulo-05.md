# Revisão editorial — Módulo 05 (aulas 041–050)

## aula-043 — 3 correções
- linha ~21: TAP descrito como captura "all frames without loss" — promessa
  absoluta falsa; depende de modelo, capacidade e configuração → descrição
  condicionada + validação de captura.
- linha ~25: idem no exemplo falado.
- linha ~207: idem na recap.
- Apoio sincronizado: resumo ("sem perda" → "perda mínima"), frase de ouro 1
  ("fail-safe" → "properly sized") e gabarito do mini-treino.

## aula-045 — 2 correções
- linha ~27: "physical safety **always** outranks access revocation" — absoluto
  que mistura proteção do controle físico com gestão de sessão →
  "physical safety **governs** automatic revocation…".
- linha ~171: "expired tokens **never** sever active production loops" →
  qualificado; a regra agora separa proteção física de transição segura para
  modo manual.
- Apoio sincronizado: resumo e frase de ouro 5.

## aula-046 — 2 correções
- linhas ~39–40: certificado de cliente apresentado como exemplo, por si só, de
  MFA resistente a phishing → qualificado (certificado identifica
  dispositivo/fator; precisa combinar com credencial do usuário para ser MFA).
- Apoio sincronizado: gabarito do mini-treino.

## aula-047 — 3 correções (travessões)
- linhas ~69, ~95, ~211: travessões em falas substituídos por vírgula/dois-pontos.

## aula-049 — 4 correções
- linhas ~79, ~85, ~89, ~105: Emma (en-US) usava "artefact/artefacts" →
  "artifact/artifacts". Oliver mantém "artefact" corretamente (voz en-GB).

## aula-050 — 3 correções
- grafia: *artifact* → grafia americana *artifact* confirmada (já estava US);
  ajuste fino de coerência regional aplicado.
- Desafio: modelo `[OLIVER]` fazia Oliver responder a si mesmo → reatribuído a
  Emma.
- linhas ~83, ~105: Emma usava "after-action artefact" → "artifact" (voz US).

## Observações gerais
- Aulas sem achados: 042, 044, 048.
- Padrão recorrente: absolutos (*always*, *never*, *zero loss*) em conteúdo de
  segurança OT — o guia de estilo já pede qualificadores; vale varredura futura
  nos módulos restantes.

## Rodada 2 — Auditoria completa linha a linha

- **aula-041**: corrigido paradoxo em L193/L197 (`[OLIVER|en-GB]`): `"is a rather proportionate mismatch with actual risk"` → `"is rather disproportionate to actual risk"`. Apoio sincronizado com as 5 frases de ouro verbatim.
- **aula-042**: `[OLIVER|en-GB]` L79 `"we will have got a defensible baseline"` → `"we will have a defensible baseline"`; `[NARRADOR|pt-BR]` L59 removidos empréstimos *brownfield*/*greenfield* (referência pura em pt-BR); desafio L213 `"Explain to Oliver"` → `"Explain to a London auditor"`. Apoio sincronizado com as 5 frases de ouro verbatim.
- **aula-043**: L119/L123 `"fail-safe hardware TAP"` → `"properly sized hardware TAP"`; `[MARK|en-US]` L75 `"we have got every frame"` → `"we have every frame"` e L87 `"straight away"` → `"right away"`. Apoio sincronizado com as 5 frases de ouro verbatim.
- **aula-046**: L93/L103 `"last fortnight"` → `"a fortnight ago"`; inserida fala curta de Emma antes de `"Keep that distinction crisp"` explicitando o contraste `"to log in"` (verbo em duas palavras) vs. `"a shared login"` (substantivo em uma palavra). Apoio sincronizado com as 5 frases de ouro verbatim.
- **aula-047**: `[NARRADOR|pt-BR]` L103 `"no verbo que Emma usou"` → `"na distinção que Oliver destacou"`; desafio L203 `"to Oliver in London"` → `"to a London auditor"`. Apoio sincronizado com as 5 frases de ouro verbatim.
- **aula-048**: L27 `"validate X point five zero nine client certificates"` → `"validate each other's X point five zero nine certificates"`; L207 `"validates client certificates on both ends"` → `"validates X point five zero nine certificates on both ends"`; adicionado `"during my walk-through"` na fala de Mark em L69 para alinhar com L93; L97 reatribuído corretamente a Oliver com citação verbatim (`"That preserves the business value whilst closing the back door completely."`); desafio L203 `"briefly to Oliver"` → `"briefly to a London architect"`. Apoio sincronizado com as 5 frases de ouro verbatim.
- **aula-049 e aula-050**: apoios sincronizados com as 5 frases de ouro verbatim dos respectivos roteiros.
