# Aula 051 — Troubleshooting ao vivo: latência, perda de pacotes, jitter, capturas de pacotes e root cause preliminar

*Fase 2 · Módulo 6 — Troubleshooting, Operações e Gestão de Crises*

## 📌 Resumo da regra

Em *troubleshooting* ao vivo, quantifique **sintomas** (*latency, packet loss, jitter* contra um *baseline*) antes de concluir. Confirme **NTP sync** e contadores físicos antes de interpretar o **pcap**. Nomeie sempre como *preliminary root cause* ou *leading hypothesis* até haver prova fechada.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Termos-chave | *latency, jitter, packet loss* | igual |
| Causa raiz | *root cause, pcap* | igual |
| Queda breve | *packet loss, flapping* | *packet drop, blip* |
| Grafia técnica | *analyze, utilization* | *analyse, utilisation* |
| Checar coerência | *line up, verify* | *tally* |
| Hipótese cautelosa | *leading hypothesis* | *working hypothesis* |

## 💬 5 frases de ouro

1. **We are seeing intermittent packet loss of four percent alongside round-trip latency jumping to one hundred and forty milliseconds.** — Perda intermitente de 4% com latência subindo para 140 ms.
2. **Average utilization hides microbursts that briefly overflow shallow egress buffers on the switch.** — A média esconde microbursts que estouram buffers de saída.
3. **The pcap shows a burst of TCP retransmissions and duplicate acknowledgments immediately preceding every timeout.** — A captura mostra retransmissões TCP e DUP ACKs antes de cada timeout.
4. **Our leading hypothesis is egress queue congestion, pending verification of the source port mapping.** — Nossa hipótese principal é fila de saída congestionada, pendente de checagem da porta.
5. **Whilst bandwidth utilisation looks modest, let us confirm the timestamps tally before unpicking the trace.** — Embora o uso pareça baixo, vamos confirmar se os horários batem antes de dissecar o trace.

## ⚠️ Alerta de portunglês

- ❌ *"The root cause is the switch"* cedo demais → ✅ **preliminary root cause / leading hypothesis**.
- ❌ *"The network is slow"* vago → ✅ **quantificar baseline, pico, jitter e perda**.

## ✍️ Mini-treino

1. Por que 18% de uso médio ainda pode perder pacotes?
2. O que confirmar antes de cruzar logs de switch e historian?
3. Equivalente britânico para "bater / coincidir" nos horários?

**Gabarito:** 1) *Microbursts* estouram o buffer de saída · 2) *NTP sync* · 3) *Tally*.