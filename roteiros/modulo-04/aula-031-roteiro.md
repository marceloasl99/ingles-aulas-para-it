# Aula 031 — Roteamento corporativo em inglês: BGP, OSPF, prefixos, failover e peering explicados com clareza

## Bloco 1 — Conceito do dia

[EMMA|en-US] Welcome to lesson thirty-one, and welcome to Phase Two of the course. We are moving out of general fluency drills and straight into real enterprise IT, OT, and cybersecurity engineering calls.

[EMMA|en-US] Here in Module Four, we cover corporate and industrial networks from the WAN edge down to the plant floor. Today starts at the top of the stack: corporate routing, specifically BGP, OSPF, prefixes, failover, and peering.

[EMMA|en-US] Senior network engineers do not struggle because they lack routing theory. They struggle on global calls because they translate Portuguese verbs literally, hesitate over acronyms, or fail to state clearly which traffic direction they mean.

[EMMA|en-US] When you explain routing in English, three habits immediately make you sound senior. First, separate control plane behavior from data plane behavior. Say whether a prefix is advertised, withdrawn, preferred, or blackholed.

[EMMA|en-US] Second, be explicit about direction. Inbound traffic is what enters your network from outside. Outbound traffic is what leaves. Never assume the other engineer can guess which way your policy steers packets.

[EMMA|en-US] Third, contrast external reachability with internal convergence. BGP governs peering and policy between autonomous systems. OSPF handles fast shortest-path routing inside a campus, data center, or regional backbone.

[NARRADOR|pt-BR] Na prática, muitos brasileiros dominam o protocolo, mas travam em reuniões porque traduzem verbos técnicos ao pé da letra ou esquecem de deixar claro o sentido do tráfego. Em engenharia global, clareza sobre direção e convergência vale mais do que jargão difícil.

[EMMA|en-US] Let's also note one subtle transatlantic detail right away. You will hear American engineers say "route" like "rowt" and "router" like "row-ter", while British colleagues almost always say "root" and "roo-ter". Both are completely standard.

## Bloco 2 — Exemplos e contraste

[EMMA|en-US] Let's start with BGP peering and prefix control. On a call with a carrier, you talk about advertising prefixes, honoring prefix limits, and preventing accidental route leaks.

[EMMA|en-US] [LENTO] We are advertising two slash twenty-four prefixes over the primary peer and holding a slash twenty-three as a less specific backup.

[EMMA|en-US] At normal speed:

[EMMA|en-US] We are advertising two slash twenty-four prefixes over the primary peer and holding a slash twenty-three as a less specific backup.

[EMMA|en-US] Notice "less specific". Longest prefix match is the core rule of routing tables. Saying "the more specific prefix wins" saves you from vague explanations about "the smaller mask winning".

[EMMA|en-US] Now listen to how you express outbound versus inbound traffic engineering with BGP attributes.

[EMMA|en-US] We raised local preference on the primary circuit to keep outbound traffic on the Austin link, and we prepended our autonomous system path toward the secondary carrier to discourage inbound traffic.

[EMMA|en-US] Notice the precision of the verb "discourage". Local preference reliably controls outbound selection inside your own autonomous system, whereas AS path prepending only influences how external networks return traffic. Never promise it guarantees inbound behavior.

[EMMA|en-US] When a carrier changes circuits, watch for prefix limits and route filtering. Here is a crisp engineering sentence for a vendor call.

[EMMA|en-US] Before you bring up the BGP session, confirm our prefix list only permits authorized subnets and enforce a sensible max prefix limit so a typo cannot tear down peering.

[EMMA|en-US] Now shift inside the enterprise to OSPF. OSPF is a link-state protocol built around areas, neighbor adjacencies, and shortest-path cost calculations.

[EMMA|en-US] The classic troubleshooting phrases center on neighbor states, MTU mismatches, and asymmetric paths.

[EMMA|en-US] After the fiber cut, OSPF reconverged in under a second, but the adjacency over the new tunnel got stuck in exstart because of an MTU mismatch.

[EMMA|en-US] And when talking about redistribution between OSPF and BGP, sound disciplined about risk.

[EMMA|en-US] Mutual redistribution without strict tagging creates a real risk of routing loops and suboptimal paths, so we summarize at the area border router and keep policies explicit.

[EMMA|en-US] Now let's hear failover language. Good engineers tie failover to timers and detection mechanisms, not vague optimism.

[EMMA|en-US] With BFD enabled across the WAN links, we detect a silent path failure in milliseconds instead of waiting for the default BGP hold timer to expire.

[EMMA|en-US] Let's bring Oliver in from London to check regional wording and pronunciation across the Atlantic.

[OLIVER|en-GB] Thanks, Emma. First, the core acronyms, BGP, OSPF, peering, failover, and longest prefix match, are identical on both sides of the Atlantic. Do not waste time hunting for fake British equivalents.

[OLIVER|en-GB] Where you will hear a clear difference is pronunciation and phrasing. In London, we say "root" and "roo-ter", and we spell "data centre" and "fibre" with R-E in written updates.

[OLIVER|en-GB] We also lean toward understated risk warnings during peering reviews. Listen to how a British architect flags a fragile routing change without sounding confrontational.

[OLIVER|en-GB] With respect, withdrawing that prefix before the secondary peer has stabilised feels a touch optimistic. We have got a brief maintenance window on Friday, so perhaps we ought to stage it properly.

[EMMA|en-US] Notice Oliver's style: "stabilised", "we have got", "a touch optimistic", and "ought to". In Austin, I would usually be blunter:

[EMMA|en-US] Let's hold off on withdrawing that prefix until the secondary peer is fully stable and traffic actually fails over cleanly.

[OLIVER|en-GB] Exactly. Different tone, identical engineering concern. When a British colleague says a failover plan is "a touch optimistic", hear that as a firm request to stop and verify before touching production.

[NARRADOR|pt-BR] Cuidado com um vício clássico de tradução: muitos brasileiros dizem anunciar uma rota usando o verbo errado ou falam em cair o link de forma genérica. Prefira dizer retirar um prefixo, derrubar a adjacência ou falhar de forma silenciosa antes que o temporizador expire.

[EMMA|en-US] One more fast nuance before the dialogue. Watch the phrase "asymmetric routing". It happens when outbound packets take one path and return packets take another. Stateful firewalls hate it, which we will unpack further in lesson thirty-three.

## Bloco 3 — Diálogo

[EMMA|en-US] Let's jump into a realistic routing review call. Mark is dialing in from the Midwest plant after an ISP circuit flap caused brief ERP timeouts. Oliver joins from London because EMEA traffic crosses the same backbone.

[MARK|en-US] Emma, thanks for hopping on. Around two fifteen this morning, the primary ISP circuit at the Midwest plant flapped twice, and production scanners lost ERP access for nearly forty seconds.

[EMMA|en-US] Forty seconds feels way too long if failover is working properly. Did BGP drop the peering session immediately, or did we sit around waiting on the hold timer?

[MARK|en-US] That is the catch. The physical interface stayed up because the fault was upstream inside the carrier core. Without BFD running on that eBGP session, we waited out the hold timer before shifting outbound traffic to the backup peer.

[OLIVER|en-GB] Morning, both. Just to add context from London, our monitoring caught asymmetric routing for about two minutes straight after your site shifted over. Outbound packets exited your secondary link, yet return traffic kept favouring the original carrier.

[EMMA|en-US] Classic case. Why did the carrier still prefer the flapping link for inbound traffic to the plant?

[MARK|en-US] Because we are advertising a more specific slash twenty-four only over the primary peer, and a broader slash twenty-three aggregate over both circuits. Even when we prepended our AS path on the backup, longest prefix match trumped prepending every time.

[OLIVER|en-GB] Right, that makes total sense. And I reckon once the primary circuit recovered, the stateful inspection edge dropped half the return packets until the sessions reset. That would explain the scanner timeouts far better than raw link saturation.

[EMMA|en-US] Agreed. So let's fix two things cleanly. First, enable BFD on both eBGP peers so a silent upstream drop triggers failover inside a second.

[MARK|en-US] I can open a change request with the carrier this afternoon. What about the prefix asymmetry? Should we advertise the slash twenty-four over both peers and steer return traffic with AS path prepending instead?

[OLIVER|en-GB] That sounds far cleaner, provided the carrier honours our prepending and does not ignore it behind a local preference override. Whilst we are checking, let's verify our OSPF area zero cost metrics back to the data centre so internal reconvergence stays deterministic.

[EMMA|en-US] Smart call. Also check the MTU on the backup tunnel before we run failover testing. Last quarter a single mismatched MTU stalled an OSPF adjacency in exstart right during a live cutover.

[MARK|en-US] Already on my checklist. I will verify prefix lists, check the max prefix threshold, and schedule a controlled failover drill for Saturday morning.

[OLIVER|en-GB] Brilliant. Drop a brief note in the thread once the carrier confirms BFD support, and we will watch the EMEA mirror during the test.

[EMMA|en-US] Sounds like a plan. Now let's pull apart four key engineering expressions from that call.

[EMMA|en-US] First, Mark said "the circuit flapped twice" and "we waited out the hold timer". "Flap" is the universal word for a link or BGP session bouncing repeatedly up and down. "Wait out" means sitting passively until a timer finishes.

[EMMA|en-US] Second, notice how Mark framed longest prefix match cleanly: "a more specific slash twenty-four" versus "a broader slash twenty-three aggregate". And "trumped prepending every time" shows instantly why the backup attribute had no effect.

[EMMA|en-US] Third, Oliver used "provided the carrier honours our prepending" and "local preference override". "Provided" is crisp C-one phrasing for setting a technical condition, much sharper than repeating "if" five times.

[EMMA|en-US] Fourth, notice "internal reconvergence stays deterministic". Executives and principal architects love the word "deterministic". It means predictable, repeatable behavior under failure, with no surprises.

[NARRADOR|pt-BR] Note também o ritmo da conversa: nenhum engenheiro interrompe para revisar teoria básica de rede. Todos vão direto a causa, direção de tráfego, atributos de política e impacto na operação. Esse é o tom sênior que você quer reproduzir em chamadas reais.

[EMMA|en-US] Let's replay that quick exchange where Mark and Oliver pinpoint the prefix asymmetry so you lock in the natural rhythm.

[MARK|en-US] Because we are advertising a more specific slash twenty-four only over the primary peer, and a broader slash twenty-three aggregate over both circuits. Even when we prepended our AS path on the backup, longest prefix match trumped prepending every time.

[OLIVER|en-GB] Right, that makes total sense. And I reckon once the primary circuit recovered, the stateful inspection edge dropped half the return packets until the sessions reset. That would explain the scanner timeouts far better than raw link saturation.

## Bloco 4 — Treino ativo

[EMMA|en-US] Time to shadow eight high-precision routing sentences. Listen first at a measured pace, repeat out loud in the pause, then match natural call speed.

[EMMA|en-US] Phrase one. Advertising and holding backup prefixes.

[EMMA|en-US] [LENTO] We are advertising two slash twenty-four prefixes over the primary peer and holding a slash twenty-three as a backup.

[PAUSA 6s]

[EMMA|en-US] We are advertising two slash twenty-four prefixes over the primary peer and holding a slash twenty-three as a backup.

[PAUSA 6s]

[EMMA|en-US] Phrase two. Outbound versus inbound policy precision.

[EMMA|en-US] [LENTO] We raised local preference for outbound traffic and prepended our AS path to discourage inbound traffic.

[PAUSA 6s]

[EMMA|en-US] We raised local preference for outbound traffic and prepended our AS path to discourage inbound traffic.

[PAUSA 6s]

[EMMA|en-US] Phrase three. Longest prefix match over prepending.

[EMMA|en-US] [LENTO] Longest prefix match trumped AS path prepending every time.

[PAUSA 5s]

[EMMA|en-US] Longest prefix match trumped AS path prepending every time.

[PAUSA 5s]

[EMMA|en-US] Phrase four. Prefix filtering hygiene.

[EMMA|en-US] [LENTO] Confirm our prefix list only permits authorized subnets and enforce a sensible max prefix limit.

[PAUSA 6s]

[EMMA|en-US] Confirm our prefix list only permits authorized subnets and enforce a sensible max prefix limit.

[PAUSA 6s]

[EMMA|en-US] Phrase five. OSPF adjacency troubleshooting.

[EMMA|en-US] [LENTO] The adjacency over the new tunnel got stuck in exstart because of an MTU mismatch.

[PAUSA 6s]

[EMMA|en-US] The adjacency over the new tunnel got stuck in exstart because of an MTU mismatch.

[PAUSA 6s]

[EMMA|en-US] Phrase six. Sub-second failover detection.

[EMMA|en-US] [LENTO] With BFD enabled, we detect a silent upstream failure in milliseconds instead of waiting out the hold timer.

[PAUSA 6s]

[EMMA|en-US] With BFD enabled, we detect a silent upstream failure in milliseconds instead of waiting out the hold timer.

[PAUSA 6s]

[EMMA|en-US] Phrase seven. Controlling redistribution risk.

[EMMA|en-US] [LENTO] Mutual redistribution without strict tagging creates a real risk of routing loops and suboptimal paths.

[PAUSA 6s]

[EMMA|en-US] Mutual redistribution without strict tagging creates a real risk of routing loops and suboptimal paths.

[PAUSA 6s]

[EMMA|en-US] Phrase eight. British understatement on a routing change. Match Oliver's calm delivery or adapt the words to your own voice.

[OLIVER|en-GB] [LENTO] With respect, withdrawing that prefix before the secondary peer has stabilised feels a touch optimistic.

[PAUSA 6s]

[OLIVER|en-GB] With respect, withdrawing that prefix before the secondary peer has stabilised feels a touch optimistic.

[PAUSA 6s]

[EMMA|en-US] Strong work. Notice how crisp your rhythm becomes when you group acronyms smoothly instead of pausing awkwardly before every letter.

## Bloco 5 — Desafio rápido

[EMMA|en-US] Three fast scenarios to test your routing fluency under pressure. Answer out loud in every pause, then compare with the model response.

[EMMA|en-US] Challenge one. A manager asks why a backup circuit did not take over immediately when the ISP had an upstream outage. Mention silent failure, BFD, and the BGP hold timer.

[PAUSA 7s]

[EMMA|en-US] The interface stayed up during the upstream fault, so without BFD we waited out the BGP hold timer before failing over.

[EMMA|en-US] Challenge two. A colleague claims AS path prepending guarantees inbound traffic will shift to the secondary carrier. Push back politely and explain why.

[PAUSA 7s]

[EMMA|en-US] Prepending only influences inbound traffic; it never guarantees it, especially if the carrier overrides it with local preference or a more specific prefix.

[EMMA|en-US] Challenge three. Report that after a fiber cut, OSPF reconverged quickly except for one backup tunnel stalled on an MTU mismatch.

[PAUSA 7s]

[OLIVER|en-GB] After the fibre cut, OSPF reconverged swiftly across the backbone, though the backup tunnel adjacency remained stuck in exstart due to an MTU mismatch.

[EMMA|en-US] Quick recap. Be explicit about inbound versus outbound, remember that longest prefix match beats AS path prepending, explain failover through BFD and hold timers, and keep OSPF troubleshooting tied to neighbor states and MTU consistency.

[EMMA|en-US] In lesson thirty-two, we drop down to Layer Two and campus switching: VLANs, trunking, Spanning Tree, PoE power budgets, QoS, and diagnosing link congestion without guessing. See you there.

[MARK|en-US] Catch you in the next one.

[OLIVER|en-GB] Cheers, speak shortly.
