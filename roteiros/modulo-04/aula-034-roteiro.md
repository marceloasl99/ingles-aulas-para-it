# Aula 034 — Modelo Purdue e microsegmentação: defendendo os Níveis zero a cinco e a DMZ Industrial

## Bloco 1 — Conceito do dia

[EMMA|en-US] Welcome to lesson thirty-four. In lesson thirty-three, we stood at the boundary firewall and tightened individual rules. Today we zoom out to the full defensive blueprint: the Purdue Model, the Industrial DMZ, and microsegmentation across Levels zero through five.

[EMMA|en-US] When executives or auditors ask how your plant resists ransomware, listing firewall brands does not answer the question. They want to hear how you structure trust boundaries, contain blast radius, and stop attackers from jumping from email to a live PLC.

[EMMA|en-US] The Purdue Model organizes industrial environments into logical layers, from physical machinery at the bottom to corporate business systems at the top. Between them sits Level three point five, the Industrial DMZ, which serves as the sole controlled buffer.

[EMMA|en-US] Think of Purdue as vertical defense, controlling north-south traffic moving up and down between enterprise IT and the plant floor. Microsegmentation adds horizontal defense, isolating east-west traffic between production cells and lines so one compromised host cannot roam freely.

[NARRADOR|pt-BR] Um erro comum de TI é achar que o Modelo Purdue virou passado. Mesmo com nuvem e IIoT, ele segue sendo a linguagem universal para desenhar zonas de confiança e explicar risco a gestores e auditores.

[EMMA|en-US] Today you will learn how to describe every level accurately, explain why direct IT to OT paths break security architecture, defend cell-level microsegmentation, and pick up authentic British framing from Oliver on how EMEA audits review segmentation.

## Bloco 2 — Exemplos e contraste

[EMMA|en-US] Walk the stack from the bottom up so every team shares the same map. Level zero is the physical process itself: valves, motors, pumps, sensors, and actuators wired straight to the floor.

[EMMA|en-US] Level one holds basic control: PLCs, RTUs, variable frequency drives, and safety instrumented systems that run deterministic loops. Level two covers supervisory control, including local HMIs, SCADA servers, and operator consoles monitoring each cell.

[EMMA|en-US] Level three represents site operations: manufacturing execution systems, plant historians, batch servers, patching relays, and OT directory services. Above that sits the critical buffer: Level three point five, the Industrial DMZ.

[EMMA|en-US] Listen closely to how architects state the golden rule of the Industrial DMZ.

[EMMA|en-US] [LENTO] No network session from Level four or Level five should ever terminate directly on an asset inside Levels zero through three.

[EMMA|en-US] Now at natural meeting speed:

[EMMA|en-US] No network session from Level four or Level five should ever terminate directly on an asset inside Levels zero through three.

[EMMA|en-US] That single sentence kills ninety percent of unsafe vendor requests. Everything crosses the Industrial DMZ through a broker: a read-only historian replica, a hardened jump host, an internal patch mirror, or, for the strictest plants, a unidirectional data diode.

[EMMA|en-US] Levels four and five sit above the buffer. Level four is enterprise IT: email, ERP, corporate laptops, and business analytics. Level five covers external networks, cloud platforms, and remote vendor access that must never bypass the brokered boundary.

[EMMA|en-US] Now layer in microsegmentation. Separating IT from OT is only half the battle. If Level two and Level three form one giant flat subnet, a single infected laptop can pivot laterally across every production line in minutes.

[EMMA|en-US] Microsegmentation splits the plant floor into smaller zones aligned to production cells or functional assets, connected through tightly governed conduits. That phrasing maps straight into ISA IEC sixty-two four forty-three concepts without sounding textbook.

[EMMA|en-US] By microsegmenting each packaging cell behind its own firewall policy, we contain the blast radius of a compromise to one station instead of halting the entire facility.

[EMMA|en-US] Notice the phrase "contain the blast radius". Engineers and CISOs love it because it connects segmentation directly to business survival. You can also talk about blocking "east-west lateral movement" and eliminating "flat networks".

[EMMA|en-US] Watch out for one subtle reality check. Purists sometimes treat Purdue as a rigid brick wall that forbids modern cloud telemetry. Strong architects sound pragmatic instead:

[EMMA|en-US] Purdue is a logical reference model rather than a ban on innovation; we still feed cloud analytics, only through brokered pipelines in Level three point five.

[EMMA|en-US] Let's bring Oliver in from London for the British perspective on Purdue reviews and segmentation language.

[OLIVER|en-GB] Hello again. The Purdue Model, Industrial DMZ, microsegmentation, lateral movement, and east-west traffic are universal terms in both London and Austin. No regional trap there.

[OLIVER|en-GB] Two quick spelling notes for written design packs: in the UK we write "demilitarised zone" with an S and "defence in depth" with a C, though the acronym DMZ stays identical everywhere.

[OLIVER|en-GB] In spoken reviews, British architects also love the verb "ring-fence" when talking about isolating a critical line or legacy subnet, and our audit teams speak heavily about "segregation" alongside segmentation.

[OLIVER|en-GB] Listen to how I frame a flat plant network during a London steering review.

[OLIVER|en-GB] Our current Level two estate is a touch too flat for my liking. If we ring-fence each bottling cell now, an incident on line one stays nicely contained rather than spreading across the whole site.

[EMMA|en-US] Hear the understatement in "a touch too flat for my liking"? In Austin, I would say "way too flat and high risk". Same engineering verdict, very different phrasing.

[NARRADOR|pt-BR] Evite traduzir literalmente "fechar a fábrica". O termo profissional é segmentar ou conter o raio de impacto. E se um britânico disser que a rede está um pouco plana demais, entenda como alerta sério.

[EMMA|en-US] Now let's hear Mark, Oliver, and me defend a Purdue redesign during a tense architecture review.

## Bloco 3 — Diálogo

[EMMA|en-US] A vendor analytics team wants live throughput data from the Midwest plant's Level two SCADA servers into a Level five cloud dashboard by next month. Mark calls in from the floor, and Oliver joins from London to audit the boundary.

[MARK|en-US] Emma, Oliver, the analytics project lead just sent over a proposal. They want a site-to-site VPN straight from their cloud VPC into our Level two SCADA network so they can poll tags every five seconds.

[EMMA|en-US] Direct from Level five down to Level two? That blows straight past both Level four and the Industrial DMZ. If their cloud key leaks, someone has a direct path to supervisory control.

[OLIVER|en-GB] Quite. From an audit standpoint, bypassing Level three point five is simply a non-starter. We have got to keep the control network properly segregated, whilst still giving the business the reporting they need.

[MARK|en-US] That was my pushback too. The operations director is worried that adding another hop will stall the dashboard project for quarters. How do we pitch the brokered design without sounding like security saying no to everything?

[EMMA|en-US] Anchor it to our existing Level three point five Industrial DMZ. Our Level three historian already pushes replicated tags into the DMZ mirror. Let the cloud collector pull outbound from that DMZ replica only.

[MARK|en-US] Wait, what about the new autonomous palletizer cell we commissioned last quarter? Right now it still sits on the same flat Level two VLAN as the older bottling lines.

[OLIVER|en-GB] Good spot, Mark. That flat VLAN leaves the rest of the floor exposed if a contractor plugs a compromised laptop into the palletiser cabinet. Could we ring-fence that cell behind its own firewall zone during the next planned maintenance slot?

[EMMA|en-US] Yes, let's roll that into phase one of microsegmentation. Start with north-south brokering through the DMZ so the cloud team hits their deadline cleanly, then lock down east-west cell policies in monitor mode first so we avoid interrupting live polling.

[MARK|en-US] Smart sequencing. That way, production gets zero surprise outages, the analytics team gets clean time-series data from Level three point five, and every new cell stops trusting its neighbors by default.

[OLIVER|en-GB] Precisely. And whilst we update the blueprint, let us note where we might eventually place a unidirectional data diode on the safety-critical furnace line. Belt and braces for our highest-consequence assets.

[EMMA|en-US] Agreed. Mark, please map out the cell owners and east-west flows this week so we can walk the VP of operations through the diagram on Friday.

[EMMA|en-US] Let's dissect four crisp moves from that call. First, notice how I stated the risk plainly: bypassing Level three point five gives a cloud compromise a direct path to supervisory control. That beats quoting abstract compliance numbers.

[EMMA|en-US] Second, catch how I kept business momentum alive. Instead of blocking the analytics project, I redirected the pull to the existing historian replica in the Industrial DMZ. Security as an enabler, not a roadblock.

[EMMA|en-US] Third, listen to Mark's distinction between north-south and east-west: "every new cell stops trusting its neighbors by default." That captures microsegmentation in one memorable line.

[EMMA|en-US] Fourth, notice Oliver's British touches: "a non-starter", "properly segregated", "good spot", "ring-fence that cell", "maintenance slot", and "belt and braces" for layered safeguards on critical assets.

[NARRADOR|pt-BR] Repare também em como nenhum dos três demoniza a área de negócio. Dizer que uma proposta é inviável e oferecer na mesma frase uma alternativa segura pela DMZ Industrial é exatamente o que separa um engenheiro reativo de um arquiteto sênior.

[EMMA|en-US] Let's replay Oliver's sharp pushback and the palletizer microsegmentation point so your ear locks onto the cadence.

[OLIVER|en-GB] Quite. From an audit standpoint, bypassing Level three point five is simply a non-starter. We have got to keep the control network properly segregated, whilst still giving the business the reporting they need.

[MARK|en-US] That was my pushback too. The operations director is worried that adding another hop will stall the dashboard project for quarters. How do we pitch the brokered design without sounding like security saying no to everything?

[EMMA|en-US] Anchor it to our existing Level three point five Industrial DMZ. Our Level three historian already pushes replicated tags into the DMZ mirror. Let the cloud collector pull outbound from that DMZ replica only.

## Bloco 4 — Treino ativo

[EMMA|en-US] Time to shadow eight core sentences on the Purdue Model and microsegmentation. Speak out loud during every pause, aiming for steady rhythm around level numbers and acronyms.

[EMMA|en-US] Phrase one. The golden rule of the Industrial DMZ.

[EMMA|en-US] [LENTO] No network session from Level four or Level five should ever terminate directly inside Levels zero through three.

[PAUSA 7s]

[EMMA|en-US] No network session from Level four or Level five should ever terminate directly inside Levels zero through three.

[PAUSA 7s]

[EMMA|en-US] Phrase two. Defining vertical versus horizontal defense.

[EMMA|en-US] [LENTO] Purdue governs north-south traffic, while microsegmentation restricts east-west movement between production cells.

[PAUSA 7s]

[EMMA|en-US] Purdue governs north-south traffic, while microsegmentation restricts east-west movement between production cells.

[PAUSA 7s]

[EMMA|en-US] Phrase three. Explaining blast radius to leadership.

[EMMA|en-US] [LENTO] Microsegmenting each cell behind dedicated firewall policies contains the blast radius to one line.

[PAUSA 6s]

[EMMA|en-US] Microsegmenting each cell behind dedicated firewall policies contains the blast radius to one line.

[PAUSA 6s]

[EMMA|en-US] Phrase four. Positioning Purdue pragmatically alongside cloud analytics.

[EMMA|en-US] [LENTO] Purdue is a reference model, not a ban on cloud analytics; data crosses through brokered pipelines in Level three point five.

[PAUSA 7s]

[EMMA|en-US] Purdue is a reference model, not a ban on cloud analytics; data crosses through brokered pipelines in Level three point five.

[PAUSA 7s]

[EMMA|en-US] Phrase five. Calling out a flat network risk.

[EMMA|en-US] [LENTO] On a flat Level two VLAN, a single infected laptop can pivot laterally across the entire plant floor.

[PAUSA 6s]

[EMMA|en-US] On a flat Level two VLAN, a single infected laptop can pivot laterally across the entire plant floor.

[PAUSA 6s]

[EMMA|en-US] Phrase six. Staging microsegmentation safely.

[EMMA|en-US] [LENTO] Roll out east-west cell policies in monitor mode first so we validate traffic before enforcing blocks.

[PAUSA 6s]

[EMMA|en-US] Roll out east-west cell policies in monitor mode first so we validate traffic before enforcing blocks.

[PAUSA 6s]

[EMMA|en-US] Phrase seven. Mentioning unidirectional gateways cleanly.

[EMMA|en-US] [LENTO] For our highest-consequence furnace line, we pair the Industrial DMZ with a unidirectional data diode.

[PAUSA 6s]

[EMMA|en-US] For our highest-consequence furnace line, we pair the Industrial DMZ with a unidirectional data diode.

[PAUSA 6s]

[EMMA|en-US] Phrase eight. Oliver's British audit framing. Match the measured tone and watch "ring-fence" and "a touch too flat".

[OLIVER|en-GB] [LENTO] That Level two estate is a touch too flat; let us ring-fence each cell so incidents stay nicely contained.

[PAUSA 6s]

[OLIVER|en-GB] That Level two estate is a touch too flat; let us ring-fence each cell so incidents stay nicely contained.

[PAUSA 6s]

[EMMA|en-US] Well done. Replay any phrase where "Level three point five" or "microsegmentation" felt cramped. Clean pacing around those words projects instant architectural authority.

## Bloco 5 — Desafio rápido

[EMMA|en-US] Three quick scenarios. Respond out loud in the pause before the model answer plays.

[EMMA|en-US] Challenge one. A vendor asks for a direct VPN tunnel from their Level five cloud platform straight to your Level two SCADA server. Reject it clearly and offer the Purdue-compliant alternative.

[PAUSA 7s]

[EMMA|en-US] We cannot allow a direct session from Level five into Level two; let's replicate the required tags to a broker inside our Level three point five Industrial DMZ instead.

[EMMA|en-US] Challenge two. A plant manager asks why separating IT from OT is not enough, and why you still need microsegmentation on the factory floor. Answer in two sharp sentences.

[PAUSA 7s]

[EMMA|en-US] Separating IT from OT only defends north-south traffic. Microsegmentation locks down east-west lateral movement so a single compromised host cannot spread across every production line.

[EMMA|en-US] Challenge three. In a London steering call, politely flag that one shared flat VLAN across three bottling lines carries too much risk and should be isolated.

[PAUSA 7s]

[OLIVER|en-GB] Having three lines share one flat VLAN is a touch too exposed for my liking; let us ring-fence each cell behind its own firewall policy before the next audit.

[EMMA|en-US] Quick recap. Level zero is physical process, one is basic control, two is supervisory control, and three is site operations. Level three point five is the Industrial DMZ, four is enterprise IT, and five is external networks.

[EMMA|en-US] Pair north-south Purdue separation with east-west microsegmentation to contain blast radius without blocking the business.

[EMMA|en-US] In lesson thirty-five, we put that exact blueprint on screen and learn how to describe network diagrams and topologies verbally during live screen sharing, so everyone follows effortlessly even without seeing your cursor. See you there.

[MARK|en-US] Catch you in the next lesson.

[OLIVER|en-GB] Cheers, speak shortly.