# Revisão editorial — Módulo 04 (aulas 031–040)

## aula-034 — nenhuma correção
- Achado externo sobre numeração Purdue (níveis 4–5) não se confirmou como erro:
  a variante adotada (nível 5 incluindo nuvem/acesso de fornecedores) é uma
  das versões publicadas e está apresentada de forma defensável no texto.
  Mantido.

## aula-036 — 1 correção
- linha ~71: *gauge* apresentado como diferença de grafia EUA/UK — falso; a
  grafia é a mesma nos dois países. Removido do contraste regional.

## aula-037 — 2 correções
- linha ~31: OPC UA descrito como trazendo autenticação por certificado,
  assinatura e criptografia "out of the box" — sugeria controles já habilitados.
  O protocolo *oferece* esses recursos, mas política e modo de segurança
  precisam ser configurados e verificados → redação corrigida.
- linha ~31: após a correção a fala passou de 45 palavras → encurtada.

## aula-041 — nenhuma correção
- Achado externo dizia que maturidade pertence à ISA 62443-**2-1**, não à 2-4.
  Verificado: a parte 2-4 é "Security program requirements for IACS **service
  providers**" e inclui o modelo de maturidade CMMI-SVC (ML1 Initial → ML4
  Improving), que é exatamente o que a aula ensina para o integrador/OEM
  (prestador de serviço). Referência **correta**; mantido.

## Observações gerais
- Aulas sem achados: 031, 032, 033, 035, 038, 039, 040.
- Atenção: quando a revisão externa cita norma (ISA 62443, Purdue), conferir a
  parte exata antes de "corrigir" — dois falsos positivos neste módulo.

## Rodada 2 — Auditoria completa linha a linha

- **aula-031-roteiro.md + apoio**: L61 ajustada para focar na grafia R-E de `"data centre"` e `"fibre"` em atualizações escritas; apoio L36 (`"como se diz"` → `"como se escreve"`); resumo enxugado e frases de ouro 3 e 5 sincronizadas literalmente com o roteiro (apoio caiu de 349 para 321 palavras).
- **aula-032-roteiro.md + apoio**: L65 ajustada para ortografia britânica (`"prioritise"` e `"queueing"`); L69 (`"queuing"` → `"queueing"` em Oliver); L103 (`"queueing"` → `"queuing"` em Mark); L97 e L129 (`"tagged them with separate DSCP markings"` → `"marked them with separate DSCP values"`); todas as 5 frases de ouro sincronizadas literalmente com o roteiro no apoio.
- **aula-033-roteiro.md + apoio**: L87 ajustada para que a VPC recém-adquirida sobreponha a sub-rede da DMZ industrial, tornando tecnicamente precisa a solução de DNAT sem SNAT interno nas L89/L113; todas as 5 frases de ouro sincronizadas literalmente com o roteiro no apoio.
- **aula-034-roteiro.md**: L65 (`"Emma, Mark, and Oliver"` → `"Mark, Oliver, and me"`); L83 (`"palletizer"` → `"palletiser"` em Oliver); L93 e L95 passadas para primeira pessoa (`"I stated"`, `"I kept"`, `"I redirected"`).
- **aula-035-roteiro.md**: L73, L105, L107 e L115 passadas para primeira pessoa (`"I share... I narrate... my cursor"`, `"I adapted"`, `"I narrated"`, `"asks me to trace"`).
- **aula-036-roteiro.md + apoio**: L229 (`"speaking with Oliver's team in Manchester"` → `"speaking with a Manchester plant team"`) para evitar Oliver respondendo a si mesmo na L233; todas as 5 frases de ouro sincronizadas literalmente com o roteiro no apoio.
- **aula-037-roteiro.md + apoio**: L67 e L97 passadas para primeira pessoa (`"how Mark, Oliver, and I hash out"`, `"how I solved"`); L127 e L131 alinhadas à revisão prévia de OPC UA (`"OPC UA lets us enforce certificate-based authentication..."`) junto com o apoio (resumo e frase 2); L147 e L151 (`"forty-four eight eighteen"` → `"four four eight one eight"`); L213 (`"warn Oliver's team politely"` → `"phrase a polite London-style warning"`); todas as 5 frases de ouro sincronizadas literalmente com o roteiro no apoio.
- **aula-038-roteiro.md**: L91 (`"Emma responded"` → `"I responded"`); L97 removidos `"mobile hotspot"`, `"no standing local admin accounts"` e `"Change Advisory Board"` da lista de toques britânicos, mantendo `"authorised change request"`, `"belt and braces"` e `"back-out plan"`.
- **aula-039-roteiro.md**: L51 (`"fiber"` → `"fibre"` em Oliver); L61 e L99 passadas para primeira pessoa (`"how Mark, Oliver, and I redesign"`, `"how I separated"`); L101 removidos `"leased line"` e `"zero headroom"` da lista de toques britânicos de Oliver; L211 ajustada para `"Using British telecom terms, reassure a London stakeholder..."`.
- **aula-040-roteiro.md + apoio**: L45 e apoio L13–14 ajustados para remover falsas diferenças regionais (`unplanned downtime`/`unscheduled outage` e `plant floor`/`shop floor` marcados como compartilhados, mantendo `troubleshooting` vs `fault-finding`); L71 detalhada com zona dedicada no par ativo-passivo compartilhado; L85 (`"last fortnight"` → `"a fortnight ago"`); L113 corrigida atribuição das camadas de switching (`"Mark verified cabling, trunking, and Spanning Tree before Oliver and I moved up..."`).

