# Aula 054 — Threat Intelligence e MITRE ATT&CK for ICS: descrevendo TTPs, IoCs e movimento lateral

*Fase 2 · Módulo 6 — Troubleshooting, Operações e Gestão de Crises*

## 📌 Resumo da regra

Separe **IoCs** (evidência passada: hash, IP, domínio), **IoAs** (intenção ao vivo) e **TTPs** (comportamento durável no topo da *Pyramid of Pain*). Em OT, mapeie **MITRE ATT&CK for ICS** (*Discovery, Lateral Movement, Inhibit Response Function*) e use linguagem calibrada de confiança na atribuição.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Termos-chave | *TTPs, IoCs, dwell time* | igual |
| Framework | *ATT&CK for ICS, STIX* | igual |
| Grafia | *behavior, analyze, program* | *behaviour, analyse, programme* |
| Anonimização | *anonymization* | *anonymisation* |
| Atribuição | *medium confidence* | *realistic possibility* |
| Parceiro | *ISAC / threat feed* | *sector intelligence exchange* |

## 💬 5 frases de ouro

1. **Blocking an IP or file hash buys you hours, whereas disrupting an adversary's TTPs forces them to retool their campaign.** — Bloquear um IP ou hash rende horas; quebrar TTPs força o atacante a refazer a campanha.
2. **The actor attempted lateral movement across the flat VLAN using living-off-the-land binaries and cached credentials.** — O ator tentou movimento lateral na VLAN plana com ferramentas nativas e credenciais em cache.
3. **We observed read-only Modbus discovery with zero unauthorized command messages sent to the controllers.** — Houve descoberta Modbus somente leitura, sem comandos não autorizados aos controladores.
4. **Historical logs confirm a dwell time of roughly forty-two hours between physical insertion and containment.** — Os logs confirmam tempo de permanência de cerca de 42 horas até a contenção.
5. **Based on observed behaviour, it remains a realistic possibility that a secondary access path exists elsewhere in the facility.** — Pelo comportamento observado, há possibilidade realista de haver outro acesso na planta.

## ⚠️ Alerta de portunglês

- ❌ Misturar *IoC* com *TTP* → ✅ **IoC é vestígio trocável; TTP é padrão comportamental**.
- ❌ Cravar autoria de país/grupo sem prova → ✅ **assess with low-to-medium confidence / realistic possibility**.

## ✍️ Mini-treino

1. Diferença entre *IoC*, *IoA* e *TTP*?
2. O que é *dwell time*?
3. Por que *read-only discovery* difere de *unauthorized command message*?

**Gabarito:** 1) Passado, tempo real e comportamento · 2) Tempo infiltrado antes da detecção · 3) Leitura mapeia rede; comando altera processo físico.