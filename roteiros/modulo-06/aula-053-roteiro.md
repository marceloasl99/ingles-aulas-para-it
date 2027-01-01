# Aula 053 — Contenção e erradicação de incidentes: isolando segmentos OT com segurança operacional

## Bloco 1 — Conceito do dia

[EMMA|en-US] Welcome to lesson fifty-three. In our previous episode, the War Room confirmed a rogue mini-box hidden behind bay four on line two. Now comes the most delicate operational decision in industrial cybersecurity: containment and eradication inside a live OT environment.

[EMMA|en-US] In corporate IT, if a laptop looks compromised, you isolate the endpoint from the network immediately, pull an image, wipe it, and reimage. The cost is one inconvenienced employee.

[EMMA|en-US] In OT, blindly pulling cables or bouncing switches can stop a furnace, trap material mid-cycle, blind operators, or undermine safety interlocks. So today we learn how to discuss containment, forensic preservation, eradication, and recovery gates with engineering precision and respect for physical safety.

[EMMA|en-US] Notice the critical sequence established in modern incident response frameworks: first protect life and safety, second contain without destroying evidence, third preserve forensic artifacts, fourth eradicate the root persistence mechanism, and fifth recover behind verified gates.

[NARRADOR|pt-BR] Em segurança industrial, muitos confundem contenção, erradicação e recuperação. Conter é impedir que o incidente se espalhe; erradicar é remover a persistência; recuperar é voltar a operar só depois de validar que tudo está limpo e seguro.

[EMMA|en-US] Mastering these verbs and trade-offs helps you earn instant trust from both plant directors and SOC incident handlers, because you prove you understand uptime and safety as deeply as security.

## Bloco 2 — Exemplos e contraste

[EMMA|en-US] Let's separate short-term containment from long-term containment. Short-term containment stops active bleeding right now, often with minimal disruption. Long-term containment holds the line safely while forensic analysis and permanent rebuilds take place.

[EMMA|en-US] [LENTO] Before we unplug anything physically, let's enact short-term logical containment by clamping outbound conduits at the industrial DMZ and applying an explicit deny ACL for that rogue MAC address.

[EMMA|en-US] Notice those exact technical phrases: logical containment, clamp outbound conduits, explicit deny ACL. Compare that to reckless physical action:

[EMMA|en-US] Never yank the uplink on a live production cell without verifying that the controllers fail safe and that the safety instrumented system remains completely independent.

[EMMA|en-US] "Fail safe" and "safety instrumented system", often shortened to SIS, are foundational OT vocabulary. Equally critical is describing a graceful, orderly pause:

[EMMA|en-US] If isolation disrupts supervisory visibility, we will execute a controlled line shutdown at the end of the current batch rather than forcing an emergency stop mid-cycle.

[EMMA|en-US] Look at that contrast: controlled shutdown at end of batch versus emergency stop mid-cycle. Every plant manager listening will immediately recognize you speak their language.

[EMMA|en-US] Next comes forensic preservation. Once an IT team wipes a server too quickly, you lose the exact proof of how the attacker got in and whether they moved elsewhere.

[EMMA|en-US] Hold off on wiping the workstation until we capture volatile memory, preserve the live pcap, and pull a read-only forensic image of the engineering drive.

[EMMA|en-US] Attach a hardware write blocker, record cryptographic hashes of every image, and maintain a strict chain-of-custody log so the evidence holds up under legal or insurer review.

[EMMA|en-US] Notice how crisp those three phrases sound together: write blocker, cryptographic hash, and chain of custody. Now differentiate eradication from containment. Containment builds a fence around the fire. Eradication actually removes the fuel, persistence, and attacker footholds.

[EMMA|en-US] Eradication requires removing unauthorized scheduled tasks, rebuilding compromised hosts from known-good golden images, and rotating every credential that touched the affected jump box.

[OLIVER|en-GB] Right, from London, notice the technical terms containment, eradication, blast radius, and forensic image are completely shared across US and UK teams.

[OLIVER|en-GB] What shifts slightly is our phrasing around isolation and caution. In British incident briefings, we frequently talk about ring-fencing a segment, putting a belt-and-braces check in place, and preserving forensic artefacts, spelt with an E.

[OLIVER|en-GB] For example, I might advise: let us ring-fence level two right away to shrink the blast radius, whilst keeping local HMI control alive for the shift supervisor.

[OLIVER|en-GB] Notice also "minimise operational disruption" with an S, and the phrase "do not jump the gun". Saying we must not jump the gun on wiping the box sounds natural, firm, and collaborative in London.

[EMMA|en-US] In Austin, I love saying: let's quarantine the affected conduit cleanly, protect the blast radius, and verify every recovery gate before we reopen traffic to enterprise IT.

[OLIVER|en-GB] Quite right. And one subtle idiom: if a UK plant lead says shutting the cell down is "not ideal", in a crisis that signals serious commercial or physical penalty.

[OLIVER|en-GB] Always ask: what does a controlled stop actually cost us in safety and scrap?

[NARRADOR|pt-BR] Cuidado com o falso impulso de traduzir conter por apenas parar tudo. Na área industrial, isolar logicamente significa cortar só os acessos laterais e externos desnecessários, preservando o controle local e os sistemas de segurança física. Isso demonstra maturidade de engenharia.

[EMMA|en-US] Finally, lock down the vocabulary of controlled recovery:

[EMMA|en-US] Reopening the conduit requires three recovery gates: clean endpoint rebuilds, rotated service credentials, and twenty-four hours of clean passive monitoring with zero beacon callbacks.

[EMMA|en-US] That sounds like a mature CISO talking directly to plant operations.

## Bloco 3 — Diálogo

[EMMA|en-US] Let's return to the War Room ten minutes later. Mark verified bay four's VLAN reachability and safety relays. Now the team decides how to contain the rogue device safely and preserve evidence.

[EMMA|en-US] Listen for fail-safe logic, forensic order of operations, and British ring-fencing phrasing.

[MARK|en-US] Mark reporting back. Good news on safety: the safety instrumented system runs on a segregated hardwired panel, independent of that switch.

[MARK|en-US] Bad news on reachability: the rogue box sits on the flat line two VLAN and has been probing the local engineering workstation.

[EMMA|en-US] Understood. So we have confirmed lateral exposure to the engineering workstation, zero impact on hardwired safety. Did the device touch level three or the industrial DMZ?

[OLIVER|en-GB] Oliver checking in. Our firewall logs confirm blocked attempts heading northbound toward the jump host in the IDMZ, but nothing slipped through the perimeter conduit. That said, we ought to treat the engineering workstation as potentially compromised until proven otherwise.

[EMMA|en-US] Agreed. Let's move straight into containment. Mark, can we shut down the bay four switch port right now without blinding the HMI?

[MARK|en-US] Yes, that port feeds only the auxiliary panel jack, not the PLC rack or HMI. Wait, before I disable it, do we want to keep the tap alive briefly to grab a full capture?

[EMMA|en-US] Smart question. Give it two more minutes of passive capture into cold storage, then administratively shut that port down and apply port security.

[EMMA|en-US] Keep the rogue box powered on for now, and place it inside a sealed evidence bag only after forensics grabs volatile state.

[OLIVER|en-GB] Spot on. In parallel, let us ring-fence the line two zone at the IDMZ firewall: pause non-essential remote vendor access and restrict northbound traffic to strict historian forwarding only. That gives us belt-and-braces containment with minimal operational disruption.

[MARK|en-US] Copy that. What about the engineering workstation? The night supervisor says operators might need it if a recipe stalls.

[EMMA|en-US] We will not yank it mid-batch. Line two keeps running locally on the PLC and HMI.

[EMMA|en-US] At the end of this batch, we run a controlled hold, disconnect the workstation, pull a volatile memory dump and read-only disk image, and swap in our locked-down golden spare.

[OLIVER|en-GB] Brilliant. Just be sure we do not jump the gun on wiping the original drive. Preserving those forensic artefacts lets threat intelligence reconstruct the attacker's exact foothold.

[MARK|en-US] Fair point. Once we eradicate persistence and rebuild from golden images, what credentials need rotation?

[EMMA|en-US] Every local admin password, every engineering tool credential cached on that box, and any service account touching the line two VLAN. Rotate those only after the clean workstation is cut in, so we do not lock ourselves out mid-batch.

[OLIVER|en-GB] Sounds thoroughly sorted. Shall we keep the IDMZ remote-access conduit closed for at least a twenty-four-hour soak window once eradication finishes?

[EMMA|en-US] Yes. That is our recovery gate: clean rebuilds, rotated credentials, and twenty-four hours of clean passive monitoring before we resume normal vendor workflows. Mark, give me a quick readback on the immediate actions.

[MARK|en-US] Readback: finish two-minute capture, shut down the bay four switch port, preserve the rogue hardware for forensics, hold the engineering workstation until end of batch, then image and swap to the golden spare. No safety relays touched.

[EMMA|en-US] Clean, safe, disciplined. Execute.

[EMMA|en-US] Pause and unpack four masterclass decisions in that exchange. First, Mark validated SIS independence before anyone touched a single switch port. Never recommend OT containment without confirming safety separation.

[EMMA|en-US] Second, notice the difference between administrative shutdown of one edge port and yanking an entire rack uplink. Logical, surgical isolation prevents an unnecessary plant outage.

[EMMA|en-US] Third, Emma protected volatile evidence before wiping, and sequenced credential rotation carefully after swapping to a clean golden image, avoiding self-inflicted lockouts.

[EMMA|en-US] Fourth, look at how Oliver used ring-fence, belt-and-braces, forensic artefacts, and thoroughly sorted to express rock-solid engineering rigor in calm British phrasing.

[NARRADOR|pt-BR] Note também a disciplina do termo janela de observação. Em incidentes industriais, erradicar e reabrir imediatamente o acesso remoto é pedir para o atacante voltar. Definir critérios objetivos de recuperação transforma uma crise caótica em um processo previsível.

[EMMA|en-US] Let's replay that crisp containment and evidence sequence between Oliver and Emma.

[OLIVER|en-GB] Spot on. In parallel, let us ring-fence the line two zone at the IDMZ firewall: pause non-essential remote vendor access and restrict northbound traffic to strict historian forwarding only. That gives us belt-and-braces containment with minimal operational disruption.

[EMMA|en-US] We will not yank it mid-batch. Line two keeps running locally on the PLC and HMI.

[EMMA|en-US] At the end of this batch, we run a controlled hold, disconnect the workstation, pull a volatile memory dump and read-only disk image, and swap in our locked-down golden spare.

## Bloco 4 — Treino ativo

[EMMA|en-US] Eight crisp sentences on safe OT containment, forensics, and eradication. Shadow each one out loud in the pause.

[EMMA|en-US] Phrase one. Logical containment before physical disruption.

[EMMA|en-US] [LENTO] Let's enact logical containment by clamping outbound conduits at the industrial DMZ first.

[PAUSA 6s]

[EMMA|en-US] Let's enact logical containment by clamping outbound conduits at the industrial DMZ first.

[PAUSA 6s]

[EMMA|en-US] Phrase two. Protecting physical safety systems.

[EMMA|en-US] [LENTO] Never yank an uplink without confirming the safety instrumented system remains completely independent.

[PAUSA 6s]

[EMMA|en-US] Never yank an uplink without confirming the safety instrumented system remains completely independent.

[PAUSA 6s]

[EMMA|en-US] Phrase three. Choosing a controlled shutdown over an emergency stop.

[EMMA|en-US] [LENTO] We will execute a controlled hold at end of batch rather than forcing an emergency stop mid-cycle.

[PAUSA 6s]

[EMMA|en-US] We will execute a controlled hold at end of batch rather than forcing an emergency stop mid-cycle.

[PAUSA 6s]

[EMMA|en-US] Phrase four. Preserving volatile forensic evidence.

[EMMA|en-US] [LENTO] Hold off on wiping the workstation until we capture volatile memory and pull a read-only forensic image.

[PAUSA 6s]

[EMMA|en-US] Hold off on wiping the workstation until we capture volatile memory and pull a read-only forensic image.

[PAUSA 6s]

[EMMA|en-US] Phrase five. Defining full eradication steps.

[EMMA|en-US] [LENTO] Eradication means removing persistence, rebuilding from golden images, and rotating every affected credential.

[PAUSA 6s]

[EMMA|en-US] Eradication means removing persistence, rebuilding from golden images, and rotating every affected credential.

[PAUSA 6s]

[EMMA|en-US] Phrase six. Avoiding premature lockouts during rotation.

[EMMA|en-US] [LENTO] Rotate those service accounts only after the clean spare is cut in, so we avoid locking ourselves out.

[PAUSA 6s]

[EMMA|en-US] Rotate those service accounts only after the clean spare is cut in, so we avoid locking ourselves out.

[PAUSA 6s]

[EMMA|en-US] Phrase seven. Setting objective recovery gates.

[EMMA|en-US] [LENTO] Reopening the conduit requires twenty-four hours of clean passive monitoring with zero beacon callbacks.

[PAUSA 6s]

[EMMA|en-US] Reopening the conduit requires twenty-four hours of clean passive monitoring with zero beacon callbacks.

[PAUSA 6s]

[EMMA|en-US] Phrase eight. Oliver's British ring-fencing phrasing.

[OLIVER|en-GB] [LENTO] Let us ring-fence level two right away for belt-and-braces containment, without jumping the gun on wiping forensic artefacts.

[PAUSA 6s]

[OLIVER|en-GB] Let us ring-fence level two right away for belt-and-braces containment, without jumping the gun on wiping forensic artefacts.

[PAUSA 6s]

[EMMA|en-US] Sharp and authoritative. Notice how every line balances cybersecurity rigor with real factory reality.

## Bloco 5 — Desafio rápido

[EMMA|en-US] Three OT containment challenges. Speak aloud during the pause, then check the model response.

[EMMA|en-US] Challenge one. A zealous IT analyst says, "Let's immediately power off the PLC rack and format the engineering workstation." Push back calmly with safety and forensic discipline.

[PAUSA 7s]

[EMMA|en-US] Hold off on both. We never power off a live PLC mid-batch without verifying safety and executing a controlled hold, and we must preserve volatile memory and a read-only image before rebuilding the workstation.

[EMMA|en-US] Challenge two. Explain the difference between containment, eradication, and recovery gates in one crisp executive sentence.

[PAUSA 7s]

[EMMA|en-US] Containment isolates the zone to shrink blast radius, eradication removes persistence and rotates credentials from golden images, and recovery gates verify clean monitoring before reopening conduits.

[EMMA|en-US] Challenge three. Recommend pausing non-essential remote vendor access at the IDMZ firewall while keeping historian telemetry running, using Oliver's British framing.

[PAUSA 7s]

[OLIVER|en-GB] Let us ring-fence the zone at the IDMZ firewall, pause non-essential remote vendor access, and keep strict historian forwarding alive for belt-and-braces containment with minimal disruption.

[EMMA|en-US] Quick recap. Protect safety first, favor surgical logical containment over blind cable pulls, preserve volatile evidence before wiping, eradicate persistence cleanly, sequence credential rotation carefully, and reopen conduits only after passing strict recovery gates.

[EMMA|en-US] Now that the rogue device is contained and the forensic artifacts are safely on ice, how do we describe what the attacker tried to do?

[EMMA|en-US] In lesson fifty-four, we dive into Threat Intelligence and MITRE Attack for ICS: TTPs, IoCs, and lateral movement. See you there.

[MARK|en-US] Catch you in lesson fifty-four.

[OLIVER|en-GB] Cheers, talk soon.