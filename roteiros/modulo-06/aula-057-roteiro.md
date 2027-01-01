# Aula 057 — Blameless Post-Mortems e Análise de Causa Raiz (RCA): conduzindo lições aprendidas sem caça às bruxas

## Bloco 1 — Conceito do dia

[EMMA|en-US] Welcome to lesson fifty-seven. In lesson fifty-six, you guided the team through recovery decisions, immutable backups, and ransomware governance. Now the outage is over, systems are stable, and the toughest meeting begins.

[EMMA|en-US] Today we tackle blameless post-mortems and root cause analysis: how to extract honest engineering lessons without turning the review into a witch hunt.

[EMMA|en-US] Many leaders misunderstand the word "blameless". It never means zero accountability, and it never excuses negligence. It assumes skilled engineers acted reasonably given the context, tooling, and information they had at that moment.

[EMMA|en-US] When you punish human error directly, you do not eliminate risk; you simply teach people to hide near misses and stay quiet during the next incident.

[EMMA|en-US] Strong post-mortem facilitation relies on three clean distinctions. First, separate the immediate trigger from systemic root causes. A mistyped command may pull the trigger, while missing guardrails explain why the gun was loaded.

[EMMA|en-US] Second, map contributing factors on a shared timeline in coordinated universal time so everyone argues from verified facts rather than memory or hallway rumors.

[EMMA|en-US] Third, translate every insight into owned remediation actions with clear deadlines and verification tests. Vague promises like "be more careful next time" fix nothing.

[NARRADOR|pt-BR] Um cuidado importante na liderança em inglês é evitar perguntas que soem como interrogatório policial. Perguntar quem esqueceu de atualizar a regra encerra a transparência; perguntar o que impediu o processo de detectar o desvio abre caminho para corrigir o sistema.

[EMMA|en-US] Let's practice the exact verbs, diplomatic reframes, and British nuances that keep a tense post-incident review productive, factual, and respected by executives.

## Bloco 2 — Exemplos e contraste

[EMMA|en-US] Start by setting the ground rules at the opening of the meeting. Notice how calm, matter-of-fact language lowers defensiveness in the first thirty seconds.

[EMMA|en-US] [LENTO] This is a blameless post-mortem. Our goal is to uncover systemic gaps, not to put any individual on trial.

[EMMA|en-US] Now listen at normal meeting speed.

[EMMA|en-US] This is a blameless post-mortem. Our goal is to uncover systemic gaps, not to put any individual on trial.

[EMMA|en-US] Next, replace "who messed up?" questions with systems-focused questions. Notice how the word "allow" shifts focus from personal guilt to missing defenses.

[EMMA|en-US] What allowed an unpatched staging host to retain valid credentials into the historian network without triggering an alert?

[EMMA|en-US] Another high-level upgrade is separating the proximate trigger from contributing factors. Senior architects rarely claim there was one magical root cause in a complex industrial outage.

[EMMA|en-US] The expired certificate was the immediate trigger, yet stale runbooks and missing synthetic checks were the contributing factors that turned a minor glitch into a four-hour outage.

[EMMA|en-US] Also watch how you handle the classic five whys exercise. It works cleanly on a straightforward routing loop, yet can oversimplify a multi-layer cyber incident unless you explicitly branch into detection and response gaps.

[EMMA|en-US] Let's avoid forcing a single linear story here. We need to track both why containment lagged and why the rogue rule passed peer review undetected.

[EMMA|en-US] Notice how senior facilitators also protect psychological safety explicitly when junior engineers join the call. If junior operators stay quiet out of fear, you lose the exact ground-level truth you need most.

[EMMA|en-US] Before we walk through the UTC log, let me flag that near misses are gold here. If anyone spotted an odd warning last week and paused, tell us what made that alert noisy or unclear.

[EMMA|en-US] Another advanced technique is checking for runbook drift. Often an engineer did not ignore documentation; the written procedure simply stopped matching the live network two upgrades ago.

[EMMA|en-US] The runbook still referenced the retired jump host, so the on-call engineer improvised under pressure. Let's treat that documentation drift as a system defect, not an attitude problem.

[EMMA|en-US] Finally, close the gap on action items. Real engineering accountability lives inside specific, verifiable controls assigned to a single owner.

[EMMA|en-US] Every remediation item needs a named owner, a firm target date, and an automated check proving the gap stays closed.

[OLIVER|en-GB] Right, and from London, watch how our terminology softens the room even further. While American tech teams routinely say "post-mortem", many British firms prefer "post-incident review" or "lessons-learned review" so nobody feels they are examining a corpse.

[OLIVER|en-GB] You will also hear us talk about "avoiding the blame game" or refusing to "apportion blame", alongside calling the rapid post-crisis debrief a "wash-up" where Emma's team might call it a "hot wash".

[OLIVER|en-GB] Listen to how I reframe a harsh critique of change control without alienating the operations lead.

[OLIVER|en-GB] Rather than apportioning blame, we ought to recognise there may be a slight gap in how peer reviews are signed off before a change hits production.

[EMMA|en-US] Hear that classic British understatement: "a slight gap in how peer reviews are signed off" actually signals a critical control failure that needs immediate attention. And notice "recognise" and "remediation actions" versus American "action items".

[NARRADOR|pt-BR] Na cultura corporativa brasileira é comum misturar análise técnica com justificativa pessoal, e isso trava a reunião. Em inglês avançado, usar expressões que direcionam o foco para os controles e para os fatos mantém o rigor técnico sem criar hostilidade.

[EMMA|en-US] One quick trap: never say "who is the guilty?" or "find the culpable". Native leaders say "identify the systemic cause", "uncover contributing factors", and "assign ownership for remediation".

## Bloco 3 — Diálogo

[EMMA|en-US] Let's drop into the post-incident review two days after the ransomware scare from lesson fifty-six. Emma facilitates from Austin, Mark represents Midwest plant operations, and Oliver joins from London to keep the RCA sharp and blame-free.

[EMMA|en-US] Thanks for joining, both. Before we pull up the timeline in UTC, quick reminder: this is a blameless review. We are here to harden the system, not replay mistakes to assign guilt.

[MARK|en-US] Fair enough, though I want to own my piece upfront. I approved the firewall exception on that staging box last month and never circled back to revoke it. That one is on me.

[OLIVER|en-GB] Appreciate the candour, Mark. Truly. Still, let us resist the temptation to stop at human memory. If a temporary exception can stay live for thirty days without expiring automatically, the guardrail itself is missing.

[EMMA|en-US] Exactly right. Let's map that onto the timeline. Mark, when that exception stayed open, was there any automated expiry or ticket review alert flagging it?

[MARK|en-US] Not on the legacy OT firewall, no. We track temporary rules in a spreadsheet, and nobody gets pinged when a window lapses. Honestly, during turnaround season, manual tracking falls straight through the cracks.

[EMMA|en-US] That is a textbook contributing factor. So the proximate trigger was the exposed service account, while the systemic gap was manual lifecycle tracking on temporary firewall rules.

[OLIVER|en-GB] Spot on. And I would flag one more contributing factor from our wash-up: the stale golden image carried an outdated agent. We ought to ask why image hygiene fell out of our quarterly cycle rather than singling out the build engineer.

[MARK|en-US] Glad you brought that up. Right now we only rebuild golden images after a major patch cycle, and there is no automated drift check flagging unpatched builds.

[EMMA|en-US] Great. Let's turn both findings into owned remediation actions, not reminders to "stay vigilant". First, automated expiry enforcement on all temporary firewall exceptions, owner Austin network engineering, verified by a monthly audit report.

[OLIVER|en-GB] Second, automated image rebuilds plus cryptographic baseline checks every thirty days. Our team in London are happy to co-own the verification script and share the findings with executive leadership.

[MARK|en-US] Worth adding one quick check on runbooks too. Our emergency isolation procedure still lists an old port number, which slowed down our first operator on shift.

[EMMA|en-US] Great catch, Mark. That is classic runbook drift. Let's add a third verification task: update the isolation runbook and test it during next month's tabletop exercise.

[MARK|en-US] And I will take ownership of migrating the plant spreadsheet into the ticketing workflow by next Friday, with mandatory peer sign-off before any exception goes live.

[EMMA|en-US] Now that is a productive post-mortem. Clear timeline, honest candor, zero witch hunt, and four verifiable controls that actually prevent recurrence.

[EMMA|en-US] Let's break down four key moves from that conversation. First, notice how Mark modeled accountability without defensiveness: "I want to own my piece upfront". Real maturity makes blameless reviews possible.

[EMMA|en-US] Second, hear Oliver intercept self-blame immediately: "let us resist the temptation to stop at human memory". Stopping at "I forgot" guarantees the exact same outage happens next quarter.

[EMMA|en-US] Third, notice the idiom "falls straight through the cracks" for things forgotten inside manual spreadsheets. That phrasing hits instantly with executives in both Austin and London.

[EMMA|en-US] Fourth, check Oliver's British markers: "candour", "wash-up", "our team in London are happy", and "singling out the build engineer". Note also the plural verb after "our team".

[NARRADOR|pt-BR] Repare também em como a Emma rejeitou ações genéricas de atenção e exigiu verificabilidade. Em inglês de gestão de crises, uma ação só está fechada quando existe um responsável único, um prazo firme e um teste automatizado que prove que a falha não volta.

[EMMA|en-US] Let's replay that pivotal moment where Mark tries to take all the blame and Oliver redirects the room straight to systemic guardrails.

[MARK|en-US] Fair enough, though I want to own my piece upfront. I approved the firewall exception on that staging box last month and never circled back to revoke it. That one is on me.

[OLIVER|en-GB] Appreciate the candour, Mark. Truly. Still, let us resist the temptation to stop at human memory. If a temporary exception can stay live for thirty days without expiring automatically, the guardrail itself is missing.

## Bloco 4 — Treino ativo

[EMMA|en-US] Let's shadow eight high-leverage phrases for facilitating blameless post-mortems and crisp root cause analysis. First slow, then natural meeting speed. Repeat out loud in every pause.

[EMMA|en-US] Phrase one. Setting blameless ground rules.

[EMMA|en-US] [LENTO] This is a blameless post-mortem; our goal is to uncover systemic gaps, not put anyone on trial.

[PAUSA 6s]

[EMMA|en-US] This is a blameless post-mortem; our goal is to uncover systemic gaps, not put anyone on trial.

[PAUSA 6s]

[EMMA|en-US] Phrase two. Asking a systems-focused question.

[EMMA|en-US] [LENTO] What allowed an expired exception to remain active without triggering an automated alert?

[PAUSA 6s]

[EMMA|en-US] What allowed an expired exception to remain active without triggering an automated alert?

[PAUSA 6s]

[EMMA|en-US] Phrase three. Separating trigger from contributing factors.

[EMMA|en-US] [LENTO] The expired certificate was the immediate trigger, while missing checks were the contributing factors.

[PAUSA 6s]

[EMMA|en-US] The expired certificate was the immediate trigger, while missing checks were the contributing factors.

[PAUSA 6s]

[EMMA|en-US] Phrase four. Naming manual tracking failure naturally.

[EMMA|en-US] [LENTO] During peak turnaround season, manual spreadsheet tracking falls straight through the cracks.

[PAUSA 6s]

[EMMA|en-US] During peak turnaround season, manual spreadsheet tracking falls straight through the cracks.

[PAUSA 6s]

[EMMA|en-US] Phrase five. Redirecting away from human error.

[EMMA|en-US] [LENTO] Let us resist the temptation to stop at human error when the guardrail itself is missing.

[PAUSA 6s]

[EMMA|en-US] Let us resist the temptation to stop at human error when the guardrail itself is missing.

[PAUSA 6s]

[EMMA|en-US] Phrase six. Defining strong remediation actions.

[EMMA|en-US] [LENTO] Every remediation item needs a named owner, a firm deadline, and an automated verification check.

[PAUSA 6s]

[EMMA|en-US] Every remediation item needs a named owner, a firm deadline, and an automated verification check.

[PAUSA 6s]

[EMMA|en-US] Phrase seven. Avoiding vague advice.

[EMMA|en-US] [LENTO] We need enforceable guardrails, not vague reminders to stay more vigilant next time.

[PAUSA 6s]

[EMMA|en-US] We need enforceable guardrails, not vague reminders to stay more vigilant next time.

[PAUSA 6s]

[EMMA|en-US] Phrase eight. British diplomatic framing with Oliver.

[OLIVER|en-GB] [LENTO] Rather than apportioning blame, we ought to address the slight gap in our peer sign-off process.

[PAUSA 6s]

[OLIVER|en-GB] Rather than apportioning blame, we ought to address the slight gap in our peer sign-off process.

[PAUSA 6s]

[EMMA|en-US] Great rhythm. Calm, analytical, zero defensiveness. That is how executives hear maturity.

## Bloco 5 — Desafio rápido

[EMMA|en-US] Three quick facilitation challenges. Speak out loud during each pause, then compare with our model response.

[EMMA|en-US] Challenge one. An executive interrupts your review and asks whose fault the missed firewall expiry was. Redirect smoothly toward systemic causes.

[PAUSA 7s]

[EMMA|en-US] The manual exception was the trigger, but the systemic gap was having no automated expiry enforcement or alert. Fixing that guardrail protects us regardless of who is on call.

[EMMA|en-US] Challenge two. A colleague proposes the action item "remind engineers to be more careful with golden images". Push back and upgrade it into a verifiable action.

[PAUSA 7s]

[MARK|en-US] Reminders fade under pressure. Let's convert that into an automated thirty-day image rebuild with a named owner and a baseline check before deployment.

[EMMA|en-US] Challenge three. In Oliver's British register, open a post-incident review after a tough outage without sounding defensive or accusatory.

[PAUSA 7s]

[OLIVER|en-GB] Thank you all for joining today's wash-up. Rather than apportioning blame, our focus is reviewing the timeline factually and closing the gaps in our change sign-off process.

[EMMA|en-US] Quick recap. Blameless means systems over scapegoats, never zero accountability. Separate triggers from contributing factors, anchor timelines in UTC, replace vague reminders with verified remediation actions, and listen for UK terms like "wash-up", "post-incident review", and "apportioning blame".

[EMMA|en-US] Once your root causes are fixed, customers and executives ask a sharper question: how reliable are we really? In lesson fifty-eight, we unpack SLA, SLO, MTTR, MTTD, and uptime with surgical precision. See you there.

[MARK|en-US] Take care, catch you next session.

[OLIVER|en-GB] Cheers, speak soon.
