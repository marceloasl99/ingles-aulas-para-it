# Aula 035 — Descrevendo diagramas e topologias de rede verbalmente durante compartilhamento de tela

## Bloco 1 — Conceito do dia

[EMMA|en-US] Welcome to lesson thirty-five. Yesterday we mapped the Purdue Model and microsegmentation. Today we solve a communication failure that ruins countless engineering calls: describing a network diagram verbally while sharing your screen.

[EMMA|en-US] Watch what happens on a typical call. An engineer shares a dense topology packed with fifty icons, waves the cursor around, and says "so this box talks to that box over here, then bounces up there."

[EMMA|en-US] Anyone listening on a phone, joining late, reading a transcript, or looking at a laptop screen instantly loses the thread. Strong senior engineers narrate diagrams so cleanly that you could close your eyes and still picture the packet flow.

[EMMA|en-US] Three habits make verbal topology walkthroughs effortless. First, orient the canvas before mentioning a single IP or firewall. Second, move macro to micro using crisp directional verbs instead of vague pronouns. Third, narrate visual legends such as solid versus dashed lines.

[NARRADOR|pt-BR] Um hábito que derruba apresentações em inglês é apontar com o mouse usando aqui e essa caixa. Em chamadas globais no celular ou salas híbridas, narrar direção e nome exato do componente garante autoridade técnica.

[EMMA|en-US] Today you will master spatial signposting, precise packet-flow verbs, visual legend narration, and diplomatic comprehension checks, plus natural British walkthrough habits from Oliver.

## Bloco 2 — Exemplos e contraste

[EMMA|en-US] Start by anchoring the canvas in the first ten seconds. Tell listeners how the drawing is oriented, what the colors or zones represent, and which direction traffic flows.

[EMMA|en-US] [LENTO] Before we zoom in, let me orient the diagram: it reads bottom to top following Purdue, with active links in solid blue and standby failover paths in dashed gray.

[EMMA|en-US] At natural speed:

[EMMA|en-US] Before we zoom in, let me orient the diagram: it reads bottom to top following Purdue, with active links in solid blue and standby failover paths in dashed gray.

[EMMA|en-US] Notice how nobody has to guess what the colors mean. Now upgrade your zoom transitions using executive signposting so your audience tracks where you are on the page.

[EMMA|en-US] Let me give you the thirty-thousand-foot view first, and then we will drill down into the right-hand branch representing packaging cell two.

[EMMA|en-US] Never say "over here" or "this box". Swap vague pronouns for exact nouns plus precise topological verbs. Listen to the contrast between junior wording and architect-level flow.

[EMMA|en-US] Traffic enters at the dual WAN edge routers, traverses the active-passive boundary firewall pair, and terminates on the historian replica inside the Industrial DMZ.

[EMMA|en-US] Memorize these workhorse verbs for topology calls: ingress and egress, traverse, terminate at, sit upstream of, sit downstream from, peer with, fail over to, bypass, hairpin through, and offload to.

[EMMA|en-US] Watch how "upstream" and "downstream" prevent left-right confusion when people view resized windows.

[EMMA|en-US] Sitting directly upstream of the PLC ring is a hardened distribution switch, while the local HMI hangs downstream off port eight on an isolated access VLAN.

[EMMA|en-US] Also know how to describe suboptimal routing paths cleanly, such as "hairpinning". When traffic travels all the way to a remote data center firewall and bounces right back to a local plant subnet, that path hairpins.

[EMMA|en-US] Right now, inter-VLAN traffic between line one and line two hairpins through the corporate core two hundred miles away, which explains the spike in latency.

[EMMA|en-US] And when you need to spotlight a single link while the rest of the drawing is cluttered, call out what is excluded or dimmed.

[EMMA|en-US] For this phase, I have grayed out the decommissioned legacy switches on the far left so we stay focused strictly on the live failover pair in the center.

[EMMA|en-US] Finally, build in lightweight comprehension checks before shifting to a denser section. Do not ask "do you understand", which sounds slightly patronizing. Ask an alignment check instead.

[EMMA|en-US] Before I drill into the DMZ conduit rules, does that perimeter flow line up with what your team sees on site?

[EMMA|en-US] Let's bring Oliver in from London to compare how British engineers guide a screen share.

[OLIVER|en-GB] Hello again. Core network topology terms like upstream, downstream, traverse, failover, and hairpinning are identical on both sides of the Atlantic. No false friends there.

[OLIVER|en-GB] Watch a couple of small written differences in your diagram legends: in the UK we write "colour-coded" and "greyed out" with an E, and you will frequently hear "talk you through" alongside "walk you through" when opening a screen share.

[OLIVER|en-GB] Also notice a classic British hedge when a diagram feels crowded or needs a quick pause whilst zooming.

[OLIVER|en-GB] Bear with me whilst I zoom in on the top-right quadrant. I appreciate the diagram is a bit busy, so I have highlighted the standby MPLS path in amber for clarity.

[EMMA|en-US] Notice how smooth "bear with me whilst I zoom in" and "highlighted in amber" sound. In Austin, we typically say "hang on while I zoom in" and "highlighted in yellow" or "amber", plus "grayed out" with an A.

[OLIVER|en-GB] And if you hear someone in London say "pecked line" or "broken line", they mean the exact same dashed line Emma mentioned. Useful catch when auditing European engineering drawings.

[NARRADOR|pt-BR] Evite perguntar todo minuto se o grupo entendeu ou se dá para ver o slide. Prefira checagens curtas de alinhamento, confirmando se o fluxo mostrado bate com a realidade da planta antes de detalhar.

[EMMA|en-US] Let's put all of these moves into a realistic screen-share design review with Mark and Oliver.

## Bloco 3 — Diálogo

[EMMA|en-US] I share the updated Midwest plant network diagram during an architecture review. Mark joins from the floor on a tablet, and Oliver dials in from London. Listen to how I narrate clearly without relying on my cursor.

[EMMA|en-US] Let me share my screen. Quick heads-up before I start: Mark, I know you are on a tablet, so I will call out every node by name rather than pointing. Let me know if the text gets tight.

[MARK|en-US] Appreciate that, Emma. I can see the overview cleanly, though the tiny port labels are tough to read from out here.

[EMMA|en-US] Got it, I will skip port labels unless we zoom in. First, to orient the canvas: this diagram reads bottom to top following Purdue. Solid blue lines represent active ten-gigabit fiber links, and dashed amber lines show standby failover paths.

[OLIVER|en-GB] Lovely, nice and clear. The colour-coding helps immediately. Could you talk us through the north-south flow from the WAN edge down into packaging cell two?

[EMMA|en-US] Sure. Starting at the thirty-thousand-foot view along the top edge: we have two diverse WAN edge routers peering over eBGP with our regional carriers. Directly downstream from those routers sits our active-passive firewall pair in the center of the page.

[EMMA|en-US] The left-hand firewall is the primary active node, and the dashed horizontal link connects straight to the standby unit on the right for stateful session sync.

[MARK|en-US] Hang on, Emma, back up one hop. On the branch coming out of the right side of that firewall pair, I see a gray box labeled broker. Does that sit inside the Industrial DMZ or directly on Level three?

[EMMA|en-US] Good catch. That broker sits squarely inside the Level three point five Industrial DMZ, highlighted in the pale blue horizontal band across the middle. Corporate analytics queries terminate on that broker, never bypassing it downward.

[OLIVER|en-GB] Bear with me a moment whilst I trace the dotted line heading left out of the DMZ. Is that the mirrored patch server, or is it feeding the historian replica?

[EMMA|en-US] That left-hand branch feeds the patch staging server, and I have grayed out the legacy proxy beside it because we are retiring it next quarter. The historian replica sits slightly right of center, pulling read-only data upstream from Level three.

[MARK|en-US] Clear as glass now. And down at Level two, the redundant distribution switches feed cell two's fiber ring, so a single link cut fails over automatically without dropping the PLC loop.

[OLIVER|en-GB] That is wonderfully straightforward to follow. One tiny tweak for the legend before you circulate the PDF: note explicitly that the broken amber links carry zero production traffic under normal steady-state conditions.

[EMMA|en-US] Will add that note before sending out the pack. Does that overall flow line up with what you both have documented locally?

[MARK|en-US] Spot-on from the Midwest floor.

[OLIVER|en-GB] Lines up completely on our end. Thanks for such a crisp walkthrough.

[EMMA|en-US] Let's unpack four highlights from that walkthrough. First, I adapted immediately to Mark being on a tablet, promising to name every node aloud. That single line instantly shows empathy and senior meeting presence.

[EMMA|en-US] Second, notice how I narrated coordinates without cursor dependency: "along the top edge", "in the center of the page", "pale blue horizontal band across the middle", "slightly right of center". Listeners can build the diagram in their head.

[EMMA|en-US] Third, listen to Mark's polite interruption: "Hang on, Emma, back up one hop." Saying "back up one hop" sounds infinitely sharper in a network review than "wait, go back".

[EMMA|en-US] Fourth, hear Oliver's British clarity: "colour-coding", "talk us through", "bear with me a moment whilst I trace", "dotted line", "broken amber links", and "circulate the PDF" instead of "send out the PDF".

[NARRADOR|pt-BR] Repare também: diante de uma dúvida na tela, Emma não fica defensiva. Ela confirma a posição exata, reforça o que está esmaecido para sair de linha e ainda anota o ajuste na legenda.

[EMMA|en-US] Replay the clean moment where Oliver asks me to trace the DMZ branch so you absorb the exact rhythm.

[OLIVER|en-GB] Bear with me a moment whilst I trace the dotted line heading left out of the DMZ. Is that the mirrored patch server, or is it feeding the historian replica?

[EMMA|en-US] That left-hand branch feeds the patch staging server, and I have grayed out the legacy proxy beside it because we are retiring it next quarter. The historian replica sits slightly right of center, pulling read-only data upstream from Level three.

## Bloco 4 — Treino ativo

[EMMA|en-US] Time to shadow eight crisp phrases for narrating network diagrams verbally. Speak out loud during every pause, keeping your pacing measured so listeners can picture each hop.

[EMMA|en-US] Phrase one. Orienting the canvas and legend up front.

[EMMA|en-US] [LENTO] This diagram reads bottom to top, with active fiber links in solid blue and standby failover paths in dashed gray.

[PAUSA 7s]

[EMMA|en-US] This diagram reads bottom to top, with active fiber links in solid blue and standby failover paths in dashed gray.

[PAUSA 7s]

[EMMA|en-US] Phrase two. Zooming from overview to detail cleanly.

[EMMA|en-US] [LENTO] Let me give you the thirty-thousand-foot view first, then drill down into the right-hand branch.

[PAUSA 6s]

[EMMA|en-US] Let me give you the thirty-thousand-foot view first, then drill down into the right-hand branch.

[PAUSA 6s]

[EMMA|en-US] Phrase three. Describing a clean north-south packet path.

[EMMA|en-US] [LENTO] Traffic enters at the WAN edge, traverses the boundary firewall pair, and terminates inside the Industrial DMZ.

[PAUSA 7s]

[EMMA|en-US] Traffic enters at the WAN edge, traverses the boundary firewall pair, and terminates inside the Industrial DMZ.

[PAUSA 7s]

[EMMA|en-US] Phrase four. Anchoring upstream and downstream relationships.

[EMMA|en-US] [LENTO] Directly upstream of the PLC ring sits a hardened distribution switch, with the local HMI hanging downstream off port eight.

[PAUSA 7s]

[EMMA|en-US] Directly upstream of the PLC ring sits a hardened distribution switch, with the local HMI hanging downstream off port eight.

[PAUSA 7s]

[EMMA|en-US] Phrase five. Calling out inefficient hairpinning.

[EMMA|en-US] [LENTO] Inter-VLAN traffic currently hairpins through the corporate core, which explains the latency spike.

[PAUSA 6s]

[EMMA|en-US] Inter-VLAN traffic currently hairpins through the corporate core, which explains the latency spike.

[PAUSA 6s]

[EMMA|en-US] Phrase six. Focusing attention by calling out dimmed assets.

[EMMA|en-US] [LENTO] I have grayed out the legacy switches on the far left so we stay focused on the live failover pair.

[PAUSA 6s]

[EMMA|en-US] I have grayed out the legacy switches on the far left so we stay focused on the live failover pair.

[PAUSA 6s]

[EMMA|en-US] Phrase seven. Running an executive alignment check.

[EMMA|en-US] [LENTO] Before I drill into the conduit rules, does that perimeter flow line up with what you have on site?

[PAUSA 6s]

[EMMA|en-US] Before I drill into the conduit rules, does that perimeter flow line up with what you have on site?

[PAUSA 6s]

[EMMA|en-US] Phrase eight. Oliver's polite British screen-share transition.

[OLIVER|en-GB] [LENTO] Bear with me whilst I zoom in on the top-right quadrant and highlight the standby path in amber.

[PAUSA 6s]

[OLIVER|en-GB] Bear with me whilst I zoom in on the top-right quadrant and highlight the standby path in amber.

[PAUSA 6s]

[EMMA|en-US] Strong work. Next time you share your screen in English, try delivering your first thirty seconds without moving the mouse at all. You will immediately notice how much sharper your vocabulary becomes.

## Bloco 5 — Desafio rápido

[EMMA|en-US] Three fast scenarios. Answer out loud in the pause before the model response plays.

[EMMA|en-US] Challenge one. You just shared a Purdue topology and want to orient everyone on reading direction and solid versus dashed lines in one sentence. Go.

[PAUSA 7s]

[EMMA|en-US] This diagram reads bottom to top following Purdue, with active links in solid blue and standby failover paths in dashed amber.

[EMMA|en-US] Challenge two. A colleague is moving too fast across a firewall pair on screen share and you want to pause politely and check the broker box on the right. How do you jump in?

[PAUSA 7s]

[EMMA|en-US] Hang on, could you back up one hop? Does that broker box on the right sit inside the Industrial DMZ or directly on Level three?

[EMMA|en-US] Challenge three. On a London design review, explain politely that traffic between two plant VLANs is looping unnecessarily through a distant data center firewall.

[PAUSA 7s]

[OLIVER|en-GB] Bear with me whilst I trace that line; inter-VLAN traffic appears to be hairpinning through the remote core, which is adding avoidable latency.

[EMMA|en-US] Quick recap. Orient the canvas first, state color and line legends explicitly, replace vague pronouns like "this box" with exact node names, use sharp flow verbs like traverse, terminate, upstream, downstream, and hairpin, and check alignment naturally before drilling deeper.

[EMMA|en-US] In lesson thirty-six, we step off the diagram and straight onto the shop floor to master production lines, PLCs, SCADA, HMIs, historians, and planned outages. See you there.

[MARK|en-US] See you in the next lesson.

[OLIVER|en-GB] Cheers, speak shortly.