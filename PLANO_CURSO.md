# 🇺🇸🇬🇧 Curso de Inglês Avançado em Áudio (Foco IT/OT, IA e Liderança)

> **Projeto Open-Source de Áudio-Aulas + Material de Apoio (100 Episódios)**\
> Um curso **exclusivamente avançado (B2+ / C1–C2)**, em áudio, desenhado para brasileiros que já têm base básica e intermediária e querem atingir fluência executiva e precisão técnica em Engenharia, Automação Industrial (OT), Redes, Cibersegurança, IA e Liderança — pensado para ouvir no trajeto diário, com um resumo visual de 1 página por aula para revisão rápida.

---

## 🎯 Objetivos do Projeto

1. **Pulo Direto para o Avançado (Zero Básico/Intermediário):** Sem revisitar *verb to be*, tempos simples básicos ou sobrevivência em aeroporto. O curso assume nível B1/B2 de entrada e foca em precisão, naturalidade, velocidade real, diplomacia e impacto executivo.
2. **Foco Regional Estratégico (80% EUA / 20% Reino Unido):**
   * **Foco Principal (Inglês Americano — `en-US`):** Padrão dominante em tecnologia, nuvem, vendors, cibersegurança e reuniões corporativas globais.
   * **Foco Secundário (Inglês Britânico — `en-GB`):** Compreensão real de times da Europa/Reino Unido, diferenças de vocabulário, pronúncia, gramática e *understatement* britânico (*politeness* e indiretas executivas).
3. **Três Trilhas Avançadas (100 Aulas · 10 Módulos):**
   * **Fase 1 – Precisão & Fluência C1 (Aulas 001 a 030):** 30 aulas sobre fonética real (*connected speech*), gramática avançada de impacto, *phrasal verbs*, *collocations*, diplomacia e *understatement*.
   * **Fase 2 – Engenharia IT/OT & Cibersegurança (Aulas 031 a 070):** 40 aulas aplicando o inglês em redes, firewalls, Purdue/OT, ISA/IEC 62443, *war room*, *post-mortems* e escrita técnica assíncrona.
   * **Fase 3 – IA, Liderança & Boardroom (Aulas 071 a 100):** 30 aulas sobre governança de IA, risco de negócio, orçamento, negociação intercultural, objeções difíceis, KPIs e apresentação executiva final.
4. **Aprendizado Sem Telas + Fixação Rápida:** Áudios de **15 a 25 minutos** ("Modo Ônibus") + **1 página de material de apoio** (*cheat sheet* A4) para revisar em 2 minutos.

> **Sobre os níveis (B2+ / C1–C2):** os rótulos indicam o nível do *conteúdo*. As 100 aulas somam cerca de 30 horas de áudio guiado e estruturado: chegar de fato ao C1/C2 consolidado pede prática real fora do curso (reuniões, escuta de nativos, escrita e leitura contínua).

---

## 🎧 Metodologia: Estrutura de Cada Aula

Cada uma das 100 aulas é composta por **dois entregáveis**:

### 1. O Áudio-Aula (15 a 25 minutos — "Modo Ônibus")

A duração é livre dentro de 15 a 25 minutos. Os 5 blocos vêm sempre nesta ordem.

| Bloco | Peso | Objetivo e Conteúdo |
| :--- | :---: | :--- |
| **1. Conceito do dia** | 15% | Abertura em inglês, contexto do dia e explicação clara da nuance linguística, técnica ou executiva. |
| **2. Exemplos e contraste** | 25% | Aplicação prática em frases reais de trabalho, contrastando inglês americano (`en-US`) e britânico (`en-GB`). |
| **3. Diálogo** | 25% | Cena realista em velocidade natural (reunião, *war room*, *design review*, negociação), seguida de análise. |
| **4. Treino ativo** | 25% | *Shadowing* guiado de 6 a 8 frases-chave em inglês de alto nível, com pausas de 4 a 7 segundos para repetir em voz alta. |
| **5. Desafio rápido** | 10% | 3 mini-desafios situacionais de resposta imediata, com pausa para falar em voz alta, resposta modelo e encerramento. |

O áudio usa sempre as mesmas 4 vozes:

| Voz | Personagem | Papel |
| :--- | :--- | :--- |
| `[NARRADOR\|pt-BR]` | Dora | Notas curtas em português (até 10% do roteiro) sobre armadilhas de *portunglês* e nuances culturais |
| `[EMMA\|en-US]` | Emma | Arquiteta sênior de redes e segurança (EUA): conduz a aula, explica em inglês e lidera o treino |
| `[MARK\|en-US]` | Mark | Engenheiro de automação OT (EUA): segunda voz americana nos diálogos de planta e operações |
| `[OLIVER\|en-GB]` | Oliver | Consultor principal de segurança em Londres (Reino Unido): contrastes US vs. UK e cenas globais |

### 2. O Material de Apoio Didático (Máximo 1 Página A4 / *Cheat Sheet*)

Arquivo `.md` contendo estritamente as 5 seções:

* **📌 Resumo da regra** (3 a 5 linhas com a síntese prática).
* **🇺🇸 vs. 🇬🇧 Tabela rápida** (até 7 linhas comparando EUA e Reino Unido).
* **💬 5 frases de ouro** (5 frases-chave retiradas do roteiro, com tradução).
* **⚠️ Alerta de portunglês** (1 ou 2 vícios clássicos de brasileiros avançados).
* **✍️ Mini-treino** (3 questões rápidas com **Gabarito** na última linha).

---

## 💻 Estrutura do Repositório & Player Web

```text
ingles-avancado-itot/
├── index.html              # Player Web responsivo (HTML/CSS/JS puro) + leitor de resumo/roteiro
├── assets/                 # CSS, JS e fontes locais (Barlow)
├── aulas.json              # Lista das 100 aulas (gerada por tools/curso.py)
├── config.json             # Endereço onde ficam os áudios
├── README.md               # Apresentação do projeto
├── PLANO_CURSO.md          # Grade curricular das 100 aulas
├── docs/                   # Guia de estilo, guia de áudio, decisões e registro de conteúdo
├── roteiros/               # Roteiros completos em modulo-01/ a modulo-10/
├── apoio/                  # Material de apoio (máx. 1 página A4) em modulo-01/ a modulo-10/
└── tools/                  # Validador, gerador de aulas.json e pipeline de áudio
```

---

## 📚 Grade Curricular: As 100 Aulas

---

# 🟢 FASE 1: PRECISÃO & FLUÊNCIA (B2+ / C1) — Som, Estrutura e Nuance (Aulas 001–030)

*Foco em eliminar o sotaque travado, soar preciso e natural em velocidade real, dominar gramática de impacto e usar expressões idiomáticas e diplomacia sem cair no portunglês.*

### Módulo 1: Pronúncia Avançada, Ritmo e Inglês Real (Aulas 001–010)

 1. **Aula 001:** Connected speech: linking, elision e como nativos emendam palavras em velocidade real.
 2. **Aula 002:** Weak forms e o som schwa: por que palavras curtas desaparecem nas reuniões e como ouvi-las.
 3. **Aula 003:** Ritmo, sílaba tônica e contrastive stress: usando a ênfase para mudar o sentido e soar convincente.
 4. **Aula 004:** Entonação executiva: perguntas, listas, incerteza e firmeza sem soar agressivo ou monótono.
 5. **Aula 005:** Consoantes críticas para brasileiros: TH, R americano vs. britânico, L escuro e consoantes finais sem vogal extra.
 6. **Aula 006:** Pares de vogais que mudam o sentido: tense vs. lax vowels em vocabulário técnico e corporativo.
 7. **Aula 007:** Contrastes fonéticos EUA vs. Reino Unido: rhoticity, flap T vs. glottal T e vogais de alta frequência.
 8. **Aula 008:** Falando siglas, endereços IP, versões, portas, métricas e números complexos em alta velocidade.
 9. **Aula 009:** Treino de compreensão de fala rápida: reduções informais (*gonna, wanna, kinda, outta, lemme*) e quando usá-las.
10. **Aula 010:** Revisão prática do Módulo 1: Leitura fluida e comentário técnico em voz alta com ritmo natural.

### Módulo 2: Gramática Avançada em Contexto Profissional (Aulas 011–020)

11. **Aula 011:** Condicionais mistas e de terceiro tipo: analisando incidentes passados e decisões alternativas (*"If we had isolated..."*).
12. **Aula 012:** Inversão para ênfase e estilo executivo: *Never have we seen*, *Not only... but also*, *Should you need*.
13. **Aula 013:** Cleft sentences (*What matters is*, *It was the patch that...*): direcionando o foco em reuniões e apresentações.
14. **Aula 014:** Modais avançados de dedução e mitigação (*must have been, might have overlooked, could easily have caused*).
15. **Aula 015:** Nuances de tempo e aspecto: *Present Perfect Continuous* vs. *Simple*, *Past Perfect* e *Future Continuous*.
16. **Aula 016:** Subjuntivo formal e estruturas de recomendação (*"It is critical that the team verify..."*, *suggest that*, *demand that*).
17. **Aula 017:** Voz passiva avançada e *impersonal reporting* (*"It is estimated that"*, *"The outage is believed to stem from"*).
18. **Aula 018:** Participle clauses e redução de frases: falando e resumindo relatórios técnicos com concisão.
19. **Aula 019:** Discourse markers e signposting avançado: *Albeit, nonetheless, whereby, insofar as, moving on to*.
20. **Aula 020:** Revisão prática do Módulo 2: Argumentação técnica estruturada usando ênfase, hipóteses e ressalvas.

### Módulo 3: Léxico de Alto Impacto, Phrasal Verbs e Diplomacia (Aulas 021–030)

21. **Aula 021:** Phrasal verbs essenciais de engenharia e TI (Parte 1): *spin up, tear down, roll back, phase out, lock down*.
22. **Aula 022:** Phrasal verbs essenciais de operações e reuniões (Parte 2): *circle back, drill down, sign off on, push back, narrow down*.
23. **Aula 023:** Collocations técnicas de precisão: verbos e adjetivos que nativos combinam (*mitigate risk, deploy a fix, heavy latency*).
24. **Aula 024:** Expressões idiomáticas e metáforas corporativas: *silver bullet, single point of failure, boil the ocean, low-hanging fruit*.
25. **Aula 025:** Falsos cognatos avançados e armadilhas de portunglês: *actually, pretend, eventually, compromise, sensible, push*.
26. **Aula 026:** Vocabulário e gramática EUA vs. Reino Unido no trabalho: *have got, collective nouns, schedule, queue, holiday vs. vacation*.
27. **Aula 027:** Hedging e suavizadores diplomáticos: discordar, questionar e apontar riscos sem gerar atrito.
28. **Aula 028:** Fillers e marcadores naturais de fala: ganhar tempo pensando em voz alta sem travar (*"That's a fair point, let me unpack that"*).
29. **Aula 029:** Small talk avançado, humor sutil e *British understatement*: o que nativos realmente querem dizer quando elogiam ou criticam.
30. **Aula 030:** Revisão prática do Módulo 3: Bate-papo técnico e alinhamento em velocidade real entre EUA e Reino Unido.

---

# 🟡 FASE 2: ENGENHARIA IT/OT & CIBERSEGURANÇA (C1) — Aplicação Profissional (Aulas 031–070)

*O inglês como ferramenta de trabalho real: redes, chão de fábrica, arquitetura segura, gestão de crises e comunicação escrita de alto nível.*

### Módulo 4: Redes Corporativas, Industriais e Chão de Fábrica (Aulas 031–040)

31. **Aula 031:** Roteamento corporativo em inglês: BGP, OSPF, prefixos, failover e peering explicados com clareza.
32. **Aula 032:** Switching avançado: VLANs, trunking, Spanning Tree, PoE, QoS e congestionamento de enlaces.
33. **Aula 033:** Firewalls na fronteira TI/OT: políticas, ACLs, NAT, regras *least-privilege* e mudanças sem janela de parada.
34. **Aula 034:** Modelo Purdue e microsegmentação: defendendo os Níveis zero a cinco e a DMZ Industrial.
35. **Aula 035:** Descrevendo diagramas e topologias de rede verbalmente durante compartilhamento de tela.
36. **Aula 036:** Vocabulário avançado de chão de fábrica: linhas de produção, CLPs (PLCs), SCADA, HMI, historians e paradas programadas.
37. **Aula 037:** Protocolos industriais (Modbus, OPC UA, PROFINET, EtherNet/IP) e o trade-off entre disponibilidade e segurança.
38. **Aula 038:** Hardening de ativos legados e gestão de mudanças em estações de engenharia (*engineering workstations*).
39. **Aula 039:** Alta disponibilidade, redundância, SD-WAN e conectividade resiliente de plantas remotas.
40. **Aula 040:** Revisão prática do Módulo 4: Chamado urgente por queda de comunicação em linha de produção.

### Módulo 5: Cibersegurança Industrial, Identidade e Defesa (Aulas 041–050)

41. **Aula 041:** Normativa ISA/IEC 62443: Zones, Conduits, Security Levels e requisitos de maturidade.
42. **Aula 042:** Defesa em profundidade e inventário de ativos OT: visibilidade sem derrubar o chão de fábrica.
43. **Aula 043:** Monitoramento passivo de tráfego OT, *packet mirroring*, *baseline* comportamental e triagem de anomalias.
44. **Aula 044:** Acesso Remoto Seguro (SRA) e PAM: controlando fornecedores externos sem travar a manutenção.
45. **Aula 045:** Arquitetura Zero Trust adaptada para convergência IT/OT e restrições industriais.
46. **Aula 046:** Identidade e Acesso (IAM, SSO, MFA, SAML, OIDC): eliminando contas compartilhadas na planta.
47. **Aula 047:** Gestão de vulnerabilidades em OT: *compensating controls* e priorização baseada em risco real.
48. **Aula 048:** Segurança em Cloud, ambientes híbridos e IIoT: conectando a fábrica à nuvem com segurança.
49. **Aula 049:** Auditorias, *assessments* e *tabletop exercises*: conduzindo perguntas difíceis com postura consultiva.
50. **Aula 050:** Revisão prática do Módulo 5: Revisão de arquitetura de segurança IT/OT com times dos EUA e Reino Unido.

### Módulo 6: Troubleshooting, Operações e Gestão de Crises (Aulas 051–060)

51. **Aula 051:** Troubleshooting ao vivo: latência, perda de pacotes, *jitter*, capturas de pacotes e *root cause* preliminar.
52. **Aula 052:** *War Room* (Sala de Crise): assumindo o comando, delegando ações e reportando status sob pressão.
53. **Aula 053:** Contenção e erradicação de incidentes: isolando segmentos OT com segurança operacional.
54. **Aula 054:** Threat Intelligence e MITRE ATT&CK for ICS: descrevendo TTPs, IoCs e movimento lateral.
55. **Aula 055:** Traduzindo impacto cibernético em linguagem clara para diretoria não técnica durante uma crise.
56. **Aula 056:** Planos de Resposta a Incidentes, backups imutáveis, DRP e tomada de decisão em cenário de ransomware.
57. **Aula 057:** *Blameless Post-Mortems* e Análise de Causa Raiz (RCA): conduzindo lições aprendidas sem caça às bruxas.
58. **Aula 058:** Métricas de confiabilidade: SLA, SLO, MTTR, MTTD e *uptime* explicados com precisão.
59. **Aula 059:** Escalonamento crítico e gestão de fornecedores (*vendors*) em chamadas de emergência.
60. **Aula 060:** Revisão prática do Módulo 6: Simulação completa de crise cibernética entre Brasil, EUA e Reino Unido.

### Módulo 7: Comunicação Técnica Escrita e Assíncrona (Aulas 061–070)

61. **Aula 061:** Escrevendo e defendendo RFCs e Architecture Decision Records (ADRs) com clareza executiva.
62. **Aula 062:** Relatórios executivos de incidentes e *one-pagers*: indo direto ao ponto (*BLUF — Bottom Line Up Front*).
63. **Aula 063:** E-mails persuasivos, cobranças diplomáticas e alinhamento de expectativas sem parecer ríspido.
64. **Aula 064:** Comunicação assíncrona em Slack e Teams: resumos de *thread*, contexto mínimo e pedidos claros de ação.
65. **Aula 065:** Escrevendo *Change Requests* e *runbooks* inequívocos: pré-condições, *rollback plan* e critérios de sucesso.
66. **Aula 066:** Comentários de *design review*, configuração e revisão de código: rigor técnico com respeito.
67. **Aula 067:** Lidando com requisitos ambíguos: fazendo perguntas de esclarecimento precisas em texto e áudio.
68. **Aula 068:** Negociação de escopo, RFPs e SOWs com fornecedores: fechando brechas de responsabilidade.
69. **Aula 069:** Explicando *trade-offs* arquiteturais (custo, prazo, segurança e complexidade) para não técnicos.
70. **Aula 070:** Revisão prática do Módulo 7: Destravando um projeto atrasado com comunicação assíncrona e reunião de alinhamento.

---

# 🔴 FASE 3: IA, LIDERANÇA & FLUÊNCIA EXECUTIVA (C1–C2) — Visão Estratégica (Aulas 071–100)

*O inglês de conselho, estratégia e liderança global: IA responsável, negócios, negociação intercultural e domínio sob pressão.*

### Módulo 8: IA na Indústria, Governança e Risco (Aulas 071–080)

71. **Aula 071:** IA na Indústria 4.0: manutenção preditiva, gêmeos digitais e riscos operacionais em OT.
72. **Aula 072:** LLMs, agentes de IA e *operational guardrails* em fluxos de engenharia e suporte.
73. **Aula 073:** Governança de IA e *Shadow AI*: políticas práticas sem sufocar a inovação da equipe.
74. **Aula 074:** Privacidade de dados, propriedade intelectual e risco de terceiros em soluções de IA.
75. **Aula 075:** Avaliando fornecedores de IA: separando *hype* de valor mensurável e fazendo perguntas técnicas duras.
76. **Aula 076:** *Threat modeling* de sistemas com IA: *prompt injection*, envenenamento de dados e vazamento de contexto.
77. **Aula 077:** Operações SOC e OT assistidas por IA: *human-in-the-loop* e automação com responsabilidade.
78. **Aula 078:** IA responsável e cenário regulatório global: explicando conformidade entre EUA, Europa e América Latina.
79. **Aula 079:** Comunicando incerteza estatística, viés e alucinações de IA para líderes de negócio.
80. **Aula 080:** Revisão prática do Módulo 8: Comitê de adoção de IA debatendo risco, valor e governança.

### Módulo 9: Negociação, Cultura Global e Liderança Técnica (Aulas 081–090)

81. **Aula 081:** Traduzindo risco técnico em impacto financeiro e operacional: custo de parada, segurança física e reputação.
82. **Aula 082:** Defendendo orçamentos de cibersegurança, CapEx vs. OpEx e ROI diante de CFOs e diretores.
83. **Aula 083:** Cultura de negociação: estilo direto americano vs. *understatement* e indireção britânicos.
84. **Aula 084:** Liderando reuniões multiculturais: dando espaço para quem fala menos e controlando interrupções.
85. **Aula 085:** Rebatendo objeções difíceis com calma (*"It's never happened here"*, *"It's too expensive"*, *"We lack bandwidth"*).
86. **Aula 086:** Feedback construtivo difícil, *coaching* técnico e conversas de desempenho em inglês.
87. **Aula 087:** Conduzindo *architecture reviews* sem ego: alinhando engenheiros seniores com opiniões fortes.
88. **Aula 088:** Entrevistas técnicas e contratação de especialistas: avaliando profundidade, cultura e clareza.
89. **Aula 089:** Mentoria de profissionais seniores, delegação estratégica e autonomia com *accountability*.
90. **Aula 090:** Revisão prática do Módulo 9: Mediação de conflito entre operação fabril, TI e diretoria financeira.

### Módulo 10: Estratégia Executiva, Boardroom e Maestria C1–C2 (Aulas 091–100)

91. **Aula 091:** Storytelling de *boardroom* e o Princípio da Pirâmide: começando pela recomendação estratégica.
92. **Aula 092:** Apresentando KPIs, KRIs e métricas de maturidade de segurança sem afogar a diretoria em gráficos.
93. **Aula 093:** Pitching de *roadmaps* plurianuais de segurança IT/OT e governança de IA.
94. **Aula 094:** Sobrevivendo a sessões de Q&A executivo sem roteiro: ganhar tempo, responder com honestidade e retomar o controle.
95. **Aula 095:** Aberturas memoráveis, transições limpas e encerramentos de impacto para apresentações e keynotes.
96. **Aula 096:** Fala improvisada (*impromptu speaking*): estruturando uma resposta forte em dez segundos sob pressão.
97. **Aula 097:** Comunicação externa e de crise de alto risco: clientes, reguladores, imprensa e parceiros estratégicos.
98. **Aula 098:** Fusões, aquisições (M&A) e integração de plantas industriais sob diferentes regulações globais.
99. **Aula 099:** Maestria nas expressões de ouro (EUA & Reino Unido): síntese para soar natural, preciso e confiante.
100. **Aula 100:** Encerramento do curso: Simulação executiva final — Apresentando um plano estratégico completo de Segurança OT e Governança de IA para as Américas e Europa.

---

## 🤖 Como gerar cada aula

Cada aula tem **sempre 2 arquivos**: o roteiro de áudio (`aula-NNN-roteiro.md`) e o material de apoio de 1 página (`aula-NNN-apoio.md`).

As regras completas estão em [`docs/GUIA_DE_ESTILO.md`](docs/GUIA_DE_ESTILO.md). Em resumo:

* **Tamanho do roteiro:** 2.000 a 3.000 palavras, duração estimada de 15 a 25 minutos.
* **Idiomas:** 90% a 100% em inglês (Emma conduz em inglês; Dora faz apenas notas curtas de vocabulário/portunglês em português, até 10% do roteiro).
* **Variante regional:** 80% inglês americano (`en-US`, Emma e Mark) e 20% contrastes com inglês britânico (`en-GB`, Oliver).
* **Marcações de áudio:** toda fala começa com a voz e o idioma, como `[EMMA|en-US]`, e as pausas usam `[PAUSA 5s]`.
* **Apoio:** limite estrito de 1 página A4 (máx. 350 palavras), com resumo da regra, tabela EUA vs. Reino Unido, 5 frases de ouro, alerta de portunglês e 3 exercícios com gabarito.
