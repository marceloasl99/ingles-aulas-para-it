# Aula 068 — Negociação de escopo, RFPs e SOWs com fornecedores: fechando brechas de responsabilidade

## Bloco 1 — Conceito do dia

[EMMA|en-US] Welcome to lesson sixty-eight. In lesson sixty-seven, we turned ambiguous internal asks into crisp clarifying questions. Now those requirements leave the building and hit vendor procurement: RFPs, statements of work, and scope negotiations.

[EMMA|en-US] A bad statement of work, or SOW, rarely fails because the vendor is malicious. It fails because vague verbs hide unspoken assumptions until go-live week, when everyone suddenly pulls out the contract.

[EMMA|en-US] Watch out for soft verbs that transfer effort without transferring accountability: "assist," "support," "facilitate," and "use commercially reasonable efforts."

[EMMA|en-US] Whenever a draft SOW says "the vendor will support firewall commissioning," read it as a giant warning flag. Who actually writes the rules? Who tests them? Who owns the outage if a rule drops production?

[NARRADOR|pt-BR] Em contratos em inglês, verbos como apoiar ou ajudar abrem brechas caras. Em vez de cobrar esforço genérico, negocie entregas verificáveis, critérios objetivos de aceite e responsáveis claros por cada etapa.

[EMMA|en-US] Three disciplines close almost every SOW loophole. First, replace activities with tangible deliverables and measurable acceptance criteria.

[EMMA|en-US] Second, lock down assumptions, exclusions, and client dependencies, because vendors often quote low and recover margin through change orders once your team misses an undocumented prerequisite.

[EMMA|en-US] Third, nail down change control, documentation handover, and IP ownership of configs and playbooks so you are not locked into paying the vendor forever to run your own plant.

[EMMA|en-US] Let's examine how Austin, the Midwest plant, and London close these gaps before signing.

## Bloco 2 — Exemplos e contraste

[EMMA|en-US] Start by spotting vague accountability language and tightening it in plain, firm English. Never yell "This contract is sneaky." Instead, propose exact redline wording that eliminates guesswork.

[EMMA|en-US] Soft draft wording: "The vendor will assist with network segmentation design and provide guidance during cutover."

[EMMA|en-US] Tightened wording:

[EMMA|en-US] [LENTO] The vendor will deliver a validated zone-and-conduit design document, configure the approved DMZ rules in staging, and complete cutover support until all acceptance tests pass.

[EMMA|en-US] That leaves zero fog over who holds the keyboard. It defines the artifact, the environment, and the finish line.

[EMMA|en-US] Now look at acceptance criteria. Vendors love ending milestones at "delivery" or "installation." Engineers know a sensor sitting in a rack means nothing until it passes validated tests.

[EMMA|en-US] We propose tying milestone sign-off to passing the site acceptance test with zero critical defects and delivering updated network diagrams within ten business days.

[EMMA|en-US] Next is protecting against surprise change orders. Watch for sneaky scope caps like "up to three sites" or "standard templates only" or "assumes ready-to-use firewall infrastructure."

[EMMA|en-US] Could we spell out the client dependencies up front, including exact port counts and maintenance-window requirements, so we avoid mid-project change orders later?

[EMMA|en-US] And never skip the ownership clause for operational artifacts. If the vendor leaves behind undocumented playbooks, your team inherits a black box.

[EMMA|en-US] All site-specific firewall rulebases, asset inventories, and runbooks produced under this statement of work will remain company property upon final payment.

[OLIVER|en-GB] Right, and watch the procurement vocabulary shift when you work with European or British legal teams. In the United States you issue an RFP; here in London we just as often say invitation to tender, or ITT, and refer to the tender process.

[OLIVER|en-GB] Where American contracts invoke "commercially reasonable efforts" or "best efforts," English contracts speak of "reasonable endeavours" or "best endeavours." Their legal force depends on the exact wording and jurisdiction, so always have counsel verify them before signing.

[OLIVER|en-GB] Listen carefully to how a British lead pushes back on a loose SOW clause without escalating prematurely.

[OLIVER|en-GB] [LENTO] As drafted, this section leaves deployment ownership slightly ambiguous. Could we tighten the handover schedule and confirm any variation order requires written sign-off beforehand?

[EMMA|en-US] Good ear! Notice three more UK-to-US swaps on procurement calls. American "change order" becomes "variation order" or "change control note" in the UK. American "punch list" for final minor fixes becomes "snagging list."

[OLIVER|en-GB] And "vendor" becomes "supplier" more often here, while your "attorney" is our "solicitor." Same underlying legal discipline, slightly different labels. Terms like statement of work, MSA, SLA, and acceptance criteria are used identically on both sides of the Atlantic.

[NARRADOR|pt-BR] Um detalhe valioso para brasileiros: cuidado para não traduzir literalmente o conceito de multa contratual como ameaça agressiva. Em negociação executiva de serviços, o padrão mais comum é falar em créditos de serviço ou remédios previstos no SLA.

[EMMA|en-US] One quick line on that exact point. Instead of demanding "punishment," ask calmly about remedies tied to missed commitments.

[EMMA|en-US] If the supplier misses the agreed response SLA during a severity-one event, what service credits or escalation remedies apply under the master services agreement?

[EMMA|en-US] Calm, commercial, and impossible to dismiss.

[EMMA|en-US] Before you even reach the draft SOW stage, apply that same sharpness to your RFP or tender questions. Vague RFP prompts invite artificially low bids filled with hidden exclusions.

[EMMA|en-US] Listen to how strong a clarification question sounds during vendor Q and A.

[EMMA|en-US] Please specify in your proposal which legacy switch families require custom configuration, whether travel and after-hours cutover labor are included in the fixed fee, and what client prerequisites must be ready on day one.

[EMMA|en-US] Notice why that single question pays for itself ten times over. It forces competing bidders to price apples to apples instead of burying labor in assumptions.

[EMMA|en-US] Watch out as well for responsibility splits around training and knowledge transfer. "Provide training" often means one recorded slide deck nobody watches.

[EMMA|en-US] Tighten it into measurable readiness: deliver two hands-on workshops for shift operators, hand over annotated playbooks, and have internal engineers execute one guided failover test before final handover.

[EMMA|en-US] Also confirm what happens when the contract ends or switches vendors. Ask cleanly about offboarding support, credential rotation, and returning company telemetry in an open export format.

[EMMA|en-US] When you build those questions into the SOW early, you stay completely friendly while eliminating every major lock-in surprise later.

## Bloco 3 — Diálogo

[EMMA|en-US] Let's sit in on an internal redline review before sending comments back to the vendor. The company is contracting an external integrator for passive OT asset discovery and DMZ segmentation across the Midwest plant and a European facility.

[EMMA|en-US] Emma, Mark, and Oliver have spotted four expensive gaps in version two of the draft SOW.

[MARK|en-US] I just finished reading the commissioning section, and honestly, it feels like Swiss cheese. They wrote that the vendor will "support deployment of passive sensors as required."

[EMMA|en-US] Yep, that jumps right off the page. "As required" is open to endless debate, and "support" puts the actual labor back on your plant technicians without saying so.

[MARK|en-US] Exactly. And look at the exclusions page. Buried in bullet six, it excludes "non-standard switch hardware and SPAN port troubleshooting." Half our older cabinets in Midwest building two have legacy switches.

[EMMA|en-US] Nice catch. If we sign that untouched, day one turns into a change order fest. We should ask them to list every supported switch model and confirm how many SPAN ports per rack are included in the fixed fee.

[OLIVER|en-GB] I spotted a similar issue on our side of the pond under milestone payments. As drafted, sixty percent triggers on "hardware arrival on site," with the remainder due upon "project completion."

[OLIVER|en-GB] Whilst arrival matters commercially, we have no real definition of completion. There is no mention of factory acceptance testing, site acceptance testing, or a snagging list period.

[EMMA|en-US] Let's push back on that ratio and attach hard gates. Say thirty percent on hardware delivery, forty percent after passing site acceptance tests with zero severity-one gaps, and thirty percent after thirty days of clean operation plus documentation handover.

[OLIVER|en-GB] That is far more balanced. Also, clause nine states the supplier will use "reasonable endeavours" to respond to tuning issues after go-live. That is not an SLA, it is a polite hope.

[MARK|en-US] What should we ask for instead? Explicit four-hour response for production-impacting alerts and next business day for routine tuning?

[OLIVER|en-GB] Spot on. And let us ring-fence the change control language: no out-of-scope work starts, and no variation order is billable, without prior written approval from our project sponsor.

[EMMA|en-US] One last item before we send the redline. Under intellectual property, they want to retain exclusive ownership of "reusable templates and rule scripts." We should carve out our site-specific firewall rulebases, asset inventories, and runbooks so we own what keeps our plant running.

[MARK|en-US] Totally agree. They can keep their generic toolkit; we need full rights to our own network configs and incident docs.

[OLIVER|en-GB] Brilliant. I will fold those wording tweaks into a clean set of tracked changes and circulate them to legal before our call with the supplier on Thursday.

[EMMA|en-US] Sounds like a plan. Once procurement sends the redline, Mark and I will join Thursday's call to hold the line on acceptance testing and commissioning ownership.

[EMMA|en-US] Let's unpack four smart negotiation moves from that huddle. First, Mark caught an exclusion buried on a separate page: legacy switch hardware and SPAN port troubleshooting. Always cross-read scope against exclusions and assumptions.

[EMMA|en-US] Second, Oliver challenged vague milestone language like "project completion" by anchoring payments to concrete acceptance testing and a snagging list period.

[EMMA|en-US] Third, notice the surgical phrase "ring-fence the change control language." In business English, to ring-fence means to draw a strict protective boundary around budget or scope so nothing leaks out.

[EMMA|en-US] Fourth, I separated vendor toolkit IP from site-specific operational artifacts. You never need to fight over a vendor's proprietary software to protect ownership of your own plant's firewall rules and runbooks.

[NARRADOR|pt-BR] Observe o tom de toda a conversa: firme, específico e comercial, sem nunca soar hostil. Na prática, bons fornecedores preferem um escopo fechado porque isso também protege o time deles de retrabalho.

[EMMA|en-US] Let's replay Oliver's milestone critique so you lock in the British commercial cadence.

[OLIVER|en-GB] Whilst arrival matters commercially, we have no real definition of completion. There is no mention of factory acceptance testing, site acceptance testing, or a snagging list period.

## Bloco 4 — Treino ativo

[EMMA|en-US] Seven crisp negotiation phrases to shadow. Repeat out loud in every pause, keeping your tone measured and decisive.

[EMMA|en-US] Phrase one. Replacing soft verbs with owned deliverables.

[EMMA|en-US] [LENTO] Could we replace "assist with commissioning" with explicit ownership of configuration and cutover testing?

[PAUSA 6s]

[EMMA|en-US] Could we replace "assist with commissioning" with explicit ownership of configuration and cutover testing?

[PAUSA 6s]

[EMMA|en-US] Phrase two. Tying milestone payments to acceptance tests.

[EMMA|en-US] [LENTO] We propose tying final milestone sign-off to passing the site acceptance test with zero critical defects.

[PAUSA 6s]

[EMMA|en-US] We propose tying final milestone sign-off to passing the site acceptance test with zero critical defects.

[PAUSA 6s]

[EMMA|en-US] Phrase three. Surfacing hidden client dependencies early.

[EMMA|en-US] [LENTO] Could we spell out client dependencies up front to avoid surprise change orders later?

[PAUSA 6s]

[EMMA|en-US] Could we spell out client dependencies up front to avoid surprise change orders later?

[PAUSA 6s]

[EMMA|en-US] Phrase four. Protecting ownership of site-specific artifacts.

[EMMA|en-US] [LENTO] All site-specific rulebases, asset inventories, and runbooks remain company property upon final payment.

[PAUSA 6s]

[EMMA|en-US] All site-specific rulebases, asset inventories, and runbooks remain company property upon final payment.

[PAUSA 6s]

[EMMA|en-US] Phrase five. Closing the billable change loophole.

[EMMA|en-US] [LENTO] No out-of-scope work is billable without prior written approval from the project sponsor.

[PAUSA 6s]

[EMMA|en-US] No out-of-scope work is billable without prior written approval from the project sponsor.

[PAUSA 6s]

[EMMA|en-US] Phrase six. Asking about SLA remedies calmly.

[EMMA|en-US] [LENTO] If the response SLA is missed, what service credits apply under the master services agreement?

[PAUSA 6s]

[EMMA|en-US] If the response SLA is missed, what service credits apply under the master services agreement?

[PAUSA 6s]

[EMMA|en-US] Phrase seven. British phrasing on variation orders and handover.

[OLIVER|en-GB] [LENTO] Could we tighten the handover schedule and confirm any variation order requires written sign-off beforehand?

[PAUSA 6s]

[OLIVER|en-GB] Could we tighten the handover schedule and confirm any variation order requires written sign-off beforehand?

[PAUSA 6s]

[EMMA|en-US] Sound delivery. Remember, crisp verbs today prevent angry escalation calls six months from now.

## Bloco 5 — Desafio rápido

[EMMA|en-US] Three fast scenarios. Deliver your response out loud during each pause before comparing with our model.

[EMMA|en-US] Challenge one. A draft SOW says "the vendor will support deployment of up to five sensors using commercially reasonable efforts." Push back politely and tighten accountability.

[PAUSA 7s]

[EMMA|en-US] Could we define who configures and validates those five sensors, and tie completion to a documented acceptance test rather than commercially reasonable efforts?

[EMMA|en-US] Challenge two. You notice the vendor lists "legacy network troubleshooting" under exclusions with no inventory detail. Ask to clarify before signing.

[PAUSA 7s]

[EMMA|en-US] To avoid mid-project change orders, could we attach a list of in-scope switch models and confirm what remediation steps sit outside the fixed fee?

[EMMA|en-US] Challenge three. Use British commercial phrasing to lock down variation orders and snagging items before milestone sign-off.

[PAUSA 7s]

[OLIVER|en-GB] Let us ring-fence change control so no variation order proceeds without written approval, and tie final payment to clearing the snagging list.

[EMMA|en-US] Quick recap. Replace soft verbs with deliverables, attach milestones to objective acceptance tests, cross-check exclusions against dependencies, protect ownership of operational artifacts, and watch US versus UK contract labels like change order versus variation order and efforts versus endeavours.

[EMMA|en-US] In lesson sixty-nine, we shift from vendor contracts to internal executives: explaining architectural trade-offs across cost, schedule, security, and complexity to non-technical stakeholders. See you there.

[MARK|en-US] Catch you next time.

[OLIVER|en-GB] Cheers, speak shortly.
