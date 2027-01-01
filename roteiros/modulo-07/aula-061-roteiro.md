# Aula 061 — Escrevendo e defendendo RFCs e Architecture Decision Records (ADRs) com clareza executiva

## Bloco 1 — Conceito do dia

[EMMA|en-US] Welcome to lesson sixty-one, and welcome to module seven: written and asynchronous technical communication. In module six, we simulated a live cyber crisis spanning Brazil, the United States, and the United Kingdom.

[EMMA|en-US] Once the dust settles from a crisis, real engineering leadership shifts from war-room calls to durable writing. Today we unpack two documents that carry serious architectural weight: Requests for Comments, or RFCs, and Architecture Decision Records, or ADRs.

[EMMA|en-US] Many strong engineers write technically accurate documents that still stall in committee. Why? Because they read like a brain dump of vendor specs instead of a structured decision tool for busy peers and executives.

[EMMA|en-US] An RFC is a living proposal open for critique before you build. Its job is to surface blind spots, test alternatives, and invite structured disagreement while changing course is still cheap.

[EMMA|en-US] An ADR is the opposite in spirit. It is a concise, immutable snapshot capturing a decision that has already been made, why you made it, what you rejected, and which trade-offs the company consciously accepted.

[NARRADOR|pt-BR] Na prática, muitos brasileiros confundem os dois documentos ou transformam o registro de decisão em um manual interminável. O segredo está no propósito: um documento busca debate antes da escolha; o outro preserva o histórico depois que o martelo foi batido.

[EMMA|en-US] Think about the language shift between them. An RFC sounds exploratory, curious, and collaborative without sounding insecure. An ADR sounds decisive, accountable, and unambiguous, so an engineer joining two years later understands the constraints you faced.

[EMMA|en-US] Today we will focus on executive clarity: leading with the problem statement, framing alternatives honestly, stating non-goals explicitly, and defending your chosen design calmly when stakeholders push back.

## Bloco 2 — Exemplos e contraste

[EMMA|en-US] Let us start with how to open an RFC so senior reviewers grasp the stakes in thirty seconds. Weak openings bury the real problem behind three paragraphs of history.

[EMMA|en-US] Weak version: "Our remote access setup was built back in twenty nineteen and over time several contractors requested VPN accounts, so we think maybe we should modernize it."

[EMMA|en-US] Now hear an executive-ready problem statement.

[EMMA|en-US] Strong version: "Shared VPN credentials currently grant vendors flat access to level three OT assets. This violates our least-privilege policy and blocks audit sign-off across three plants."

[EMMA|en-US] Notice what changed. Zero fluff, concrete risk, and clear business pressure. Your reader immediately understands why doing nothing is no longer a viable option.

[EMMA|en-US] Next comes the non-goals section, which senior architects love because it stops scope creep before the meeting even starts.

[EMMA|en-US] [LENTO] This RFC proposes replacing shared VPN logins with brokered remote access. It does not cover legacy serial devices or on-site badge controls.

[EMMA|en-US] Saying clearly what is out of scope protects your timeline and prevents reviewers from derailing the thread with unrelated pet projects.

[EMMA|en-US] Now let us move to framing alternatives considered. Weak drafts pretend only one design exists. Credible architects steel-man the options they rejected and explain the exact trade-off.

[EMMA|en-US] "We considered retaining the existing VPN concentrator with tighter firewall rules. We ruled it out because credential sharing would persist and audit logging would remain fragmented."

[EMMA|en-US] That single sentence kills ninety percent of repetitive objections in design reviews. You proved you did your homework.

[EMMA|en-US] Now let us compare American and British executive tone when circulating an RFC for review. Here is how Oliver frames it from London.

[OLIVER|en-GB] When we circulate an RFC across European sites, a flat statement like "we will switch providers next quarter" can rub plant directors up the wrong way. We tend to soften the proposal whilst keeping the argument firm.

[OLIVER|en-GB] Listen to how I would frame it in London: "We would propose migrating to brokered access in phase one, subject to feedback from the plant engineering leads by next Friday."

[OLIVER|en-GB] Notice the phrasing: "we would propose", "subject to feedback", and "plant engineering leads". Asking a reviewer for "a steer" simply means asking for guidance. But if I say the current setup is "not ideal", that is polite British code for "this needs urgent attention".

[EMMA|en-US] In Austin, I am usually a bit more direct. I write: "My recommendation is to move forward with option B. Please add blocking concerns in the comments by Thursday at five Central."

[OLIVER|en-GB] Exactly. And notice the slight wording difference when we talk about documentation itself. Both teams say RFC and ADR identically, and both analyse alternatives and trade-offs.

[OLIVER|en-GB] Yet in the United Kingdom, you will often hear us talk about prioritising the backlog, defending a programme of work, or flagging a risk that the team are hesitant to absorb. Notice "the team are" as a plural collective noun.

[EMMA|en-US] Good catch. In American English, we almost always say "the team is hesitant", we spell analyze and prioritize with a Z, and we talk about a security program rather than a programme.

[NARRADOR|pt-BR] Cuidado com uma armadilha comum aqui: muitos profissionais traduzem "defender uma arquitetura" como se fosse brigar ou se proteger de críticas. Em inglês executivo, defender um documento técnico significa sustentar a escolha com evidências e aceitar que há ganhos e perdas.

[EMMA|en-US] Now let us hear the sharp tone of an ADR, written after the RFC closes. An ADR uses four anchors: status, context, decision, and consequences.

[EMMA|en-US] "Status: accepted. Supersedes ADR fourteen. Decision: we will enforce brokered remote access with hardware tokens for all third-party maintenance sessions into level two and level three zones."

[EMMA|en-US] And do not hide the downside in the consequences section. Writing down negative consequences builds trust.

[EMMA|en-US] "Consequence: initial onboarding takes two additional hours per vendor, and plant operators must book maintenance windows forty-eight hours in advance. This overhead is accepted in exchange for full session recording."

[EMMA|en-US] Notice that phrasing: "accepted in exchange for". That is executive-level architectural writing at its cleanest.

[EMMA|en-US] One more ADR nuance separates senior architects from mid-level writers: lifecycle hygiene. Never silently overwrite an accepted ADR when priorities change two years later.

[EMMA|en-US] Mark the old record as superseded, link straight to the new ADR number, and leave the history intact. That protects institutional memory when audits or leadership changes happen.

[EMMA|en-US] Before we jump into the dialogue, remember the three golden questions every RFC reviewer secretly asks while skimming: why now, what happens if we do nothing, and which option did you reject?

[EMMA|en-US] Answer those three questions on page one, and your review meeting shrinks from ninety minutes of rambling opinions to twenty minutes of focused decisions.

## Bloco 3 — Diálogo

[EMMA|en-US] Let us listen to a realistic design defense call. Mark is pushing back from the Midwest plant on an RFC for brokered remote access, and Oliver joins from London to review audit readiness and ADR wording.

[MARK|en-US] Emma, thanks for sending RFC forty-two ahead of time. The problem statement is crystal clear, but I am worried about the operational friction during an unplanned breakdown.

[MARK|en-US] If a vendor technician cannot get into a PLC within ten minutes at two in the morning, my night shift loses forty thousand dollars an hour.

[EMMA|en-US] That is a completely fair concern, and it is exactly why we kept the emergency path as an open question in section five. I do not want security to paralyze recovery.

[OLIVER|en-GB] May I jump in here? We ran into much the same tension at the Midlands site a fortnight ago. If I may say so, removing the fallback outright would be rather brave during peak production.

[MARK|en-US] "Rather brave" coming from Oliver means it would blow up in our faces, right?

[OLIVER|en-GB] Something along those lines, yes. What worked for us was documenting a break-glass exception right inside the ADR. Time-bound access, dual approval from the shift lead and the SOC, and automatic teardown after two hours.

[EMMA|en-US] I like that. So in the RFC, we update option B to include a break-glass procedure as a mandatory requirement rather than a nice-to-have. Mark, does that close the gap for the night shift?

[MARK|en-US] Mostly, yes. Just make sure the ADR explicitly records that the plant manager owns the break-glass authorization, not IT. Otherwise everyone stalls at two in the morning looking for who holds the key.

[OLIVER|en-GB] Brilliant point. And whilst we are tightening the wording, I suggest adding a clear non-goal confirming that this RFC does not alter local HMI authentication on the line itself.

[EMMA|en-US] Agreed. I will revise RFC forty-two today, tag both of you for final sign-off by Wednesday, and draft ADR twenty-seven once the consensus holds.

[MARK|en-US] Sounds solid. Keep the consequences section blunt about the onboarding delay so procurement knows what they are signing up for.

[OLIVER|en-GB] Hear, hear. Better to put the trade-offs on the table now than explain a surprise to the audit committee next quarter.

[EMMA|en-US] Let us unpack four highlights from that call. First, Mark grounded his objection in concrete business impact: forty thousand dollars an hour during a night-shift breakdown. That forces an architectural solution rather than a vague debate.

[EMMA|en-US] Second, notice how I welcomed the critique instead of getting defensive. I pointed straight to the open question section and framed the RFC as a living document designed for that exact catch.

[EMMA|en-US] Third, hear Oliver's British understatement in action: "removing the fallback outright would be rather brave". In plain terms, he meant it would be reckless. Notice also "a fortnight ago", "whilst", and "brilliant point".

[EMMA|en-US] Fourth, Oliver introduced a classic operational phrase: "break-glass exception". That describes controlled emergency access with strict logging, dual approval, and automatic expiration. Every senior IT and OT architect needs that term ready.

[NARRADOR|pt-BR] Repare na expressão que Emma usou no diálogo para delimitar o que não é obrigatório: o oposto de requisito obrigatório é um recurso desejável, mas não essencial. Em reuniões de revisão, saber separar o que bloqueia aprovação do que fica para depois evita discussões circulares.

[EMMA|en-US] Notice how clean the handoff was at the end: revise the RFC, tag reviewers for sign-off by a specific day, and only then draft the ADR. Never treat a draft proposal as a closed decision.

[EMMA|en-US] Let us replay that pivotal moment between Mark and Oliver so your ear catches the contrast between plant urgency and British understatement.

[MARK|en-US] If a vendor technician cannot get into a PLC within ten minutes at two in the morning, my night shift loses forty thousand dollars an hour.

[OLIVER|en-GB] May I jump in here? We ran into much the same tension at the Midlands site a fortnight ago. If I may say so, removing the fallback outright would be rather brave during peak production.

[EMMA|en-US] Hear how effortlessly those two voices work together: hard dollar exposure on one side, polite but unmistakable risk warning on the other.

[EMMA|en-US] That pairing belongs in every strong RFC defense you run. Quantify the plant risk plainly, welcome operational objections without defensiveness, and turn polite red flags into concrete design controls before you sign the final ADR.

## Bloco 4 — Treino ativo

[EMMA|en-US] Time for active shadowing. Seven high-precision sentences for writing and defending RFCs and ADRs. First slow, then at natural executive speed. Repeat aloud in every pause.

[EMMA|en-US] Phrase one. Crisp RFC problem statement.

[EMMA|en-US] [LENTO] This violates our least-privilege policy and blocks audit sign-off across three plants.

[PAUSA 6s]

[EMMA|en-US] This violates our least-privilege policy and blocks audit sign-off across three plants.

[PAUSA 6s]

[EMMA|en-US] Phrase two. Stating non-goals clearly.

[EMMA|en-US] [LENTO] This RFC does not alter local HMI authentication on the line itself.

[PAUSA 6s]

[EMMA|en-US] This RFC does not alter local HMI authentication on the line itself.

[PAUSA 6s]

[EMMA|en-US] Phrase three. Ruling out an alternative honestly.

[EMMA|en-US] [LENTO] We ruled it out because credential sharing would persist and logging would remain fragmented.

[PAUSA 6s]

[EMMA|en-US] We ruled it out because credential sharing would persist and logging would remain fragmented.

[PAUSA 6s]

[EMMA|en-US] Phrase four. Inviting structured feedback in American style.

[EMMA|en-US] [LENTO] Please add blocking concerns in the comments by Thursday at five Central.

[PAUSA 6s]

[EMMA|en-US] Please add blocking concerns in the comments by Thursday at five Central.

[PAUSA 6s]

[EMMA|en-US] Phrase five. Naming an accepted trade-off in an ADR.

[EMMA|en-US] [LENTO] This onboarding delay is accepted in exchange for full session recording.

[PAUSA 6s]

[EMMA|en-US] This onboarding delay is accepted in exchange for full session recording.

[PAUSA 6s]

[EMMA|en-US] Phrase six. Designing a break-glass exception.

[EMMA|en-US] [LENTO] Emergency access requires dual approval and triggers automatic teardown after two hours.

[PAUSA 6s]

[EMMA|en-US] Emergency access requires dual approval and triggers automatic teardown after two hours.

[PAUSA 6s]

[EMMA|en-US] Phrase seven. Oliver's diplomatic British proposal framing.

[OLIVER|en-GB] [LENTO] We would propose adopting option B, subject to feedback from the plant leads.

[PAUSA 6s]

[OLIVER|en-GB] We would propose adopting option B, subject to feedback from the plant leads.

[PAUSA 6s]

[EMMA|en-US] Well done. Keep those structures in muscle memory. Clear prose beats flashy slides every single time.

## Bloco 5 — Desafio rápido

[EMMA|en-US] Three quick challenges. Respond out loud in the pause, then compare with our model answer.

[EMMA|en-US] Challenge one. Your RFC draft proposes zero-downtime firewall migration, and reviewers keep debating desktop antivirus. Write one spoken line defining a non-goal to shut down scope creep politely.

[PAUSA 7s]

[EMMA|en-US] To keep scope focused, this RFC explicitly excludes endpoint protection and covers only the plant perimeter firewall migration.

[EMMA|en-US] Challenge two. A reviewer asks why you did not simply renew the old vendor contract. Explain that you ruled it out due to missing audit trails and high renewal cost.

[PAUSA 7s]

[EMMA|en-US] We considered renewing the existing contract, but we ruled it out because it lacks immutable audit logs and raises renewal costs materially.

[EMMA|en-US] Challenge three. Draft the opening sentence of an ADR recording that the company accepted a two-hour delay in exchange for stronger resilience, speaking in a calm British register.

[PAUSA 7s]

[OLIVER|en-GB] Status: accepted. We accept a two-hour maintenance overhead in exchange for verified recovery readiness across our European sites.

[EMMA|en-US] Quick recap. RFCs invite structured debate before you build, driven by a sharp problem statement, honest alternatives, and clear non-goals. ADRs preserve the final decision permanently, capturing status, context, decision, and accepted trade-offs without hiding the downsides.

[EMMA|en-US] In lesson sixty-two, we switch from long-form architecture to extreme brevity: executive incident reports and one-pagers using Bottom Line Up Front, or BLUF. See you there.

[MARK|en-US] Catch you in the next one.

[OLIVER|en-GB] Cheers, speak soon.
