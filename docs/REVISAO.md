# Revisão editorial das 100 aulas

A aula-piloto (`001`) definiu o padrão de tom, ritmo e formato. As outras 99
aulas foram escritas com apoio de modelos de linguagem seguindo
[`GUIA_DE_ESTILO.md`](GUIA_DE_ESTILO.md), [`PLANO_CURSO.md`](../PLANO_CURSO.md)
e o registro de conteúdo consolidado em
[`REGISTRO_DE_CONTEUDO.md`](REGISTRO_DE_CONTEUDO.md).

Todos os 100 roteiros e seus 100 materiais de apoio passaram por **duas rodadas
de revisão editorial** e pelo validador automático
`python tools/curso.py validar` (**100/100 aulas: 0 erro(s), 0 aviso(s)**).

## Rodadas de revisão

1. **Rodada 1 — Revisão externa, travessões e consistência US/UK:**
   - Correções pontuais de inglês, gramática, qualificação de absolutos (*always*,
     *never*, *zero loss*) e referências regulatórias/técnicas (incluindo LGPD
     Art. 20, EU AI Act `Regulation (EU) 2026/1744` e NIS2 24h / 72h / relatório
     final de 1 mês).
   - Eliminação de 36 travessões (`—`) e 4 barras (`IT/OT`) dentro das falas
     para leitura limpa em TTS.
   - Varredura de consistência de grafia americana (`EMMA`/`MARK`) e britânica
     (`OLIVER`).
   - Falsos positivos da revisão externa verificados e documentados (ex.:
     ISA/IEC 62443-2-4 na Aula 041, numeração Purdue na Aula 034 e *heavy
     latency* na Aula 023).
2. **Rodada 2 — Auditoria completa linha a linha das 100 aulas:**
   - Correções de sentido, fonética e colocação (ex.: classificação de *live*
     `/laɪv/` nas Aulas 006 e 010, *"disproportionate"* na Aula 041, *mTLS* na
     Aula 048, *"IP or file hash"* na Aula 054, leitura *"MITRE Attack"* para
     TTS nas Aulas 053–055, matemática de SLA/SLO na Aula 058, sobreposição de
     NAT na Aula 033 e particípio pendurado na Aula 018).
   - Limpeza de falsos contrastes regionais EUA vs. Reino Unido, usos não
     idiomáticos de *fortnight* e exemplos em inglês na voz da narradora
     (`pt-BR`).
   - Correções de coerência de personagens (auto-respostas no Bloco 5,
     referências em 3ª pessoa, atribuições em análises pós-diálogo e
     jurisdição UE vs. Reino Unido).
   - **Sincronia literal das 500 frases de ouro:** 500/500 conferidas no texto
     exato dos respectivos roteiros.
   - Ajustes de infraestrutura no player web (`.fala.en-us` / `.fala.en-gb`) e
     no pipeline de áudio (`tools/audio.py`, incluindo números por extenso em
     inglês para conferência com Whisper).

## Relatórios por módulo

| Módulo | Aulas | Trilha | Relatório |
| :--- | :--- | :--- | :--- |
| 01 | 001 a 010 | Fase 1 — Precisão & Fluência | [modulo-01.md](revisao/modulo-01.md) |
| 02 | 011 a 020 | Fase 1 — Precisão & Fluência | [modulo-02.md](revisao/modulo-02.md) |
| 03 | 021 a 030 | Fase 1 — Precisão & Fluência | [modulo-03.md](revisao/modulo-03.md) |
| 04 | 031 a 040 | Fase 2 — Engenharia IT/OT & Cibersegurança | [modulo-04.md](revisao/modulo-04.md) |
| 05 | 041 a 050 | Fase 2 — Engenharia IT/OT & Cibersegurança | [modulo-05.md](revisao/modulo-05.md) |
| 06 | 051 a 060 | Fase 2 — Engenharia IT/OT & Cibersegurança | [modulo-06.md](revisao/modulo-06.md) |
| 07 | 061 a 070 | Fase 2 — Engenharia IT/OT & Cibersegurança | [modulo-07.md](revisao/modulo-07.md) |
| 08 | 071 a 080 | Fase 3 — IA, Liderança & Boardroom | [modulo-08.md](revisao/modulo-08.md) |
| 09 | 081 a 090 | Fase 3 — IA, Liderança & Boardroom | [modulo-09.md](revisao/modulo-09.md) |
| 10 | 091 a 100 | Fase 3 — IA, Liderança & Boardroom | [modulo-10.md](revisao/modulo-10.md) |

## Revisão por falantes nativos

Apesar das duas rodadas editoriais e da validação automática, nenhum falante
nativo (`en-US` e `en-GB`) revisou ainda o curso completo de ponta a ponta.
Especialmente nas aulas de IA e regulação (`076–080`, `097`, `098` e `100`),
recomenda-se revisão periódica de citações normativas antes de gravações
definitivas. Sugestões e correções são bem-vindas via *issue* ou *pull request*.
