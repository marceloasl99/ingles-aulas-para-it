# Guia de estilo: como escrever uma aula

Este guia é o contrato do curso **Inglês Avançado em Áudio para IT/OT**. Toda
aula, escrita por pessoa ou por IA, segue estas regras. O script
`tools/curso.py validar` confere automaticamente as regras de formato.

Cada aula tem dois arquivos:

| Arquivo | Caminho | O que é |
| :--- | :--- | :--- |
| Roteiro | `roteiros/modulo-MM/aula-NNN-roteiro.md` | Tudo o que é falado no áudio |
| Apoio | `apoio/modulo-MM/aula-NNN-apoio.md` | Teoria resumida, no máximo 1 página A4 |

`MM` é o módulo com 2 dígitos (`01` a `10`) e `NNN` é a aula com 3 dígitos
(`001` a `100`). Os arquivos são UTF-8. A grade das 100 aulas está em
`PLANO_CURSO.md`.

---

## 1. O aluno

- Brasileiro adulto, profissional de tecnologia, redes, automação industrial (OT),
  cibersegurança ou liderança técnica.
- **Já domina inglês básico e intermediário (B1/B2).** Não quer revisar *verb to
  be*, tempos simples elementares nem inglês de turista.
- Objetivo: atingir fluência avançada, precisão técnica e postura executiva
  (C1–C2), com foco principal em **inglês americano (`en-US`)** e compreensão
  afiada de **inglês britânico (`en-GB`)**.
- Ouve no ônibus, carro ou caminhada, sem olhar para a tela. Depois revê a página
  de apoio em 2 minutos.
- Tom de colega sênior: direto, pragmático, inteligente e respeitoso. Sem
  infantilizar e sem entusiasmo forçado.

## 2. As 4 vozes

O curso inteiro usa sempre as mesmas 4 vozes:

| Marca | Quem é | Papel |
| :--- | :--- | :--- |
| `[NARRADOR\|pt-BR]` | Dora, guia brasileira | Notas curtas em português (até 10% do roteiro) sobre armadilhas de *portunglês* e nuances culturais |
| `[EMMA\|en-US]` | Arquiteta sênior de redes e segurança (EUA) | Voz americana principal: conduz a aula, explica em inglês claro e lidera o treino |
| `[MARK\|en-US]` | Engenheiro de automação OT (EUA) | Segunda voz americana, nos diálogos de planta, troubleshooting e operações |
| `[OLIVER\|en-GB]` | Consultor principal de segurança em Londres (Reino Unido) | Voz britânica, nos contrastes US vs. UK, cenas globais e *understatement* |

Regras das vozes:

1. **Toda palavra ou frase em inglês que o aluno deve aprender é dita por uma
   voz nativa (`EMMA`, `MARK` ou `OLIVER`), em linha própria.** O narrador não
   pronuncia os exemplos em inglês; apenas traduz, explica a armadilha ou faz a
   ponte cultural em português.
2. `EMMA` e `MARK` falam sempre inglês americano natural (`en-US`). `OLIVER` fala
   sempre inglês britânico natural (`en-GB`: grafia/vocabulário britânicos como
   *colour, behaviour, favour, analyse, organise, prioritisation, mitigate,
   whilst, queue, schedule, holiday, mobile, postcode, fortnight, brilliant,
   keen, sorted, flat, lorry, lift, rubbish, have got*). Nenhum dos três fala
   português.
3. **Oliver aparece em todas as aulas**, em 1 a 3 contrastes (ou mais nas cenas
   de diálogo global), sempre trazendo diferenças reais e autênticas entre EUA e
   Reino Unido — seja fonética, vocabulário, gramática ou estilo comunicativo.
4. Pessoas e empresas são fictícias. Não usar nomes de empresas reais nem dados
   pessoais reais.

Cenário contínuo do curso:

- A empresa não tem nome: é *the company*. Emma trabalha em *the Austin office*
  (ou remoto nos EUA). Mark coordena operações em *the Midwest plant*.
- Oliver atua em *the London office*, liderando clientes e auditorias na Europa
  (EMEA). Ele entra nas chamadas ou participa de revisões executivas.
- O aluno é *our colleague from Brazil* / *the lead from Brazil*. Nas simulações,
  a fala dele é uma pausa (`[PAUSA Ns]`), seguida de uma resposta modelo dita
  por uma voz nativa.
- Ferramentas citadas na grade (Teams, Zoom, Slack, WhatsApp), protocolos e
  normas (BGP, OSPF, Modbus, OPC UA, PROFINET, ISA/IEC 62443, MITRE ATT&CK)
  podem ser ditos pelo nome. Fabricantes, clientes e fornecedores, não: use
  *the vendor*, *the client*, *the OEM*, *the supplier*.

## 3. Formato do roteiro

O roteiro tem **apenas quatro tipos de linha**. Qualquer outra linha é erro.

```text
# Aula 001 — Título da aula

## Bloco 1 — Conceito do dia

[EMMA|en-US] Welcome to lesson one. Today we are unpacking connected speech.

[EMMA|en-US] [LENTO] What are you going to do?

[PAUSA 5s]
```

1. **Título:** `# Aula NNN — Título` (uma única vez, na primeira linha não vazia).
2. **Bloco:** os 5 títulos abaixo, exatamente assim e nesta ordem:
   - `## Bloco 1 — Conceito do dia`
   - `## Bloco 2 — Exemplos e contraste`
   - `## Bloco 3 — Diálogo`
   - `## Bloco 4 — Treino ativo`
   - `## Bloco 5 — Desafio rápido`
3. **Fala:** `[VOZ|idioma] texto`, ou `[VOZ|idioma] [LENTO] texto` para fala mais
   lenta (85% da velocidade, usada para destacar uma estrutura ou *shadowing*).
   Uma fala por linha, com linha em branco entre as falas.
4. **Pausa:** `[PAUSA Ns]` sozinha na linha, com `N` em segundos inteiros.

### Regras de escrita para áudio

- Frases naturais, claras e diretas. **No máximo 45 palavras por fala.**
- Dentro da fala só entra texto corrido: sem negrito (`*`), itálico (`_`),
  crases (`` ` ``), hashtag (`#`), barra vertical (`|`), colchetes (`[]`),
  parênteses (`()`) nem emojis.
- Nada de referência visual ("como você vê no slide", "na tabela abaixo"). O
  aluno está ouvindo sem olhar para a tela.
- **Números por extenso**, nos dois idiomas (*one ninety-two*, *twenty-four*,
  *two thousand and twenty-six*, "quatrocentos e quarenta e três"). **Zero
  algarismos (`0` a `9`) dentro das falas.**
- Sem abreviações ("etc.", "e.g.", "i.e.", "ex."). Siglas técnicas ficam como
  se escrevem (`IP`, `VLAN`, `BGP`, `OT`, `SCADA`, `PLC`, `SOC`, `LLM`, `KPI`,
  `ROI`, `MFA`, `IAM`, `SLA`, `MTTR`, `RFC`, `ADR`, `SOW`).
- Para soletrar, escreva o nome das letras ou sons claros em texto corrido.
- **Cada fala em um idioma só.** `EMMA`, `MARK` e `OLIVER` nunca citam palavras
  em português. `NARRADOR` fala português e não pronuncia exemplos em inglês
  (no máximo nomes de termos consagrados como *portunglês*, *schwa*, *linking*,
  *flapping*).
- **Cada fala faz sentido sozinha.** O TTS gera cada linha de forma independente.
- **Sem símbolos** como `%`, `@`, `/`, `-` (no lugar de hífen isolado), `&`, `$`,
  `=`. Escreva *percent*, *at*, *slash*, *dash*, *dot*, *and*, *dollars*. Use
  apenas pontuação simples: ponto, vírgula, dois-pontos, ponto e vírgula,
  interrogação e exclamação (aspas duplas são aceitas para destacar palavras).

### O que vai em cada bloco

| Bloco | Peso | Conteúdo |
| :--- | :---: | :--- |
| 1. Conceito do dia | 15% | Abertura em inglês pela Emma (número + tema + relevância prática) e explicação clara da nuance |
| 2. Exemplos e contraste | 25% | Exemplos reais de trabalho com Emma e contrastes autênticos com Oliver (`en-GB`) + nota curta de Dora se houver armadilha |
| 3. Diálogo | 25% | Diálogo realista em velocidade natural (trabalho IT/OT, IA, negociação ou boardroom). Em seguida, Emma analisa 3 a 5 pontos-chave |
| 4. Treino ativo | 25% | 6 a 8 frases-chave de alto nível para *shadowing* com pausas de 4 a 7 segundos |
| 5. Desafio rápido | 10% | 3 mini-desafios situacionais com pausa para responder em voz alta, resposta modelo, resumo e gancho para a próxima aula |

**Treino ativo (Bloco 4).** Padrão sugerido para cada frase (pode usar só
velocidade natural para frases rápidas, ou `[LENTO]` seguido de natural):

```text
[EMMA|en-US] Phrase one.

[EMMA|en-US] [LENTO] Had we isolated the segment sooner, the outage would have been contained.

[PAUSA 6s]

[EMMA|en-US] Had we isolated the segment sooner, the outage would have been contained.

[PAUSA 6s]
```

O validador exige **no mínimo 6 pausas no Bloco 4** e **no mínimo 3 pausas no
Bloco 5**.

### Tamanho, duração e proporção de idiomas

Todas as 100 aulas são **nível avançado**:

| Parâmetro | Meta |
| :--- | :--- |
| Palavras no roteiro | **2.000 a 3.000 palavras** |
| Duração estimada | **15 a 25 minutos** |
| Narrador (`pt-BR`) | **Até 10% das palavras** (notas curtas de *portunglês*, falsos cognatos e contexto cultural) |
| Contraste britânico (`OLIVER\|en-GB`) | Presente em **todas** as aulas (1 a 3 contrastes diretos ou presença no diálogo) |

O validador estima a duração assim: narrador a 145 palavras/min, inglês normal a
150 palavras/min, inglês `[LENTO]` a 100 palavras/min, mais as pausas e 0,5 s
entre falas.

## 4. Regras de inglês (US vs. UK)

- **Variante principal: inglês americano (`en-US`).** Vocabulário e ortografia
  americanos nas falas de `EMMA` e `MARK` (*analyze, color, favor, prioritize,
  behavior, center, catalog, scheduled, gotten, vacation, line, outage,
  bandwidth, trunk, endpoint, vendor, rollout, fallback*).
- **Contraste britânico: `OLIVER` (`en-GB`).** Vocabulário, ortografia e estilo
  reais do Reino Unido (*analyse, colour, favour, prioritise, behaviour, centre,
  holiday, queue, diary, fortnight, whilst, amongst, keen, brilliant, sorted,
  straightforward, have got*, *collective nouns* no plural como *the team are*,
  *understatement* como *"with the greatest respect"* ou *"that's quite brave"*).
- **Só é regional o que é regional de fato.** Se um termo é igual nos EUA e no
  Reino Unido (ex.: *firewall*, *switch*, *BGP*, *Zero Trust*, *root cause*),
  diga isso explicitamente na tabela do apoio — nunca invente diferença falsa.
- **Toda regra com "always" ou "never" precisa ser verdadeira.** Se houver
  exceção relevante, mencione.
- **Precisão técnica:** nas Fases 2 e 3 (Módulos 4 a 10), todo conceito de redes,
  OT, cibersegurança, IA, finanças e governança deve refletir a prática real de
  engenharia e liderança.

## 5. Formato do apoio (1 página A4)

Limites estritos: **no máximo 350 palavras**, tabela com até **7 linhas de
dados** e 3 colunas, frases concisas. Os 5 títulos são exatamente estes, nesta
ordem:

```markdown
# Aula 001 — Título da aula

*Fase 1 · Módulo 1 — Nome do módulo*

## 📌 Resumo da regra

De 3 a 5 linhas com a síntese prática do tema do dia.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| item | forma americana | forma britânica |

## 💬 5 frases de ouro

1. **Sentence in English.** — Tradução natural em português.

## ⚠️ Alerta de portunglês

- ❌ *erro típico* → ✅ **forma natural**: explicação em uma linha.

## ✍️ Mini-treino

1. Pergunta rápida.
2. Pergunta rápida.
3. Pergunta rápida.

**Gabarito:** 1) resposta · 2) resposta · 3) resposta
```

- As 5 frases de ouro saem diretamente do roteiro.
- O alerta de portunglês traz 1 ou 2 erros comuns de brasileiros de nível
  intermediário/avançado.
- O mini-treino tem exatamente 3 questões (reescrever, escolher nuance ou
  traduzir/responder) com a linha `**Gabarito:**` no rodapé.
- Sem imagens e sem HTML.

## 6. Registro de conteúdo

Cada módulo registra em `_producao/registro/modulo-MM.md` (consolidado ao final
em `docs/REGISTRO_DE_CONTEUDO.md`) o resumo de cada aula:

- **Foco:** regra/conceito principal da aula.
- **Frases-chave:** 4 a 6 frases de destaque.
- **Vocabulário e expressões:** termos técnicos, *phrasal verbs* ou *collocations* novos.
- **EUA e Reino Unido:** principais contrastes da aula.
- **Léxico de áudio:** siglas ou termos críticos para pronúncia no TTS.

## 7. Conferência antes de entregar

1. `python tools/curso.py validar NNN` retornando `0 erro(s), 0 aviso(s)`.
2. Inglês revisado: naturalidade, ortografia US vs. UK correta em cada voz,
   ausência de "textbook English" artificial.
3. Gabarito do mini-treino conferido com as perguntas.
4. Nenhum exemplo em inglês na boca do narrador.
5. `python tools/curso.py indice` para atualizar `aulas.json`.
