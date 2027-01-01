# Aula 067 — Lidando com requisitos ambíguos: fazendo perguntas de esclarecimento precisas em texto e áudio

## Bloco 1 — Conceito do dia

[EMMA|en-US] Welcome to lesson sixty-seven. In lesson sixty-six, we practiced reviewing finished designs and configs with rigor and respect. Today we tackle the messier problem that happens before anyone writes a single line of configuration: ambiguous requirements.

[EMMA|en-US] Every senior engineer knows these vague tickets. "Make the plant network more secure." "Stream historian data to the cloud in real time." "Roll out multi-factor authentication everywhere by quarter end."

[EMMA|en-US] Junior professionals usually react in one of two bad ways. Either they silently guess and build the wrong thing, or they reply with a giant open-ended question like "Can you send more details?"

[EMMA|en-US] Broad questions bounce right back with vague answers. Senior engineers ask precision questions that force decisions on scope, constraints, failure modes, and success metrics.

[NARRADOR|pt-BR] Na prática, dizer apenas que precisa de mais detalhes costuma travar o projeto. Perguntas boas oferecem opções concretas, limites mensuráveis e uma suposição padrão para que o outro lado responda rápido.

[EMMA|en-US] Think of clarifying questions as three tools. First, quantify fuzzy adjectives like fast, secure, seamless, or real time into real numbers.

[EMMA|en-US] Second, probe boundaries and exclusions: what is explicitly in scope, what cannot go down, and what is deferred to phase two.

[EMMA|en-US] Third, use default-assumption framing in async writing. State what you will build unless corrected by a specific deadline, so silence does not stall delivery for two weeks.

[EMMA|en-US] Let's walk through real examples across Austin, the Midwest plant, and London.

## Bloco 2 — Exemplos e contraste

[EMMA|en-US] Start by unpacking fuzzy words. Whenever a stakeholder asks for "real-time telemetry," do not nod and start provisioning infrastructure. Real time can mean ten milliseconds for a control loop, five seconds for a dashboard, or fifteen minutes for finance.

[EMMA|en-US] [LENTO] When you say real time, are we aiming for sub-second updates, or would five-minute batches meet the business need?

[EMMA|en-US] That single question often cuts project cost and OT security risk in half. Batching outbound data through a buffer looks totally different from streaming directly off production controllers.

[EMMA|en-US] Now try a constraint question. This uncovers hidden dealbreakers early, before architecture commitments harden.

[EMMA|en-US] What is our tolerance for scheduled downtime during cutover, and is there a maintenance window locked on the plant calendar?

[EMMA|en-US] Look at what happens when you compare a weak question with a boundary question on scope. Weak: "Does this cover all plants?"

[EMMA|en-US] Strong: "Are we scoping this solely for the Midwest plant in phase one, with European sites deferred to next quarter, or do both regions need to land together?"

[EMMA|en-US] Notice how easy that is to answer in Slack, Teams, or email. Even a busy vice president can reply in ten seconds: "Midwest first, Europe in Q two."

[EMMA|en-US] Next is default-assumption framing. This is a superpower in async engineering communication across time zones.

[EMMA|en-US] [LENTO] Absent other constraints, I will assume read-only access for analytics users and no write path back into the plant floor. Please flag by Thursday if that does not hold.

[EMMA|en-US] You protect safety, document your assumption in writing, and avoid turning every tiny detail into a thirty-minute status call.

[EMMA|en-US] Also learn how to ask about failure modes without sounding paranoid. People often specify the happy path and forget what happens when links vanish.

[EMMA|en-US] If the WAN link drops for six hours, should the edge collector buffer locally and backfill once connectivity returns, or is dropping older intervals acceptable?

[OLIVER|en-GB] Right, and here is how we tend to phrase clarification requests from the London side. Notice how we frame questions to protect the relationship whilst still pinning down slippery wording.

[OLIVER|en-GB] Rather than saying "Your requirement is unclear," which sounds blunt, we often say "Could we flesh out what success looks like here?" or "It would help to nail down a couple of grey areas before we commit resource."

[OLIVER|en-GB] Listen carefully to that nuance.

[OLIVER|en-GB] [LENTO] Before we commit resource, could we clarify whether "everywhere" includes legacy vendor-managed equipment, or whether those assets are out of scope for this tranche?

[EMMA|en-US] Catch two subtle British touches from Oliver: "resource" used as an uncountable noun, and "tranche" meaning a phased batch or funding slice. On American calls, you usually hear "resources" or "engineering capacity," and "phase" or "wave."

[OLIVER|en-GB] Exactly. And where Americans ask for a "ballpark" target or "reach out to touch base," we often ask for an "indicative target" and "pin down the edge cases" so we avoid scope creep later on.

[NARRADOR|pt-BR] Repare também em um erro sutil: quando um requisito parece simples demais em inglês, confirmar por escrito o que ficou fora do escopo evita surpresas caras na entrega final.

[EMMA|en-US] One final technique works wonders in live calls when someone dumps a messy paragraph on you verbally. Play back the ambiguity as a tight summary, then isolate the one decision you need right now.

[EMMA|en-US] Let me make sure I am reading this right. You need dashboard visibility before month end, zero production interruption, and automated alerting. If we can only guarantee two of those on that timeline, which one bends?

[EMMA|en-US] That question stops vague urgency cold and turns it into an executive prioritization choice.

[EMMA|en-US] Notice one subtle difference between text and live audio when clarifying requirements. In text, list numbered questions with short options so busy stakeholders can answer inline: "One: yes. Two: option B. Three: deferred."

[EMMA|en-US] In audio, resist dumping five questions in a single breath. Ask one question, wait through the pause, confirm the answer out loud, and only then move to the next point.

[EMMA|en-US] Listen to how clean a live playback sounds when you summarize a messy conversation before hanging up.

[EMMA|en-US] Just to play back what we locked in: phase one covers Midwest only, read-only historian exports every five minutes, and we will revisit European expansion after the thirty-day review. Did I miss anything?

[EMMA|en-US] That playback takes fifteen seconds and prevents ninety percent of the "wait, I thought we agreed on something else" emails two weeks later.

[EMMA|en-US] Also watch out for stakeholders who answer a technical question with a brand name or a buzzword. If someone says "just make it cloud-native" or "use zero trust," unpack it kindly into concrete requirements.

[EMMA|en-US] When you say zero trust for contractor access, are we requiring per-session approvals, device posture checks, and encrypted session recording, or starting solely with identity and least privilege?

## Bloco 3 — Diálogo

[EMMA|en-US] Let's hear this in action. Leadership dropped a three-line request into the channel: "We need real-time visibility from the Midwest plant historian into the global analytics portal by next month. Keep it secure and seamless."

[EMMA|en-US] Emma, Mark, and Oliver jump on a fast scoping call to decide which clarifying questions to send back before anyone writes a design doc.

[MARK|en-US] So I read that request twice and still have no idea what "real time" or "seamless" means to them. If we guess wrong, we will either blow the timeline or violate our Industrial DMZ rules.

[EMMA|en-US] Agreed. Let's tighten the request into four concrete questions we can drop in the thread today. First one has to quantify freshness.

[MARK|en-US] Right. On the plant side, historian tags update every second, but pushing raw one-second feeds straight out of level three is a totally different lift than batching every five minutes through a staging mirror.

[EMMA|en-US] Good. So question one asks whether business decisions truly require sub-second latency, or whether five-minute or fifteen-minute batches cover the reporting need.

[OLIVER|en-GB] And let us tack on the direction of travel. "Visibility" implies read-only, which is straightforward, yet stakeholders occasionally assume operators can tweak setpoints back from the portal.

[OLIVER|en-GB] Worth wording it explicitly: can we confirm this feed is strictly unidirectional, with no control or write-back path into operational systems?

[MARK|en-US] Crucial call. If someone expects remote write-back, that changes the whole security architecture and triggers a safety review.

[EMMA|en-US] What about "next month"? We should ask what counts as done for that date. Are they expecting raw historian tags in a sandbox, or a hardened, audited production dashboard?

[MARK|en-US] And add maintenance windows to that. We only have one four-hour Sunday window left next month. If this needs sensor changes or firewall reloads, we need to know by Friday.

[OLIVER|en-GB] Do not forget scope across regions either. They wrote "global analytics portal." Does this tranche cover only the Midwest historian first, or are they expecting European sites plugged in straightaway?

[EMMA|en-US] Love that. Let's also check resilience and data retention. If the WAN link goes down overnight, do they need local store-and-forward buffering to backfill missing rows, or is a short gap tolerable for analytics?

[MARK|en-US] And let's protect ourselves with a default assumption so the thread does not sit idle for a week while everyone travels.

[EMMA|en-US] Yes. I will close the message with: "Unless we hear otherwise by Thursday noon, we will scope phase one as Midwest only, unidirectional read-only, five-minute batches from the DMZ mirror, with local buffering for twenty-four hours."

[OLIVER|en-GB] That is crisp and entirely reasonable. It frames our assumptions sensibly whilst making it effortless for leadership to push back on whichever piece does not match their expectation.

[MARK|en-US] Watch how fast we get real answers when we make them choose between options instead of asking them to write a spec from scratch.

[EMMA|en-US] Notice four moves in that exchange. First, instead of complaining about a bad ticket, the team turned every vague buzzword into a measurable axis: "real time" became latency, "secure" became unidirectional flow, and "global" became site scope.

[EMMA|en-US] Second, Mark tied every question back to physical reality on the floor: a four-hour Sunday maintenance window and safety reviews for write-back.

[EMMA|en-US] Third, Oliver sharpened subtle wording risks like "straightaway," "tranche," and "whilst" to expose whether stakeholders secretly expected write access or European sites on day one.

[EMMA|en-US] Fourth, the closing default assumption converts silence into alignment. When executives see a written baseline with a deadline, they reply fast if something actually matters.

[NARRADOR|pt-BR] Repare como essa postura evita dois extremos perigosos: dizer sim para tudo no escuro ou parecer burocrático demais pedindo um documento perfeito antes de começar qualquer conversa.

[EMMA|en-US] Let's replay Oliver's sharp unidirectional question once more.

[OLIVER|en-GB] Worth wording it explicitly: can we confirm this feed is strictly unidirectional, with no control or write-back path into operational systems?

## Bloco 4 — Treino ativo

[EMMA|en-US] Seven high-value clarifying questions to drill out loud. Match the calm, decisive pace during every pause.

[EMMA|en-US] Phrase one. Quantifying a fuzzy adjective.

[EMMA|en-US] [LENTO] When you say real time, do we need sub-second updates, or would five-minute batches meet the need?

[PAUSA 6s]

[EMMA|en-US] When you say real time, do we need sub-second updates, or would five-minute batches meet the need?

[PAUSA 6s]

[EMMA|en-US] Phrase two. Locking down unidirectional boundaries.

[EMMA|en-US] [LENTO] Can we confirm this feed is strictly unidirectional, with no write-back path into operational systems?

[PAUSA 6s]

[EMMA|en-US] Can we confirm this feed is strictly unidirectional, with no write-back path into operational systems?

[PAUSA 6s]

[EMMA|en-US] Phrase three. Separating phase one from later waves.

[EMMA|en-US] [LENTO] Are we scoping this solely for the Midwest plant in phase one, with European sites deferred to next quarter?

[PAUSA 6s]

[EMMA|en-US] Are we scoping this solely for the Midwest plant in phase one, with European sites deferred to next quarter?

[PAUSA 6s]

[EMMA|en-US] Phrase four. Asking about offline failure modes.

[EMMA|en-US] [LENTO] If the WAN link drops for six hours, should the collector buffer locally and backfill afterward?

[PAUSA 6s]

[EMMA|en-US] If the WAN link drops for six hours, should the collector buffer locally and backfill afterward?

[PAUSA 6s]

[EMMA|en-US] Phrase five. Setting a crisp default assumption.

[EMMA|en-US] [LENTO] Unless we hear otherwise by Thursday, we will scope read-only access and five-minute batches.

[PAUSA 6s]

[EMMA|en-US] Unless we hear otherwise by Thursday, we will scope read-only access and five-minute batches.

[PAUSA 6s]

[EMMA|en-US] Phrase six. Forcing prioritization when constraints collide.

[EMMA|en-US] [LENTO] If we can only guarantee two of those on that timeline, which constraint bends?

[PAUSA 5s]

[EMMA|en-US] If we can only guarantee two of those on that timeline, which constraint bends?

[PAUSA 5s]

[EMMA|en-US] Phrase seven. British phrasing to clarify before committing capacity.

[OLIVER|en-GB] [LENTO] Before we commit resource, could we pin down whether legacy assets are out of scope for this tranche?

[PAUSA 6s]

[OLIVER|en-GB] Before we commit resource, could we pin down whether legacy assets are out of scope for this tranche?

[PAUSA 6s]

[EMMA|en-US] Great rhythm. Try using one default-assumption sentence in your very next ambiguous Slack or Teams thread.

## Bloco 5 — Desafio rápido

[EMMA|en-US] Three quick prompts. Answer out loud in the pause before hearing our model phrasing.

[EMMA|en-US] Challenge one. A manager asks you to "make remote vendor access more secure ASAP." Ask one tight question that quantifies scope or boundary.

[PAUSA 7s]

[EMMA|en-US] When you say more secure, are we targeting mandatory multi-factor and session recording for all external vendors, or solely remote access into level three assets first?

[EMMA|en-US] Challenge two. A ticket says "keep historical logs available easily." Write out loud a default assumption with a deadline so work does not stall.

[PAUSA 7s]

[EMMA|en-US] Unless I hear otherwise by Wednesday noon, I will assume ninety days of hot searchable storage and twelve months in cold archive.

[EMMA|en-US] Challenge three. Use British corporate polish to ask for clarification on fuzzy edge cases before assigning engineering effort.

[PAUSA 7s]

[OLIVER|en-GB] Before we commit resource, could we flesh out a couple of grey areas around outage tolerance and fallback ownership?

[EMMA|en-US] Quick recap. Replace broad questions with options, quantify fuzzy adjectives, confirm boundaries and failure modes, and close async messages with a written default assumption and deadline.

[EMMA|en-US] In lesson sixty-eight, we take well-scoped requirements straight into vendor negotiations: reading RFPs and SOWs closely to close expensive responsibility loopholes before anyone signs. See you there.

[MARK|en-US] Talk soon, stay sharp.

[OLIVER|en-GB] Cheers, catch you next time.
