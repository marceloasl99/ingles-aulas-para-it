# Aula 042 — Defesa em profundidade e inventário de ativos OT: visibilidade sem derrubar o chão de fábrica

*Fase 2 · Módulo 5 — Cibersegurança Industrial, Identidade e Defesa*

## 📌 Resumo da regra

**Defense in depth** empilha camadas independentes (física, perímetro, segmentação, host e monitoramento). Como varredura ativa agressiva pode travar CLPs legados (*watchdog timeout*), prefira descoberta segura: **monitoramento passivo**, tabelas **ARP/CAM** offline, arquivos de projeto CLP e **cabinet walkdowns** em parada programada, atualizando via *change control*.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Brownfield / greenfield | igual | igual |
| Defesa em profundidade | *defense in depth* | *defence in depth* |
| Inventário / catálogo | *asset catalog / inventory* | *asset register / catalogue* |
| Chão de fábrica | *plant floor* | *shop floor* |
| Duas semanas | *two weeks* | *fortnight* |
| Alerta suave contra risco | *hold off on probing* | *feels a touch optimistic* |

## 💬 5 frases de ouro

1. **A single perimeter firewall is a single point of failure; defense in depth stacks independent layers.** — Um único firewall falha; empilhe camadas independentes.
2. **Running an aggressive active scan against legacy PLCs can freeze their communication modules and halt production.** — Varreduras ativas travam CLPs legados e param a linha.
3. **Let's combine passive monitoring, offline switch tables, PLC project files, and physical cabinet walkdowns.** — Combine passivo, tabelas, projetos CLP e vistorias.
4. **We are not blocking visibility; we are sequencing discovery so the plant stays safely online.** — Sequenciamos a descoberta para manter a planta ativa.
5. **Without tying updates into change control, any asset inventory goes stale within a couple of weeks.** — Sem controle de mudanças, inventários caducam rápido.

## ⚠️ Alerta de portunglês

- ❌ *active scan is prohibited* → ✅ **avoid active scanning on live legacy gear**.
- ❌ *stay old* → ✅ **go stale** (desatualizar-se).

## ✍️ Mini-treino

1. Quais quatro fontes substituem varredura ativa?
2. Por que lista só de IPs não basta em OT?
3. O que significa *goes stale within a fortnight*?

**Gabarito:** 1) Monitoramento passivo, tabelas ARP/CAM, projetos CLP e *cabinet walkdowns* · 2) Falta firmware, criticidade, zona e status de backups · 3) Fica desatualizado em duas semanas.
