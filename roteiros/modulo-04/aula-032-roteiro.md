# Aula 032 — Switching avançado: VLANs, trunking, Spanning Tree, PoE, QoS e congestionamento de enlaces

## Bloco 1 — Conceito do dia

[EMMA|en-US] Welcome to lesson thirty-two. In the last session, we worked at the routing edge with BGP and OSPF. Today we drop down to Layer Two and the access layer: VLANs, trunking, Spanning Tree, PoE, QoS, and link congestion.

[EMMA|en-US] Switching incidents hit hard and fast. A single botched trunk command or a rogue loop on a shop floor switch can knock out an entire production wing in seconds.

[EMMA|en-US] Explaining these problems in English requires exact cause-and-effect verbs. Instead of saying "the switch went crazy", senior engineers say "a Layer Two loop triggered a broadcast storm" or "we pruned the allowed VLAN list by accident".

[EMMA|en-US] Notice four precision pillars for today. First, VLAN hygiene and trunking: knowing the difference between access ports, tagged trunks, and the native VLAN.

[EMMA|en-US] Second, Spanning Tree discipline: root bridge placement, edge port safeguards, and keeping topology changes localized.

[EMMA|en-US] Third, PoE budgeting: confirming actual wattage headroom before plugging in more industrial cameras, access points, or sensors.

[EMMA|en-US] Fourth, QoS under congestion: remembering that QoS never creates extra bandwidth. It strictly decides which traffic waits, gets shaped, or gets dropped when a link saturates.

[NARRADOR|pt-BR] Na prática, engenheiros brasileiros às vezes dizem que o switch travou ou que a porta caiu, sem separar camada física, energia e fila de tráfego.

[NARRADOR|pt-BR] Em chamadas globais, apontar exatamente se o problema é laço de camada dois, falta de orçamento de energia ou descarte de fila economiza minutos críticos.

## Bloco 2 — Exemplos e contraste

[EMMA|en-US] Let's start with VLANs and eight oh two dot one Q trunking. The classic production outage happens when someone edits an allowed VLAN list without the keyword "add" and wipes out every live subnet on the uplink.

[EMMA|en-US] [LENTO] Never replace the allowed VLAN list on a live trunk; append the new VLAN and verify the tagged traffic immediately.

[EMMA|en-US] Now listen naturally:

[EMMA|en-US] Never replace the allowed VLAN list on a live trunk; append the new VLAN and verify the tagged traffic immediately.

[EMMA|en-US] And for native VLAN hygiene, sound crisp and security-minded.

[EMMA|en-US] We moved the native VLAN off VLAN one, forced tagging on the trunk, and locked down unused access ports in a dead-end parking VLAN.

[EMMA|en-US] Now move to Spanning Tree. Whether a site runs Rapid Spanning Tree or Multiple Spanning Tree, the core vocabulary revolves around root bridge election, edge ports, and BPDU protection.

[EMMA|en-US] Because bridge priorities were left at default, an older access switch won the root bridge election and dragged all aggregation traffic across a single one gigabit uplink.

[EMMA|en-US] Listen to the hardening rule every senior network engineer knows by heart.

[EMMA|en-US] Enable BPDU guard on every edge port and root guard on uplinks facing downstream closets so a stray cable cannot hijack the topology.

[EMMA|en-US] Note the word "stray". A "stray cable" or a "rogue switch" sounds effortlessly natural when someone accidentally bridges two wall jacks on the plant floor.

[EMMA|en-US] Next up: Power over Ethernet, or PoE. In OT and campus rollouts, teams often forget that switch power supplies cap total PoE delivery well below theoretical maximums per port.

[EMMA|en-US] Before adding six high-draw PTZ cameras, check the remaining PoE budget on the chassis so existing wireless access points do not brown out or reboot under peak load.

[EMMA|en-US] Hear that great phrasal verb: "brown out". When voltage or available power sags without cutting out cleanly, devices brown out, flap, or reboot cyclically.

[EMMA|en-US] Now tackle QoS and link congestion. Master the distinction between policing and shaping. Policing drops excess traffic hard once a rate is exceeded; shaping buffers bursts to smooth the stream over time.

[EMMA|en-US] QoS does not invent bandwidth. During microbursts on the uplink, our strict priority queue protects voice and control traffic while policing drops non-critical bulk transfers cleanly.

[EMMA|en-US] Also know how to call out physical versus queue issues when reading counters.

[EMMA|en-US] Clean CRC counters tell us the fiber is healthy; the packet loss is coming from output queue drops during peak backup bursts.

[EMMA|en-US] Let's bring in Oliver from London for authentic British terminology and tone on switching reviews.

[OLIVER|en-GB] Right, Emma. Once again, the core terms, VLAN, trunking, Spanning Tree, PoE, QoS, and tail drop, are completely shared between the UK and the US.

[OLIVER|en-GB] What shifts slightly is everyday phrasing around queues, cabling, and prioritisation. In British English, we write "prioritise" with an S and often spell "queueing" with double E in network specs, and we talk about "cabinet" or "comms room" where Americans often say "IDF closet".

[OLIVER|en-GB] We also flag risky switch changes in a calmer register. Listen carefully:

[OLIVER|en-GB] Leaving bridge priority at default across the plant floor is rather brave. If someone patches a spare desk switch into a wall jack, the entire wing could end up queueing behind an uplink that is already saturated.

[EMMA|en-US] Classic Oliver. "Rather brave" translates straight into "that is a dangerous misconfiguration". In Austin, I would say:

[EMMA|en-US] Leaving bridge priority at default leaves the whole floor exposed to a root bridge hijack and sudden uplink saturation.

[OLIVER|en-GB] And notice one more word worth flagging: "loop". Both regions use "switching loop" and "broadcast storm", and in the UK we might also say a plant wing is "flapping like mad" if topology change notifications are flooding the core.

[NARRADOR|pt-BR] Cuidado com um falso amigo sutil de tradução técnica: em português falamos em priorizar a banda, mas em engenharia avançada o controle de fila não cria largura de banda.

[NARRADOR|pt-BR] Diga com precisão que a política protege tráfego sensível durante saturação e gerencia o descarte de pacotes.

## Bloco 3 — Diálogo

[EMMA|en-US] Let's step into a live troubleshooting call from the Midwest plant. A newly installed camera bank and a switch change are causing choppy HMI screens and dropped voice calls. Oliver joins to check a parallel template used in Europe.

[MARK|en-US] Emma, glad you picked up. Ever since facilities added four outdoor cameras near loading bay three, the HMI terminals on that switch have been sluggish and VoIP calls are breaking up.

[EMMA|en-US] Two things jump out right away: PoE headroom and uplink congestion. First, are the cameras pulling full PoE plus, and did we check the chassis power budget?

[MARK|en-US] I checked just now. The stack is sitting at ninety-two percent PoE allocation. One older access point already browned out and rebooted twice this morning when the camera heaters kicked on.

[OLIVER|en-GB] Oh, heaters will do that. People budget for nominal camera draw and forget cold-weather spikes. We saw the exact same behaviour in our northern warehouse last winter before we split the load across a second power supply.

[EMMA|en-US] Good catch, Oliver. That explains the wireless drops. What about the sluggish HMI screens? Are we seeing CRC errors, interface drops, or a Spanning Tree loop?

[MARK|en-US] Zero CRC errors, and Spanning Tree is quiet with no topology change notifications. However, the one gigabit trunk heading back to the distribution switch is pegging at ninety-eight percent during shift handovers, with heavy output discards on the default queue.

[OLIVER|en-GB] Right, so the camera streams are likely sitting in the same best-effort queue as your HMI traffic. Have we marked them with separate DSCP values at the edge, or are they all piling into one flat queue?

[MARK|en-US] They are untagged on a shared VLAN right now. When the vendor plugged them in, they did not separate camera video into the surveillance VLAN or apply class-of-service markings.

[EMMA|en-US] There is our root cause. Let's stage a clean fix. Move the cameras onto the dedicated surveillance VLAN, append it properly to the trunk without wiping existing allowed VLANs, and apply a shaping policy on bulk video.

[MARK|en-US] Agreed. Should we also enable priority queuing for VoIP and supervisory control frames on that uplink while we upgrade the module to ten gigabits next month?

[OLIVER|en-GB] Definitely. And whilst you are in the comms room, check whether BPDU guard is enabled on all those bay ports. Last thing we need is a contractor plugging a stray switch into the wall and electing a new root bridge during peak shift.

[EMMA|en-US] Great checklist. Also confirm the native VLAN is not sitting on VLAN one before we close the ticket. Mark, ping the channel once the power split is scheduled and the QoS policy is live.

[MARK|en-US] Will do. I will put a temporary PoE injector on two cameras today to buy us headroom until the upgraded power supply arrives.

[OLIVER|en-GB] Brilliant. That sounds completely sorted. I will mirror the same cold-weather wattage check across our European sites straight after this call.

[EMMA|en-US] Let's dissect four sharp phrases from that call. First, Mark said "the trunk is pegging at ninety-eight percent with heavy output discards". "Pegging at" is vivid engineering English for a metric pinned right against its ceiling.

[EMMA|en-US] Second, notice Oliver's line: "cold-weather spikes" and "nominal draw". Engineers separate "nominal draw", the advertised steady wattage, from "peak draw", when heaters or motors fire up.

[EMMA|en-US] Third, hear "best-effort queue" and "piling into one flat queue". That instantly visualizes traffic contention without needing a slide or packet capture on screen.

[EMMA|en-US] Fourth, Mark said "to buy us headroom". That phrase applies everywhere in IT and OT: temporary capacity, extra power budget, or extra time before a permanent upgrade lands.

[NARRADOR|pt-BR] Repare também em uma expressão muito usada por Oliver: quando ele diz que o plano parece totalmente resolvido, ele usa um tom natural de encerramento de reunião britânica.

[NARRADOR|pt-BR] E quando Mark diz que a instalação está usando quase todo o orçamento de energia, o foco fica imediatamente em risco operacional.

[EMMA|en-US] Replay that tight diagnostic turn between Mark and Oliver so the QoS and VLAN vocabulary locks in.

[MARK|en-US] Zero CRC errors, and Spanning Tree is quiet with no topology change notifications. However, the one gigabit trunk heading back to the distribution switch is pegging at ninety-eight percent during shift handovers, with heavy output discards on the default queue.

[OLIVER|en-GB] Right, so the camera streams are likely sitting in the same best-effort queue as your HMI traffic. Have we marked them with separate DSCP values at the edge, or are they all piling into one flat queue?

## Bloco 4 — Treino ativo

[EMMA|en-US] Eight switching phrases for shadowing. Repeat out loud in every pause, first slow for crisp articulation, then at full meeting tempo.

[EMMA|en-US] Phrase one. Safe trunk updates.

[EMMA|en-US] [LENTO] Never replace the allowed VLAN list on a live trunk; append the new VLAN and verify tagged traffic immediately.

[PAUSA 6s]

[EMMA|en-US] Never replace the allowed VLAN list on a live trunk; append the new VLAN and verify tagged traffic immediately.

[PAUSA 6s]

[EMMA|en-US] Phrase two. Native VLAN hygiene.

[EMMA|en-US] [LENTO] We moved the native VLAN off VLAN one and locked down unused access ports in a parking VLAN.

[PAUSA 6s]

[EMMA|en-US] We moved the native VLAN off VLAN one and locked down unused access ports in a parking VLAN.

[PAUSA 6s]

[EMMA|en-US] Phrase three. Root bridge and edge protection.

[EMMA|en-US] [LENTO] Enable BPDU guard on every edge port and root guard on uplinks facing downstream switches.

[PAUSA 6s]

[EMMA|en-US] Enable BPDU guard on every edge port and root guard on uplinks facing downstream switches.

[PAUSA 6s]

[EMMA|en-US] Phrase four. PoE headroom and brownouts.

[EMMA|en-US] [LENTO] Check the remaining PoE budget so existing access points do not brown out under peak load.

[PAUSA 6s]

[EMMA|en-US] Check the remaining PoE budget so existing access points do not brown out under peak load.

[PAUSA 6s]

[EMMA|en-US] Phrase five. Policing versus shaping.

[EMMA|en-US] [LENTO] Policing drops excess traffic hard, while shaping buffers bursts to smooth the stream over time.

[PAUSA 6s]

[EMMA|en-US] Policing drops excess traffic hard, while shaping buffers bursts to smooth the stream over time.

[PAUSA 6s]

[EMMA|en-US] Phrase six. Diagnosing output drops accurately.

[EMMA|en-US] [LENTO] Clean CRC counters tell us the fiber is healthy; packet loss is coming from output queue drops during microbursts.

[PAUSA 6s]

[EMMA|en-US] Clean CRC counters tell us the fiber is healthy; packet loss is coming from output queue drops during microbursts.

[PAUSA 6s]

[EMMA|en-US] Phrase seven. Buying temporary capacity.

[EMMA|en-US] [LENTO] I will add a temporary PoE injector today to buy us headroom until the upgraded power supply arrives.

[PAUSA 6s]

[EMMA|en-US] I will add a temporary PoE injector today to buy us headroom until the upgraded power supply arrives.

[PAUSA 6s]

[EMMA|en-US] Phrase eight. British understatement on Spanning Tree defaults.

[OLIVER|en-GB] [LENTO] Leaving bridge priority at default across the plant floor is rather brave.

[PAUSA 5s]

[OLIVER|en-GB] Leaving bridge priority at default across the plant floor is rather brave.

[PAUSA 5s]

[EMMA|en-US] Nicely done. Keep those technical nouns tight and steady, especially "allowed VLAN list", "BPDU guard", and "output queue drops".

## Bloco 5 — Desafio rápido

[EMMA|en-US] Three quick operational challenges. Speak your answer out loud during the pause, then check our model phrasing.

[EMMA|en-US] Challenge one. A junior engineer plans to type a new allowed VLAN list on an active plant uplink. Warn them in one crisp sentence not to overwrite existing VLANs.

[PAUSA 6s]

[EMMA|en-US] Do not overwrite the allowed VLAN list on a live trunk; use append so we do not drop active production subnets.

[EMMA|en-US] Challenge two. Explain to an operations manager why enabling QoS alone will not fix a permanently saturated one gigabit link.

[PAUSA 7s]

[EMMA|en-US] QoS does not create bandwidth; it only prioritizes critical traffic during congestion, so we still need to upgrade that uplink.

[EMMA|en-US] Challenge three. Report that a switch uplink has no physical errors, yet shows output discards because bulk video shares a flat best-effort queue.

[PAUSA 7s]

[OLIVER|en-GB] The link shows zero CRC errors, yet output discards are climbing because camera video is piling into the same best-effort queue as control traffic.

[EMMA|en-US] Quick recap. Keep trunk edits additive, protect edge ports with BPDU guard and deterministic root bridge priorities, leave real headroom in PoE budgets, and distinguish physical errors from QoS queue congestion.

[EMMA|en-US] In lesson thirty-three, we step straight onto the IT OT boundary: firewalls, policies, ACLs, NAT, least-privilege rules, and making policy changes safely without a downtime window. Catch you there.

[MARK|en-US] Take care, see you next lesson.

[OLIVER|en-GB] Cheers, talk soon.
