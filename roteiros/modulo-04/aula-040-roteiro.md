# Aula 040 — Revisão prática do Módulo 4: Chamado urgente por queda de comunicação em linha de produção

## Bloco 1 — Conceito do dia

[EMMA|en-US] Welcome to lesson forty, our capstone review for Module Four on corporate networks, industrial networks, and the plant floor.

[EMMA|en-US] Everything we practiced across routing, switching, firewalls, the Purdue Model, industrial protocols, engineering workstations, and high availability now collides inside one realistic scenario: an urgent call because a production line just lost communication.

[EMMA|en-US] On real outage calls, the strongest engineers are not the ones who talk fastest or guess wildly. They stay structured, separate facts from assumptions, and narrate every diagnostic layer cleanly so nobody panics or makes a blind change.

[EMMA|en-US] Today you will hear how Mark from the Midwest plant, Oliver from London, and I triage a sudden communication drop on Line Three without guessing and without risking physical safety.

[NARRADOR|pt-BR] Na revisão de hoje, o foco é juntar todo o vocabulário de redes corporativas e industriais sob pressão. O erro mais comum de quem trava nessas chamadas é misturar perda de monitoramento com parada real do processo físico.

[EMMA|en-US] Keep one golden sequence in mind throughout this episode: confirm operational impact first, verify Layer Two switching and protocols, inspect routing and firewall boundaries, and only then approve a controlled fix.

## Bloco 2 — Exemplos e contraste

[EMMA|en-US] Let's sharpen the exact diagnostic phrases that keep an urgent OT call crisp and disciplined.

[EMMA|en-US] First, separating supervisory visibility from local machine control. When an HMI freezes, stakeholders often shout that the entire line is down. A senior engineer clarifies immediately.

[EMMA|en-US] [LENTO] The PLCs are still running locally in automatic mode, yet SCADA has lost polling and the HMI screens are showing stale values.

[EMMA|en-US] Second, describing switching and trunk faults cleanly. Remember how VLAN mismatches, Spanning Tree topology changes, or aggressive QoS misconfigurations silently choke real-time links without pulling a physical cable.

[EMMA|en-US] Listen to how we isolate a Layer Two suspect in one sentence.

[EMMA|en-US] We are seeing repeated Spanning Tree topology changes on the uplink trunk, which is flushing the MAC table and causing intermittent packet loss on our PROFINET VLAN.

[EMMA|en-US] Third, calling out protocol timeouts and industrial traffic sensitivity. Corporate web traffic tolerates a brief hiccup. Deterministic control traffic does not.

[EMMA|en-US] Because EtherNet IP and Modbus TCP sessions operate under tight timeout thresholds, even a two-second failover glitch can drop the active polling session and trigger alarms.

[EMMA|en-US] Fourth, inspecting Purdue boundaries, firewalls, and SD-WAN resilience. Before blaming the WAN provider or BGP route convergence, verify whether the fault sits inside the plant, at the industrial DMZ, or out on the wide area link.

[EMMA|en-US] Notice our historian buffer stayed intact and remote sites over SD-WAN remain reachable, which points away from an external routing outage and straight toward the local firewall or Level Three point five conduit.

[EMMA|en-US] Fifth, holding the line on legacy engineering workstations and unapproved changes. Always ask what changed right before the drop, whether an ACL rule, a NAT translation, or a manual PLC download.

[EMMA|en-US] Let's pause and pull in Oliver from London for the transatlantic wording contrasts you will hear during a major network fault.

[OLIVER|en-GB] Right, and from the London office, notice a few genuine differences when global teams jump onto a plant incident bridge.

[OLIVER|en-GB] In both America and the United Kingdom, engineers say unplanned downtime or unscheduled outage, and plant floor or shop floor; a clear lexical contrast is troubleshooting versus fault-finding.

[OLIVER|en-GB] You will also hear us call active debugging fault-finding rather than troubleshooting, and in written reports we spell fibre, prioritisation, stabilise, and analyse the British way.

[OLIVER|en-GB] That said, technical nouns such as VLAN, trunk port, Spanning Tree, Modbus, OPC UA, PROFINET, and root cause are identical in both regions, so never invent regional splits where none exist.

[OLIVER|en-GB] Finally, listen for plural verbs with collective nouns and measured British caution on live calls. I might say: the plant team have got a spare fibre uplink staged, yet I am slightly reluctant to fail over the firewall until we check the recent change log.

[EMMA|en-US] Catch that tone from Oliver. "Slightly reluctant" means do not touch that firewall yet. In Austin, I would simply state it head-on.

[EMMA|en-US] Hold off on failing over the firewall until we verify whether an unapproved ACL change pushed right before the outage.

[NARRADOR|pt-BR] Repare nesse detalhe cultural decisivo durante incidentes: quando o colega britânico diz estar apenas levemente relutante em acionar uma mudança, ele está sinalizando um freio firme. Em chamadas globais, respeitar essa cautela evita derrubar uma segunda linha.

## Bloco 3 — Diálogo

[EMMA|en-US] Now listen to the full urgent call. Mark calls Austin from the Midwest plant about Line Three losing communication, and Oliver joins from London because his regional plant uses the exact same reference topology. Listen at natural speed.

[MARK|en-US] Emma, Oliver, thanks for picking up right away. We just got paged on Line Three. The operators report that HMI screens froze five minutes ago and SCADA stopped updating tags.

[EMMA|en-US] Take a breath, Mark, and confirm operational safety first. Are the PLCs still controlling the line safely, or did the equipment trip into a stopped state?

[MARK|en-US] Good news on safety. I checked the local cabinet indicator, and the PLCs are still holding the cycle safely in automatic mode. It looks like a pure communication drop between Level Two and Level Three, and our historian has a five-minute gap.

[OLIVER|en-GB] Understood. Before anyone starts rebooting switches on the shop floor, could you confirm whether the neighbouring packaging line on the same core ring is affected, or is it isolated strictly to Line Three?

[MARK|en-US] Line Four is completely clean, zero alarms. Both lines share the redundant core switches, yet Line Three feeds through its own dedicated zone on our shared active-passive industrial firewall pair into the Level Three point five DMZ.

[EMMA|en-US] Okay, that narrows the blast radius fast. Let's verify Layer Two first. Any PoE overload, port flaps, or Spanning Tree events on the Line Three access trunk?

[MARK|en-US] Pulling the switch logs now. No link-down events, zero CRC errors on the fiber uplink, and our QoS queue shows minimal utilization. Spanning Tree topology looks rock solid since last Sunday.

[OLIVER|en-GB] Brilliant, that helps rule out a cabling or trunking fault straight away. Have you checked whether an OPC UA session or a Modbus gateway timed out, or are we seeing drops at the firewall conduit itself?

[MARK|en-US] Let me test a ping and check the live firewall traffic log from my jump terminal. Wait a second. Ping reaches the gateway, yet OPC UA traffic on port forty-eight forty is hitting an explicit deny rule.

[EMMA|en-US] Hold on. Who pushed an ACL change to the industrial firewall during production hours? Mark, check the timestamp on that policy commit.

[MARK|en-US] Timestamp says zero nine forty-two, literally two minutes before the HMI screens froze. The commit note mentions tightening corporate WAN access ahead of the SD-WAN failover test, and it looks like the default NAT and egress rule got altered by mistake.

[OLIVER|en-GB] Ah, that explains everything. We saw a remarkably similar slip at our Leeds site a fortnight ago during a routing maintenance window. An automated policy template overwrote the explicit permit rule between the SCADA server and the historian conduit.

[EMMA|en-US] Classic change-control miss, zero window approval on an active line. Also double-check the legacy engineering workstation sitting in that cell. Did anyone connect to it or run a scan during that same minute?

[MARK|en-US] Checked the workstation lock log. Completely untouched since yesterday's shift handover. It really is just the firewall policy blocking the conduit.

[OLIVER|en-GB] In that case, I reckon the safest move is to roll back strictly to the last known-good firewall configuration rather than editing rules live whilst production is exposed. Have you got automated rollback enabled on the high-availability pair?

[MARK|en-US] We do. Let me verify the active-passive firewall pair will sync cleanly without breaking Line Four sessions. Actually, Emma, should I wait for the plant lead to authorize the rollback verbally?

[EMMA|en-US] Get verbal sign-off on this recorded bridge right now, notify the control room operators that screens may blink for two seconds, and execute the rollback on the primary policy set. Do not trigger a full appliance reboot.

[MARK|en-US] Plant lead gave verbal sign-off. Rolling back the firewall commit now. Five seconds. Ten seconds. Checking the policy hit counter. OPC UA port forty-eight forty is allowing traffic again.

[MARK|en-US] Wait, checking the HMI. Live tags are populating, alarms cleared, and the historian store-and-forward buffer is actively backfilling the missed five minutes. Zero unplanned downtime on Line Three.

[OLIVER|en-GB] Superb work, both of you. Once the dust settles, I suggest we enforce strict dual approval inside change management so corporate SD-WAN templates can never overwrite OT conduit policies again.

[EMMA|en-US] Agreed. And let's run a short post-incident check comparing BGP and SD-WAN failover paths to make sure the WAN team knows exactly where the IT boundary stops and the Purdue DMZ begins.

[MARK|en-US] Music to my ears. I will log the preliminary timeline and keep an eye on the historian backfill until everything catches up.

[EMMA|en-US] Let's pause and dissect four high-impact habits from that call.

[EMMA|en-US] First, notice how I anchored safety before troubleshooting. Asking whether the PLCs are still running safely in automatic mode prevents technicians from treating a blind screen like an emergency mechanical trip.

[EMMA|en-US] Second, hear how Mark isolated the blast radius cleanly. Comparing Line Three against Line Four on the shared core ring immediately narrowed the fault to a single industrial firewall conduit.

[EMMA|en-US] Third, notice how we ruled out switching layers systematically: Mark verified cabling, trunking, and Spanning Tree before Oliver and I moved up to application protocols or blamed the WAN.

[EMMA|en-US] Fourth, hear the disciplined recovery language: roll back strictly to the last known-good configuration instead of patching live rules under pressure, notify operators before flipping state, and verify the historian buffer backfills cleanly.

[NARRADOR|pt-BR] Note também o vocabulário preciso para não criar alarme falso em relatórios: dizer apenas que o sistema caiu soa amador. Especificar que houve perda de comunicação entre dois níveis do modelo industrial, com controle local estável e recuperação via armazenamento em buffer, mostra domínio sênior.

[EMMA|en-US] Let's replay that crisp decision exchange with Oliver so the pacing and British phrasing stick in your ear.

[OLIVER|en-GB] In that case, I reckon the safest move is to roll back strictly to the last known-good firewall configuration rather than editing rules live whilst production is exposed. Have you got automated rollback enabled on the high-availability pair?

[EMMA|en-US] Get verbal sign-off on this recorded bridge right now, notify the control room operators that screens may blink for two seconds, and execute the rollback on the primary policy set. Do not trigger a full appliance reboot.

## Bloco 4 — Treino ativo

[EMMA|en-US] Now shadow eight executive-grade troubleshooting sentences from today's incident bridge. First slowly for crisp cadence, then at natural bridge speed. Speak out loud during every pause.

[EMMA|en-US] Phrase one. Clarifying safety versus visibility.

[EMMA|en-US] [LENTO] The PLCs are still holding the cycle safely, yet the HMI screens are showing stale values.

[PAUSA 6s]

[EMMA|en-US] The PLCs are still holding the cycle safely, yet the HMI screens are showing stale values.

[PAUSA 6s]

[EMMA|en-US] Phrase two. Isolating the blast radius on the floor.

[EMMA|en-US] [LENTO] Line Four is completely clean, which narrows this fault strictly to the Line Three conduit.

[PAUSA 6s]

[EMMA|en-US] Line Four is completely clean, which narrows this fault strictly to the Line Three conduit.

[PAUSA 6s]

[EMMA|en-US] Phrase three. Reporting a Layer Two switching symptom.

[EMMA|en-US] [LENTO] Repeated Spanning Tree topology changes on the uplink trunk are causing intermittent packet loss.

[PAUSA 6s]

[EMMA|en-US] Repeated Spanning Tree topology changes on the uplink trunk are causing intermittent packet loss.

[PAUSA 6s]

[EMMA|en-US] Phrase four. Calling out industrial protocol sensitivity.

[EMMA|en-US] [LENTO] Even a brief failover glitch can drop active OPC UA and Modbus polling sessions.

[PAUSA 6s]

[EMMA|en-US] Even a brief failover glitch can drop active OPC UA and Modbus polling sessions.

[PAUSA 6s]

[EMMA|en-US] Phrase five. Pinpointing an ACL policy blocker.

[EMMA|en-US] [LENTO] Traffic on port forty-eight forty is hitting an explicit deny rule after an unapproved change.

[PAUSA 6s]

[EMMA|en-US] Traffic on port forty-eight forty is hitting an explicit deny rule after an unapproved change.

[PAUSA 6s]

[EMMA|en-US] Phrase six. Executing a disciplined rollback.

[EMMA|en-US] [LENTO] Let's roll back to the last known-good configuration rather than editing firewall rules live.

[PAUSA 6s]

[EMMA|en-US] Let's roll back to the last known-good configuration rather than editing firewall rules live.

[PAUSA 6s]

[EMMA|en-US] Phrase seven. Confirming full data recovery.

[EMMA|en-US] [LENTO] Live tags are populating again, and the historian buffer is backfilling the missed five minutes.

[PAUSA 6s]

[EMMA|en-US] Live tags are populating again, and the historian buffer is backfilling the missed five minutes.

[PAUSA 6s]

[EMMA|en-US] Phrase eight. British incident caution from Oliver.

[OLIVER|en-GB] [LENTO] I am slightly reluctant to fail over the firewall whilst the shop floor is running at full tilt.

[PAUSA 6s]

[OLIVER|en-GB] I am slightly reluctant to fail over the firewall whilst the shop floor is running at full tilt.

[PAUSA 6s]

[EMMA|en-US] Well done. Running through these under calm repetition builds the exact verbal reflexes you need when the pager wakes you up at three in the morning.

## Bloco 5 — Desafio rápido

[EMMA|en-US] Three real-time bridge challenges. Answer out loud during the pause before listening to our model response.

[EMMA|en-US] Challenge one. A plant director jumps on the call assuming the whole factory stopped because the operator monitor froze. Reassure them accurately while stating the communication drop.

[PAUSA 7s]

[EMMA|en-US] The line is still running safely under local PLC control, yet SCADA lost polling and the HMI is displaying stale tags. We are isolating the communication drop now.

[EMMA|en-US] Challenge two. A junior engineer wants to manually edit firewall rules live while Line Three is exposed. Redirect them toward the safer rollback approach.

[PAUSA 7s]

[EMMA|en-US] Hold off on editing rules live. Let's get verbal sign-off, notify operators, and roll back cleanly to the last known-good firewall configuration.

[EMMA|en-US] Challenge three. Report the root cause and recovery status to a London executive, making sure to sound calm and factual.

[PAUSA 7s]

[OLIVER|en-GB] An unapproved policy update blocked the OPC UA conduit for five minutes. We rolled it back straight away, live tags returned, and the historian buffer is backfilling cleanly with zero unscheduled outage.

[EMMA|en-US] Fantastic finish to Module Four. You can now narrate corporate routing, switching, industrial firewalls, Purdue boundaries, plant floor terminology, protocols, legacy workstations, and resilient WAN connectivity under real outage pressure.

[EMMA|en-US] In Module Five, lesson forty-one, we step directly into industrial cybersecurity and the global framework that ties all these zones and conduits together: ISA IEC sixty-two four forty-three. See you there.

[MARK|en-US] Great job holding the line today. Catch you in Module Five.

[OLIVER|en-GB] Brilliant effort. Cheers, and speak shortly.
