# Aula 043 — Monitoramento passivo de tráfego OT, packet mirroring, baseline comportamental e triagem de anomalias

## Bloco 1 — Conceito do dia

[EMMA|en-US] Welcome to lesson forty-three. Once you have mapped zones and built a safe OT inventory, the next question is simple: how do you know when something abnormal is happening on the wire without touching a single PLC?

[EMMA|en-US] The answer is passive OT traffic monitoring. Instead of sending probing packets into fragile control loops, sensors sit quietly out of band, listen to copied traffic, inspect industrial protocols deeply, and flag unexpected behavior.

[EMMA|en-US] Today we master four technical pillars and the exact English senior engineers use to debate them: SPAN port mirroring versus hardware network TAPs, behavioral baselining, anomaly triage, and preventing alert fatigue between the plant floor and the SOC.

[NARRADOR|pt-BR] Em reuniões técnicas internacionais, confundir espelhamento de porta no switch com um equipamento físico dedicado custa caro na conversa de orçamento. Entender os compromissos de desempenho e segurança ajuda você a defender o desenho certo.

[EMMA|en-US] Notice how all of this ties directly to availability. A monitoring project succeeds only when plant engineers trust its alerts and when collection gear adds zero risk to deterministic industrial communications.

## Bloco 2 — Exemplos e contraste

[EMMA|en-US] Start with how traffic reaches your passive sensor. You have two primary options: packet mirroring using a switch SPAN port, or inserting a dedicated hardware network TAP.

[EMMA|en-US] A SPAN port copies frames in software inside an existing switch. It costs zero extra hardware and works well for quick visibility, yet under heavy traffic spikes the switch CPU can silently drop mirrored packets.

[EMMA|en-US] By contrast, a hardware network TAP sits inline passively on copper or fiber, splitting a clean, full-duplex copy of traffic straight off the wire without loading the switch.

[EMMA|en-US] Hear how cleanly an architect summarizes that trade-off.

[EMMA|en-US] [LENTO] SPAN ports are fine for opportunistic visibility, yet critical control conduits warrant a properly sized hardware TAP to keep capture loss near zero.

[EMMA|en-US] Now move to behavioral baselining. Industrial networks are wonderfully predictable compared to office Wi-Fi. The same HMIs poll the same PLCs on tight, repeating intervals, using known protocols and specific function codes.

[EMMA|en-US] During the learning phase, your monitoring tool builds a baseline of normal traffic: who talks to whom, when, how often, and which commands are expected, such as read requests versus write commands or firmware downloads.

[EMMA|en-US] Listen to how Mark describes a baseline deviation in real plant language.

[EMMA|en-US] Our baseline expects read-only polling from the historian every two seconds, so a sudden Modbus write command from an unknown laptop at three in the morning stands out immediately.

[EMMA|en-US] That brings us to anomaly triage. Not every anomaly is a cyberattack. Sometimes a technician connects an engineering laptop for an authorized logic change, or a historian backfills buffered data after a brief link blip.

[EMMA|en-US] Good triage distinguishes benign maintenance noise from real indicators of compromise, like unauthorized PLC mode changes, new rogue MAC addresses, unexpected external DNS queries, or lateral movement across conduits.

[OLIVER|en-GB] Right, and watch the spelling and phrasing shifts on global SOC calls. In London we write "analyse", "behavioural", and "grey area", whilst our Austin colleagues write "analyze", "behavioral", and "gray area".

[OLIVER|en-GB] Beyond spelling, pay attention to how we discuss noisy alerts and tuning. In the UK, you will often hear "spurious alerts" alongside "false positives", and "straight away" where Americans say "right away".

[OLIVER|en-GB] We need to suppress the spurious alerts triggered by Friday maintenance windows, whilst ensuring we do not accidentally mask genuine unauthorised firmware downloads.

[EMMA|en-US] Spot-on phrasing from Oliver. Catch that vital nuance: tuning out noise is essential to avoid alert fatigue, yet suppressing an entire asset blindly creates dangerous blind spots.

[EMMA|en-US] In Austin, I frame that balance like this:

[EMMA|en-US] Let's tune out expected maintenance chatter by cross-referencing approved change tickets, without weakening detection on high-risk write commands.

[OLIVER|en-GB] Exactly. And let us be clear on one more shared rule across the US and the UK: the core hardware terms, SPAN port, packet mirroring, network TAP, and full-duplex, stay completely identical in both dialects.

[NARRADOR|pt-BR] Outra armadilha sutil é chamar todo alerta fora do padrão de ataque. Na triagem profissional, primeiro se classifica o evento como anomalia, valida-se o contexto operacional com o pessoal de planta e só então se escala como incidente.

[EMMA|en-US] Remember that word choice: "anomaly" means unexpected deviation; "incident" means confirmed or strongly suspected security event impacting confidentiality, integrity, or availability. Never cry wolf to plant leadership with unverified anomalies.

[EMMA|en-US] One more sharp pair for your vocabulary: passive deep packet inspection and baseline drift. Unlike generic IT firewalls, OT sensors parse industrial payloads safely out of band to spot subtle changes in polling rates or register values.

[OLIVER|en-GB] And remember, after a major turnaround or controller upgrade, the normal pattern shifts. We should formally re-baseline that conduit so expected new traffic does not trigger spurious alerts for weeks on end.

[EMMA|en-US] Great call. Re-baselining deliberately inside change control keeps signal high and blind spots zero across every shift.

## Bloco 3 — Diálogo

[EMMA|en-US] Let's jump into a live triage review. An alert popped overnight on the Midwest plant sensor. Mark knows the floor, Oliver brings SOC governance perspective from London, and Emma keeps the technical facts sharp.

[EMMA|en-US] Thanks for hopping on early. At two fifteen this morning, our passive sensor flagged an anomaly on the blending conduit: an unexpected engineering workstation sent a write command to PLC four.

[MARK|en-US] Hang on, let me check our overnight shift log. Nobody was scheduled for logic changes on blending at two in the morning. Could it be a historian backfill after a link glitch?

[EMMA|en-US] Unlikely. Historian traffic uses read-only polling on a known IP. This packet came from a MAC address that wasn't in our thirty-day baseline, and it attempted a stop command before disconnecting.

[OLIVER|en-GB] That moves squarely out of the grey area of benign noise. Before we jump to conclusions, though, are we certain our SPAN port did not drop frames during the spike? I would like to see the full packet capture around that timestamp.

[MARK|en-US] Good point. We switched the blending core trunk to an optical TAP last quarter, so we have every frame cleanly captured. Wait a second, I see a work order comment from a night contractor diagnosing a clogged valve.

[EMMA|en-US] Wait, did the contractor plug directly into the cabinet switch instead of using the approved jump host?

[MARK|en-US] Looks like it. No malicious payload, just an unauthorized laptop touching a live controller without change approval. Still a huge policy miss, and thank goodness the sensor caught it right away.

[OLIVER|en-GB] Quite. Technically it is not an intrusion, yet operationally it is an unmanaged rogue endpoint issuing write commands. I would log it as a high-priority policy violation rather than closing it as a mere false positive.

[EMMA|en-US] Agreed. Let's preserve the pcap, brief the maintenance lead so the team understands why cabinet ports matter, and review port security on those spare switch ports next sprint.

[OLIVER|en-GB] Brilliant. And let us verify whether the SOC playbooks currently distinguish an unauthorised contractor laptop from genuine benign chatter. Tuning that distinction properly keeps alert fatigue down whilst protecting our critical conduits.

[MARK|en-US] Makes complete sense. I will also update the asset inventory with the port label and confirm the contractor's laptop gets pulled off the floor right away.

[MARK|en-US] Quick question before we drop: once we upgrade those spare switch ports and finalize the blending PLC firmware next month, should we put the sensor back into learning mode?

[OLIVER|en-GB] Good shout, Mark. Schedule a controlled re-baseline during the approved window so the sensor absorbs the legitimate new polling profile without muting alerts on unexpected writes.

[EMMA|en-US] Agreed. Lock the change ticket ID right alongside that re-baseline record so audit sees exactly why the profile shifted and who signed off on it.

[EMMA|en-US] Pause and notice four executive habits in that call.

[EMMA|en-US] First, Emma refused to call the alert an attack before validating evidence. She stated the exact facts: new MAC address, unexpected write command, off-hours timestamp.

[EMMA|en-US] Second, catch how Oliver asked about visibility integrity: "are we certain our SPAN port did not drop frames during the spike?" Good engineers always verify their telemetry before concluding nothing else happened.

[EMMA|en-US] Third, look at the distinction between "false positive" and "high-priority policy violation". Calling an unauthorized contractor laptop a false positive teaches the SOC to ignore future risky connections.

[EMMA|en-US] Fourth, notice "preserve the pcap" and "port security on spare switch ports". Every alert review should end with a concrete preventive takeaway, not just closing the ticket.

[NARRADOR|pt-BR] Repare como Mark usou uma expressão excelente ao dizer que não havia código malicioso, mas ainda assim era uma falha grave de política operacional. Em cibersegurança industrial, erro humano não autorizado também merece registro formal e correção.

[EMMA|en-US] Let's replay Oliver's triage conclusion so the precise wording sticks in your ear.

[OLIVER|en-GB] Quite. Technically it is not an intrusion, yet operationally it is an unmanaged rogue endpoint issuing write commands. I would log it as a high-priority policy violation rather than closing it as a mere false positive.

[EMMA|en-US] Agreed. Let's preserve the pcap, brief the maintenance lead so the team understands why cabinet ports matter, and review port security on those spare switch ports next sprint.

## Bloco 4 — Treino ativo

[EMMA|en-US] Eight high-precision phrases for shadowing. Repeat out loud in every pause, first slow, then natural.

[EMMA|en-US] Phrase one. Weighing SPAN ports versus hardware TAPs.

[EMMA|en-US] [LENTO] SPAN ports are fine for opportunistic visibility, yet critical conduits warrant a properly sized hardware TAP.

[PAUSA 6s]

[EMMA|en-US] SPAN ports are fine for opportunistic visibility, yet critical conduits warrant a properly sized hardware TAP.

[PAUSA 6s]

[EMMA|en-US] Phrase two. Highlighting SPAN packet drop risk.

[EMMA|en-US] [LENTO] Under heavy traffic spikes, a switch CPU can silently drop mirrored packets on a SPAN port.

[PAUSA 6s]

[EMMA|en-US] Under heavy traffic spikes, a switch CPU can silently drop mirrored packets on a SPAN port.

[PAUSA 6s]

[EMMA|en-US] Phrase three. Explaining behavioral baselining.

[EMMA|en-US] [LENTO] Our baseline expects read-only polling every two seconds, so unexpected write commands stand out immediately.

[PAUSA 6s]

[EMMA|en-US] Our baseline expects read-only polling every two seconds, so unexpected write commands stand out immediately.

[PAUSA 6s]

[EMMA|en-US] Phrase four. Avoiding premature panic during triage.

[EMMA|en-US] [LENTO] An anomaly is not automatically an attack; we verify operational context with plant engineering first.

[PAUSA 6s]

[EMMA|en-US] An anomaly is not automatically an attack; we verify operational context with plant engineering first.

[PAUSA 6s]

[EMMA|en-US] Phrase five. Tuning alerts without creating blind spots.

[EMMA|en-US] [LENTO] Let's suppress expected maintenance chatter without weakening detection on high-risk write commands.

[PAUSA 6s]

[EMMA|en-US] Let's suppress expected maintenance chatter without weakening detection on high-risk write commands.

[PAUSA 6s]

[EMMA|en-US] Phrase six. Handling unauthorized non-malicious activity.

[EMMA|en-US] [LENTO] Rather than dismissing this as a false positive, let's log it as a high-priority policy violation.

[PAUSA 6s]

[EMMA|en-US] Rather than dismissing this as a false positive, let's log it as a high-priority policy violation.

[PAUSA 6s]

[EMMA|en-US] Phrase seven. Questioning telemetry completeness.

[EMMA|en-US] [LENTO] Before closing the ticket, verify the packet capture shows zero dropped frames around that timestamp.

[PAUSA 6s]

[EMMA|en-US] Before closing the ticket, verify the packet capture shows zero dropped frames around that timestamp.

[PAUSA 6s]

[EMMA|en-US] Phrase eight. Oliver's UK phrasing on tuning alerts.

[OLIVER|en-GB] [LENTO] We must suppress spurious maintenance alerts whilst keeping full visibility into unauthorised firmware changes.

[PAUSA 6s]

[OLIVER|en-GB] We must suppress spurious maintenance alerts whilst keeping full visibility into unauthorised firmware changes.

[PAUSA 6s]

[EMMA|en-US] Crisp and confident. Every phrase here mirrors real SOC-to-OT conversations across global plants.

## Bloco 5 — Desafio rápido

[EMMA|en-US] Three fast scenarios. Speak your answer aloud during the pause, then check our model phrasing.

[EMMA|en-US] Challenge one. A manager asks why you budgeted for optical hardware TAPs instead of just turning on free SPAN ports on the core switches. Explain the trade-off clearly.

[PAUSA 7s]

[EMMA|en-US] Free SPAN ports work for light visibility, yet switch CPUs can drop mirrored frames under load. Optical TAPs provide full-duplex capture with minimal drop risk and zero load on critical conduits.

[EMMA|en-US] Challenge two. A junior SOC analyst closes an unauthorized night-shift contractor laptop alert as a false positive because there was no malware. Correct them constructively.

[PAUSA 7s]

[EMMA|en-US] Even without malicious code, an unmanaged laptop issuing write commands is a serious risk. Let's reclassify it as a high-priority policy violation, not a false positive.

[EMMA|en-US] Challenge three. Explain briefly how you reduce alert fatigue during Friday maintenance windows without creating blind spots.

[PAUSA 7s]

[OLIVER|en-GB] Cross-reference spurious alerts with approved change tickets to suppress expected noise, whilst never silencing detection on high-risk firmware downloads or write commands.

[EMMA|en-US] Quick recap. Monitor OT passively via SPAN ports for convenience or hardware TAPs for dependable full-duplex capture on critical links. Build a behavioral baseline, verify operational context during triage, and tune out scheduled noise without blinding yourself to risky commands.

[EMMA|en-US] In lesson forty-four, we solve the exact problem our night contractor just exposed: Secure Remote Access and Privileged Access Management, controlling external vendors cleanly without blocking urgent maintenance. See you there.

[MARK|en-US] Keep watching those captures, see you next time.

[OLIVER|en-GB] Cheers, catch you soon.
