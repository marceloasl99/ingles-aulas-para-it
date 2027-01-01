# Registro de decisões do projeto

Este arquivo documenta as decisões tomadas para o curso **Inglês Avançado em
Áudio para IT/OT**, criado nos mesmos moldes estruturais do projeto de espanhol
(`C:\0_Projetos\espanhol`), porém adaptado para nível exclusivamente avançado.

Data: 01/01/2027.

---

## Decisões aprovadas

### D1. Foco exclusivo em nível avançado (100 aulas)
Os níveis básico e intermediário foram intencionalmente ignorados. O curso tem
**100 aulas** organizadas em **10 módulos** e **3 trilhas avançadas**:
- **Fase 1 (Aulas 001–030):** Precisão & Fluência (B2+ / C1) — pronúncia real,
  gramática avançada, *phrasal verbs*, *collocations*, falsos cognatos e diplomacia.
- **Fase 2 (Aulas 031–070):** Engenharia IT/OT & Cibersegurança (C1) — redes,
  Purdue/OT, ISA/IEC 62443, *war room*, *post-mortems* e comunicação assíncrona.
- **Fase 3 (Aulas 071–100):** IA, Liderança & Boardroom (C1–C2) — IA industrial,
  governança, finanças/ROI, negociação intercultural, objeções e apresentação final.

### D2. Proporção regional: 80% EUA (`en-US`) / 20% Reino Unido (`en-GB`)
Equivalente direto ao 80% Argentina / 20% Espanha do curso de espanhol. O inglês
americano é a base pela predominância em tecnologia e cibersegurança; o inglês
britânico (Oliver) aparece em todas as aulas para preparar o aluno para times
europeus, *understatement* e diferenças reais de vocabulário, fonética e gramática.

### D3. Elenco fixo de 4 vozes
- **`[NARRADOR|pt-BR]` (Dora):** até 10% do roteiro, em português, para alertas
  curtos de *portunglês* e contexto cultural.
- **`[EMMA|en-US]` (Emma):** arquiteta sênior americana; conduz todas as aulas
  em inglês e lidera o *shadowing*.
- **`[MARK|en-US]` (Mark):** engenheiro de automação OT americano; segunda voz
  americana nos diálogos técnicos.
- **`[OLIVER|en-GB]` (Oliver):** consultor principal britânico (Londres);
  traz contrastes `en-GB` e cenas globais.

### D4. Mesmo formato de roteiro, apoio, validador e player web
Mantém-se exatamente o contrato de 4 tipos de linha no roteiro, 5 blocos em
ordem fixa, 15 a 25 minutos (2.000 a 3.000 palavras), folha de apoio de até 350
palavras (1 página A4 imprimível) e player HTML/CSS/JS puro sem dependências,
responsivo para celular e modo escuro, com fonte local Barlow (licença OFL).

### D5. Motor de áudio preparado para Kokoro + Qwen3-TTS
Assim como no curso de espanhol, o roteiro é a fonte da verdade e o gerador
`tools/audio.py` suporta:
- **Kokoro (`kokoro-v1.0`):** `pf_dora` (`pt-br`) para Dora, além de opções
  excelentes em inglês (`af_heart` / `af_bella`, `am_michael`, `bm_george`!)
  para geração rápida até mesmo só em CPU;
- **Qwen3-TTS (`1.7B-Base`):** clonagem zero-shot de gravações de referência
  (`vozes/qwen/emma.wav`, `mark.wav`, `oliver.wav`) para naturalidade máxima;
- **Gemini TTS (`--motor gemini`):** fallback opcional com vozes `en-US` e
  `en-GB`.

### D6. Só o MP3 final é guardado fora do Git
Os áudios (`modulo-MM/aula-NNN.mp3`, 128 kbps mono, 44,1 kHz, -19 LUFS) não
entram no repositório. O endereço fica em `config.json`.

### D7. Rótulos B2+ / C1–C2 e revisão por falante nativo
Os rótulos indicam o nível do conteúdo. As 100 aulas somam cerca de 30 horas de
áudio guiado e pedem prática ativa externa. Como no projeto de espanhol, os
roteiros gerados por modelo se beneficiam de revisão posterior por falantes
nativos (`en-US` e `en-GB`).
