# Aula 051 — Troubleshooting ao vivo: latência, perda de pacotes, jitter, capturas de pacotes e root cause preliminar

## Bloco 1 — Conceito do dia

[EMMA|en-US] Welcome to lesson fifty-one, and welcome to Module six. Across the next ten lessons, we shift from architecture design into live operations, crisis response, and getting plants back online under real pressure.

[EMMA|en-US] Today we are tackling live network troubleshooting: latency, packet loss, jitter, packet captures, and how to articulate a preliminary root cause without jumping to a reckless conclusion.

[EMMA|en-US] On an active bridge call, everyone wants an instant answer. Strong engineers resist that urge. They describe symptoms accurately, separate correlation from causation, and present a testable hypothesis grounded in evidence.

[EMMA|en-US] Think of the three core metrics you always quantify first. Latency is the round-trip travel time of a packet. Packet loss is the share of packets that never arrive. Jitter is the variation in arrival delay over time.

[EMMA|en-US] In corporate IT, a short spike in jitter might briefly distort a voice call. On an industrial control network, that exact same jitter can trigger missed polling cycles, nuisance timeouts, and a protective line halt.

[NARRADOR|pt-BR] Na prática, muitos brasileiros já dominam os conceitos técnicos, mas escorregam no vocabulário sob pressão: traduzem queda intermitente de forma literal ou afirmam causa raiz quando só têm um sintoma inicial. Em reuniões executivas, rigor na linguagem protege sua credibilidade.

[EMMA|en-US] That distinction is what separates mid-level technicians from principal engineers. You never declare a final root cause during triage. Instead, you frame a preliminary root cause, state your confidence level, and lay out the exact verification step.

[EMMA|en-US] Let's walk through the high-precision language you need during a live troubleshooting bridge, joined by Oliver from our London office and Mark from the Midwest plant.

## Bloco 2 — Exemplos e contraste

[EMMA|en-US] First, nail how you report the symptoms cleanly. Do not simply say the network is slow or acting weird. Quantify direction, window, and behavior so everyone pictures the same failure.

[EMMA|en-US] [LENTO] We are seeing intermittent packet loss of around four percent between the SCADA polling server and rack three, accompanied by round-trip latency jumping from eight milliseconds to one hundred and forty.

[EMMA|en-US] Notice how clean and actionable that is. Direction, percentage, baseline, and spike all in one crisp sentence. Now layer in jitter and the operational consequence.

[EMMA|en-US] Jitter has widened past thirty milliseconds during shift change, which is pushing the Modbus polling cycle past its timeout threshold and throwing stale-data alarms on the HMI.

[EMMA|en-US] Notice those high-value technical collocations: intermittent packet loss, round-trip latency, widened jitter, timeout threshold, and stale-data alarms.

[EMMA|en-US] Next comes packet capture analysis, often shortened to reading a pcap. Native engineers narrate captures chronologically by referencing exact TCP behaviors, not vague hunches.

[EMMA|en-US] Pulling the pcap from the mirror port, we see a burst of TCP retransmissions, duplicate acknowledgments, and out-of-order frames immediately preceding every poll timeout.

[EMMA|en-US] Also learn to distinguish where packets vanish. If the sender emits the frame and the mirror port sees it, yet the destination never responds, you may have an asymmetric path, a silent drop on a firewall, or a saturated egress queue.

[EMMA|en-US] Look at how you rule out physical layer faults briskly:

[EMMA|en-US] Before we blame the routing table, let's check interface counters for CRC errors, runts, late collisions, and duplex mismatches on the uplink port.

[OLIVER|en-GB] Right, and from London, a quick note on phrasing and spelling. Technical terms like latency, jitter, packet loss, and root cause are completely identical on both sides of the Atlantic.

[OLIVER|en-GB] Where you will hear a subtle shift is around our operational verbs and spellings. We write analyse and utilisation with an S, and on a bridge we often say packet drop or intermittent blip rather than flapping.

[OLIVER|en-GB] For example, I might tell a client: whilst the core link looks healthy overall, we are seeing occasional microbursts filling the egress buffer, causing brief packet drop under peak load.

[OLIVER|en-GB] Also listen for how British engineers hedge a preliminary root cause. Instead of declaring certainty, we say our working hypothesis points towards congestion, or the evidence is broadly consistent with a duplex mismatch.

[EMMA|en-US] In Austin, I usually frame a preliminary root cause like this: based on current evidence, our leading hypothesis is microburst congestion on the aggregation uplink, pending verification of the interface queue counters.

[EMMA|en-US] Compare the verbs too. American engineers often say troubleshoot, dig into, or isolate the fault. British colleagues happily use all three, and also love phrases like unpick the trace, narrow it down, and check whether the counters tally.

[OLIVER|en-GB] Indeed. If the timestamps do not tally between the plant historian and the switch logs, you will waste half an hour chasing shadows. Always confirm NTP sync first, otherwise your timeline is rubbish.

[NARRADOR|pt-BR] Fique atento ao uso da palavra causa raiz. Em inglês técnico avançado, chama-se de hipótese principal ou causa raiz preliminar até que a captura de pacotes confirme. Cravar a conclusão antes da prova soa precipitado para equipes seniores nos Estados Unidos e no Reino Unido.

[EMMA|en-US] One more classic phrasing distinction. Saying "it is not a network issue" too early often backfires. Say instead: we have not ruled out the application stack, and we are checking endpoint CPU saturation in parallel.

[EMMA|en-US] That keeps teams collaborating instead of throwing blame across silos.

## Bloco 3 — Diálogo

[EMMA|en-US] Let's step onto a live troubleshooting bridge. Mark is at the Midwest plant staring at sluggish HMI updates on packaging line two. Emma joins from Austin, and Oliver monitors the EMEA telemetry mirror from London. Listen for metrics, packet capture phrasing, and cautious root-cause framing.

[MARK|en-US] Thanks for jumping on fast, Emma. Line two has been throwing comms-timeout warnings for the past twenty minutes. The line is still running, but HMI refresh is crawling and operators are starting to lose confidence in the displays.

[EMMA|en-US] Copy that, Mark. First, let's establish the scope. Is this hitting only line two, or are neighboring cells seeing degraded response times too?

[MARK|en-US] Just line two so far. Round-trip latency from the SCADA server to controller twelve normally sits around six milliseconds. Right now it is spiking past one hundred and eighty, with jitter all over the place.

[EMMA|en-US] Any packet loss on the continuous ping, and have you checked the aggregation switch interface counters yet?

[MARK|en-US] About three to five percent packet loss during bursts. No CRC errors, no input discards, and the uplink is locked at one gigabit full duplex. Wait, let me look at output queue drops. Yeah, egress drops are ticking up every few seconds.

[OLIVER|en-GB] Oliver here from London. I have got the mirrored pcap pulled up in parallel, and something looks slightly odd. Do the switch clocks tally with the historian? I want to line up the burst window accurately.

[EMMA|en-US] Good catch. Let's confirm NTP sync. Both are showing UTC offsets under two milliseconds, so our timestamps are trustworthy.

[OLIVER|en-GB] Brilliant. Look at packet four thousand two hundred and ten onward. I am seeing heavy TCP retransmissions and duplicate acknowledgments right when egress drops climb. Yet overall bandwidth utilisation is barely sitting at eighteen percent.

[MARK|en-US] Wait a minute. Eighteen percent utilization should not saturate a gigabit trunk. Why are we dropping frames in the egress queue?

[EMMA|en-US] Because average utilization hides microbursts. A ten-second average looks quiet while a fifty-millisecond traffic spike completely overflows a shallow switch buffer.

[OLIVER|en-GB] Spot on, Emma. And looking closer at the source IP inside that capture, those bursts are not coming from SCADA polling at all. An unexpected host on the plant VLAN is spraying high-rate SMB discovery traffic straight across the subnet.

[MARK|en-US] Hold on. That host address is not on our approved asset inventory for line two. Let me verify the switch port mapping right now before we jump to conclusions.

[EMMA|en-US] Stay disciplined, team. Right now our preliminary root cause for the HMI lag is egress buffer overflow caused by microbursts from an unverified source host on the line two VLAN. That explains the retransmissions, jitter, and timeouts.

[OLIVER|en-GB] Agreed. Whilst we have not confirmed whether it is a misconfigured contractor laptop or something more concerning, I reckon we ought to stop treating this as pure network tuning and prepare to escalate.

[MARK|en-US] Good call. Port mapping shows it is connected to an auxiliary panel jack near bay four. I am checking with the floor supervisor while leaving the capture running so we do not lose evidence.

[EMMA|en-US] Smart move keeping the capture hot. Once you confirm whether any maintenance contractor is authorized on bay four, we spin up a dedicated bridge immediately.

[EMMA|en-US] Notice how much discipline just happened in two minutes. First, Mark skipped vague complaints and reported baseline latency, spike latency, jitter, packet loss percentage, and interface counters.

[EMMA|en-US] Second, Oliver verified clock synchronization before trusting correlations, asking whether the timestamps tally. Never build a root cause timeline on drifted clocks.

[EMMA|en-US] Third, Emma unpacked why low average utilization still produces packet loss: microbursts overflowing shallow buffers, triggering TCP retransmissions and duplicate acknowledgments.

[EMMA|en-US] Fourth, nobody guessed wildly about the rogue source IP. They separated the observed symptom from the unverified attribution and preserved the live packet capture as evidence.

[NARRADOR|pt-BR] Observe o aviso tipicamente britânico de Oliver: dizer que algo é um pouco preocupante diante de um dispositivo desconhecido na rede da planta significa alerta máximo. E note a transição: o problema de desempenho agora exige sala de crise na próxima aula.

[EMMA|en-US] Let's replay that turning point where Oliver reads the packet capture and Emma states the preliminary root cause.

[OLIVER|en-GB] Brilliant. Look at packet four thousand two hundred and ten onward. I am seeing heavy TCP retransmissions and duplicate acknowledgments right when egress drops climb. Yet overall bandwidth utilisation is barely sitting at eighteen percent.

[EMMA|en-US] Because average utilization hides microbursts. A ten-second average looks quiet while a fifty-millisecond traffic spike completely overflows a shallow switch buffer.

[EMMA|en-US] Stay disciplined, team. Right now our preliminary root cause for the HMI lag is egress buffer overflow caused by microbursts from an unverified source host on the line two VLAN.

## Bloco 4 — Treino ativo

[EMMA|en-US] Now it is time to shadow. Eight high-precision troubleshooting sentences. Listen once slowly, then repeat out loud during each pause.

[EMMA|en-US] Phrase one. Reporting quantified packet loss and latency.

[EMMA|en-US] [LENTO] We are seeing intermittent packet loss of four percent alongside round-trip latency jumping to one hundred and forty milliseconds.

[PAUSA 6s]

[EMMA|en-US] We are seeing intermittent packet loss of four percent alongside round-trip latency jumping to one hundred and forty milliseconds.

[PAUSA 6s]

[EMMA|en-US] Phrase two. Linking jitter to industrial timeouts.

[EMMA|en-US] [LENTO] Widened jitter is pushing the Modbus polling cycle past its timeout threshold and triggering stale-data alarms.

[PAUSA 6s]

[EMMA|en-US] Widened jitter is pushing the Modbus polling cycle past its timeout threshold and triggering stale-data alarms.

[PAUSA 6s]

[EMMA|en-US] Phrase three. Narrating a packet capture cleanly.

[EMMA|en-US] [LENTO] The pcap shows a burst of TCP retransmissions and duplicate acknowledgments immediately preceding every timeout.

[PAUSA 6s]

[EMMA|en-US] The pcap shows a burst of TCP retransmissions and duplicate acknowledgments immediately preceding every timeout.

[PAUSA 6s]

[EMMA|en-US] Phrase four. Explaining microbursts against low average load.

[EMMA|en-US] [LENTO] Average utilization hides microbursts that briefly overflow shallow egress buffers on the switch.

[PAUSA 6s]

[EMMA|en-US] Average utilization hides microbursts that briefly overflow shallow egress buffers on the switch.

[PAUSA 6s]

[EMMA|en-US] Phrase five. Ruling out layer-one hardware faults.

[EMMA|en-US] [LENTO] Let's verify interface counters for CRC errors, input discards, and duplex mismatches before blaming routing.

[PAUSA 6s]

[EMMA|en-US] Let's verify interface counters for CRC errors, input discards, and duplex mismatches before blaming routing.

[PAUSA 6s]

[EMMA|en-US] Phrase six. Framing a cautious preliminary root cause.

[EMMA|en-US] [LENTO] Our leading hypothesis is egress queue congestion, pending verification of the source port mapping.

[PAUSA 6s]

[EMMA|en-US] Our leading hypothesis is egress queue congestion, pending verification of the source port mapping.

[PAUSA 6s]

[EMMA|en-US] Phrase seven. Avoiding premature finger-pointing.

[EMMA|en-US] [LENTO] We have not ruled out the application stack, and we are checking endpoint saturation in parallel.

[PAUSA 6s]

[EMMA|en-US] We have not ruled out the application stack, and we are checking endpoint saturation in parallel.

[PAUSA 6s]

[EMMA|en-US] Phrase eight. British check on timestamp integrity and hedging.

[OLIVER|en-GB] [LENTO] Whilst bandwidth utilisation looks modest, let us confirm the timestamps tally before unpicking the trace.

[PAUSA 6s]

[OLIVER|en-GB] Whilst bandwidth utilisation looks modest, let us confirm the timestamps tally before unpicking the trace.

[PAUSA 6s]

[EMMA|en-US] Strong cadence. Those phrases make you sound composed, analytical, and impossible to rattle on an outage call.

## Bloco 5 — Desafio rápido

[EMMA|en-US] Three rapid-fire troubleshooting scenarios. Respond aloud during the pause, then check our model answer.

[EMMA|en-US] Challenge one. A manager asks on the bridge whether the firewall is definitely broken because line two feels slow. Reframe the response using disciplined preliminary root-cause language.

[PAUSA 7s]

[EMMA|en-US] We have not confirmed a firewall fault yet. Current evidence points to intermittent latency and packet loss on the line two uplink, and we are analyzing the pcap before naming a root cause.

[EMMA|en-US] Challenge two. Explain to a plant engineer why an uplink showing only eighteen percent average bandwidth utilization can still drop packets.

[PAUSA 7s]

[EMMA|en-US] Short microbursts can spike faster than a ten-second average reveals, overflowing the switch egress buffer and causing packet drops and TCP retransmissions.

[EMMA|en-US] Challenge three. Before correlating switch drops with historian alarms, ask Oliver to confirm clock alignment using natural phrasing.

[PAUSA 7s]

[EMMA|en-US] Could you confirm the NTP clocks are aligned so the switch logs and historian timestamps actually tally before we finalize the timeline?

[EMMA|en-US] Quick recap. Quantify latency, packet loss, and jitter against a baseline. Check physical counters and clock sync before interpreting a pcap. Explain microbursts cleanly, keep captures running for evidence, and always label an early explanation as a preliminary root cause or leading hypothesis.

[EMMA|en-US] Remember that rogue host Mark just spotted on bay four? In lesson fifty-two, it escalates straight into a live War Room: taking command, delegating single-owner actions, and reporting status under intense pressure. See you on the bridge.

[MARK|en-US] Keep the capture running. See you in lesson fifty-two.

[OLIVER|en-GB] Cheers, speak shortly.