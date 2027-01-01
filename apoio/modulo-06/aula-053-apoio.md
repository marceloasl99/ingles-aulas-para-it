# Aula 053 — Contenção e erradicação de incidentes: isolando segmentos OT com segurança operacional

*Fase 2 · Módulo 6 — Troubleshooting, Operações e Gestão de Crises*

## 📌 Resumo da regra

Em OT, **segurança física vem antes**. Priorize contenção lógica (*clamp conduits, deny ACL*) sem derrubar sistemas **SIS** ou *fail-safe*. Preserve evidência volátil antes de formatar, erradique persistência com *golden images* e só reabra acessos após **recovery gates** verificados.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Termos-chave | *containment, eradication* | igual |
| Raio de impacto | *blast radius* | igual |
| Isolar segmento | *quarantine the zone* | *ring-fence the zone* |
| Dupla checagem | *defense in depth* | *belt-and-braces* |
| Artefato / minimizar | *artifact, minimize* | *artefact, minimise* |
| Não precipitar | *don't jump the gun* | *don't jump the gun* |

## 💬 5 frases de ouro

1. **Let's enact logical containment by clamping outbound conduits at the industrial DMZ first.** — Vamos conter logicamente restringindo túneis de saída na DMZ industrial primeiro.
2. **Never yank an uplink without confirming the safety instrumented system remains completely independent.** — Nunca puxe um uplink sem confirmar que o SIS segue independente.
3. **We will execute a controlled hold at end of batch rather than forcing an emergency stop mid-cycle.** — Faremos parada controlada ao fim do lote, sem emergência no meio do ciclo.
4. **Hold off on wiping the workstation until we capture volatile memory and pull a read-only forensic image.** — Espere antes de formatar até capturar memória volátil e imagem forense somente leitura.
5. **Let us ring-fence level two right away for belt-and-braces containment, without jumping the gun on wiping forensic artefacts.** — Vamos cercar o nível 2 com dupla segurança, sem apressar a limpeza dos artefatos.

## ⚠️ Alerta de portunglês

- ❌ Traduzir *contain* por "parar a fábrica toda" → ✅ **conter logicamente preservando controle local**.
- ❌ Trocar senhas antes de subir a máquina limpa → ✅ **evitar auto-bloqueio; rotacionar após o corte**.

## ✍️ Mini-treino

1. Diferença entre *containment* e *eradication*?
2. Por que não formatar a EWS imediatamente?
3. O que significa *belt-and-braces*?

**Gabarito:** 1) Isolar/frear vs. remover persistência e reconstruir · 2) Perde-se memória volátil e evidência forense · 3) Proteção redundante/dupla checagem.