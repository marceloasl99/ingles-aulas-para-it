# Aula 032 — Switching avançado: VLANs, trunking, Spanning Tree, PoE, QoS e congestionamento de enlaces

*Fase 2 · Módulo 4 — Redes Corporativas, Industriais e Chão de Fábrica*

## 📌 Resumo da regra

Em switching avançado, precisão evita paradas em cascata. Separe erro físico (*CRC errors*) de congestionamento de fila (*output queue drops*). Em *trunks*, use *append* (nunca sobrescreva a lista de VLANs); ative *BPDU guard* na borda; valide folga real (*headroom*) de PoE; e lembre: QoS não cria banda, apenas gerencia contenção.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| VLAN, trunking, STP, PoE, QoS | igual | igual |
| Sala de switches | *IDF / wiring closet* | *comms room / cabinet* |
| Ortografia de prioridade | *prioritize / behavior* | *prioritise / behaviour* |
| Avaliação de risco | *leaves the floor exposed* | *is rather brave* |
| Fechamento | *sounds like a plan* | *completely sorted* |

## 💬 5 frases de ouro

1. **Never replace the allowed VLAN list on a live trunk; append the new VLAN and verify tagged traffic immediately.** — Nunca sobrescreva a lista; acrescente a VLAN e valide.
2. **Enable BPDU guard on every edge port and root guard on uplinks facing downstream switches.** — Ative BPDU guard na borda e root guard nos uplinks.
3. **Check the remaining PoE budget so existing access points do not brown out under peak load.** — Cheque a folga PoE para APs não reiniciarem.
4. **Policing drops excess traffic hard, while shaping buffers bursts to smooth the stream over time.** — *Policing* descarta excesso; *shaping* enfileira rajadas.
5. **Clean CRC counters tell us the fiber is healthy; packet loss is coming from output queue drops during microbursts.** — CRC limpo indica fibra boa; perda vem da fila.

## ⚠️ Alerta de portunglês

- ❌ *"QoS gives more bandwidth"* → ✅ ***QoS prioritizes critical traffic during congestion***.
- ❌ *"fell off energy"* → ✅ ***browned out and rebooted*** (falta de potência).

## ✍️ Mini-treino

1. Diferencie *policing* e *shaping*.
2. Por que não sobrescrever VLANs num *trunk*?
3. O que significa *"is rather brave"*?

**Gabarito:** 1) Descarta vs. armazena em *buffer* · 2) Risco de derrubar VLANs ativas · 3) Aviso educado de ação arriscada.
