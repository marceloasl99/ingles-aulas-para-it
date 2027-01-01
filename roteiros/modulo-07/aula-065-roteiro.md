# Aula 065 — Escrevendo Change Requests e runbooks inequívocos: pré-condições, rollback plan e critérios de sucesso

## Bloco 1 — Conceito do dia

[EMMA|en-US] Welcome to lesson sixty-five. We have written RFCs, BLUF briefs, diplomatic emails, and async summaries. Today we tackle the document where sloppy English can literally stop a production line: Change Requests and operational runbooks.

[EMMA|en-US] In IT and OT environments, a Change Request, or CR, is the formal request you submit to the Change Advisory Board, or CAB, before touching live systems. A runbook is the step-by-step playbook an engineer executes at three in the morning while half asleep.

[EMMA|en-US] Notice the shift in tone from earlier lessons. In an RFC, nuance and open questions shine. In a Change Request and runbook, ambiguity is the enemy. Every sentence must mean exactly one thing to every reader.

[NARRADOR|pt-BR] Na engenharia de planta e redes, instruções vagas como checar se está tudo certo ou reiniciar o equipamento são bombas-relógio. Em um procedimento operacional, um pronome ambíguo ou um verbo genérico pode fazer o colega de plantão agir no ativo errado.

[EMMA|en-US] Today we cover five non-negotiable pillars of unambiguous change documentation: tight scope and maintenance window, strict preconditions, single-verb execution steps, hard rollback triggers with a tested rollback plan, and measurable success criteria.

## Bloco 2 — Exemplos e contraste

[EMMA|en-US] Start with scope and preconditions. Weak Change Requests say "back up the config first and notify the plant". What config? Which plant? How do you know the backup actually works?

[EMMA|en-US] Strong version: "Precondition one: export running configurations from firewall A and firewall B to the immutable vault and verify checksums match. Precondition two: confirm out-of-band console access works and line four operator has acknowledged the maintenance window."

[EMMA|en-US] Notice the difference. Every precondition is binary: either true or false. Zero room for interpretation before anyone runs the first command.

[EMMA|en-US] Next come execution steps. Always write in the imperative mood with one clear action per step, name the exact asset, and state the expected output. Never write vague pronouns like "restart it".

[EMMA|en-US] Weak step: "Apply the ACL update, restart it, and check if everything looks fine."

[EMMA|en-US] [LENTO] Step four: apply ACL policy version twelve to the primary DMZ firewall. Expected output: rule count increases by six, and active SSH session remains up.

[EMMA|en-US] If the expected output does not appear, the engineer stops immediately instead of improvising. That single discipline turns junior responders into reliable operators.

[EMMA|en-US] Now the heart of any serious Change Request: rollback triggers and the rollback plan. A weak plan simply says "revert if there is an issue". That is not a plan; that is wishful thinking.

[EMMA|en-US] Strong version: "Rollback trigger: initiate backout immediately if PLC polling latency exceeds fifty milliseconds for two consecutive minutes, or if validation is incomplete thirty minutes before window close."

[EMMA|en-US] Notice those two triggers: a technical threshold and a hard clock cutoff. Always define the point of no return so the team never runs out of maintenance time trying to debug forward.

[EMMA|en-US] Finally, measurable success criteria replace fuzzy checklists like "verify system health".

[EMMA|en-US] "Success criteria: zero packet loss across fifty consecutive pings from the historian to PLC rack two, OPC UA sessions green on all twelve lines, and zero critical firewall drops over fifteen minutes."

[EMMA|en-US] Now let us bring in Oliver from London to highlight regional phrasing around change management and approvals.

[OLIVER|en-GB] Core change terminology is happily shared across both regions: Change Request, maintenance window, CAB, and rollback plan are understood identically in Austin and London.

[OLIVER|en-GB] That said, in the United Kingdom you will frequently hear "backout plan" alongside "rollback plan". Both regions distinguish an unplanned outage from scheduled planned downtime, and of course, authorisation uses an S instead of a Z.

[OLIVER|en-GB] Listen to how I write a crisp go or no-go checkpoint in London: "Go no-go checkpoint at zero one fifteen London time. Proceed only once the plant lead gives the go-ahead; otherwise, stand down and restore the baseline snapshot."

[EMMA|en-US] "Give the go-ahead" and "stand down" are wonderfully clear operational phrases. In Austin, we also say "green-light the change" or "abort the change and roll back".

[OLIVER|en-GB] Also watch one classic trap during CAB reviews: distinguishing a standard pre-approved change from a normal or emergency change. Never submit a risky firmware upgrade disguised as a standard change; our reviewers will spot that straight away.

[NARRADOR|pt-BR] E atenção a um erro sutil de vocabulário: muitos brasileiros usam a palavra teste quando querem dizer validação formal pós-mudança. Em inglês de operação, o que garante que a produção voltou saudável são os critérios de sucesso e a verificação pós-implantação, com métricas numéricas claras.

[EMMA|en-US] Remember also to document whether your rollback plan has been tested in a lab. Writing "Rollback tested in staging on April fourteenth" gives CAB approvers immediate confidence. Writing "Rollback untested, manual restore required" flags the honest risk upfront.

[EMMA|en-US] Let us look at two more runbook traps that trip up even experienced engineers. Trap one: hidden assumptions about credentials and permissions.

[EMMA|en-US] Never assume the night-shift engineer has the same elevated privileges you used when drafting the steps. State required roles explicitly in preconditions: "Requires read-write firewall administrator role and temporary PAM ticket approved prior to start."

[EMMA|en-US] Trap two: mixing planning notes inside executable steps. During a maintenance window, nobody wants to read three paragraphs of design history between command four and command five.

[EMMA|en-US] Put architectural background in a short overview block at the top or link straight to the approved ADR. Keep the numbered execution table razor thin: action, asset, expected output, owner.

[EMMA|en-US] One more smart OT detail: explicitly note whether the change affects safety instrumented systems, or SIS, and confirm physical lock-out tag-out status if local field work is involved.

[EMMA|en-US] Writing "No safety instrumented systems touched; software routing policy change only" answers the plant director's very first question before they even open the call.

[OLIVER|en-GB] Hear, hear. On our European audits, documenting dependencies on field personnel and stating clearly whether physical isolation is required will shave half an hour off every CAB review.

[EMMA|en-US] Finally, add a clean communication log block at the end: exact channel or bridge name, who posts the start notice, who posts the completion notice, and who declares an abort if things go sideways.

[EMMA|en-US] Clear ownership prevents duplicated commands when adrenaline kicks in at two in the morning.

## Bloco 3 — Diálogo

[EMMA|en-US] Let us sit inside a Change Advisory Board review. Mark is defending a normal Change Request to update routing policies on the industrial DMZ at the Midwest plant, while Emma and Oliver grill his runbook before granting approval.

[MARK|en-US] Thanks for reviewing CR three hundred eight. The window is Sunday from midnight to three am Central, covering the secondary DMZ firewall pair only.

[EMMA|en-US] I read through the runbook, Mark. The scope is clean, and I like that you named the exact assets. My first concern is step three: it says "disable legacy rule and confirm traffic flows normally".

[EMMA|en-US] What does "normally" mean at one in the morning? If an on-call engineer from Brazil covers your shift, they need a number, not a vibe.

[MARK|en-US] Fair catch. I will rewrite step three to specify expected output: "Confirm Modbus read polling remains active on lines one through four with response times under thirty milliseconds."

[OLIVER|en-GB] Much more straightforward. Now let us look at your rollback plan. You have written "restore backup if the cutover fails". Have you actually rehearsed that restore in the lab, and what is your hard abort time?

[MARK|en-US] We rehearsed the config restore in staging last Tuesday, and it took eleven minutes end-to-end. I missed putting the hard cutoff time in the sheet, though.

[EMMA|en-US] Good that you tested it. Add that evidence directly under the rollback heading, and set a point of no return thirty minutes before the window ends.

[MARK|en-US] Got it: abort threshold at two thirty am Central if post-change validation is not green. That still gives us eleven minutes to revert plus nineteen minutes of safety buffer before the morning shift starts up.

[OLIVER|en-GB] Brilliant. One final question on preconditions. Have you confirmed out-of-band console access works in case the policy change inadvertently severs your management SSH session?

[MARK|en-US] Not yet today, honestly. I will add a pre-flight check requiring physical console verification twenty-four hours prior, and assign a secondary engineer on standby.

[EMMA|en-US] Do those three updates, upload the revised runbook to the ticket, and I am happy to green-light this for Sunday.

[OLIVER|en-GB] Agreed from London. Straightforward, testable, and honest about the failure paths. You have got our sign-off once those lines are in.

[EMMA|en-US] Let us highlight four sharp takeaways from that CAB review. First, Emma caught a classic runbook trap: "confirm traffic flows normally". Replacing "normally" with a numeric threshold removes guesswork under pressure.

[EMMA|en-US] Second, Oliver challenged both rollback readiness and timing: "have you actually rehearsed that restore" and "what is your hard abort time". Untested rollbacks often fail right when you need them most.

[EMMA|en-US] Third, Mark calculated safety buffer explicitly: eleven minutes to roll back plus nineteen minutes of cushion before shift handover. That math wins instant trust from plant leaders.

[EMMA|en-US] Fourth, notice the out-of-band console check. In network and OT change management, never assume your in-band SSH session will survive a firewall or routing edit.

[NARRADOR|pt-BR] Repare também no tom respeitoso da banca de aprovação: ninguém questionou a competência do engenheiro. Todas as perguntas miraram em clareza, tempo de reversão e evidência de teste. Esse é exatamente o espírito de uma revisão de mudanças madura.

[EMMA|en-US] When your runbook reads like an aviation checklist, even a tired engineer at two in the morning executes it cleanly and sleeps well afterward.

[EMMA|en-US] Let us replay that critical exchange between Mark and Oliver on rollback timing and out-of-band console checks.

[OLIVER|en-GB] You have written "restore backup if the cutover fails". Have you actually rehearsed that restore in the lab, and what is your hard abort time?

[MARK|en-US] We rehearsed the config restore in staging last Tuesday, and it took eleven minutes end-to-end. I missed putting the hard cutoff time in the sheet, though.

[OLIVER|en-GB] One final question on preconditions. Have you confirmed out-of-band console access works in case the policy change inadvertently severs your management SSH session?

[EMMA|en-US] Every single question in that replay protects uptime and people. Bring that level of clarity to your own Change Requests, and your approval rate climbs immediately.

## Bloco 4 — Treino ativo

[EMMA|en-US] Time for active shadowing. Seven unambiguous Change Request and runbook sentences. Slow first, then natural speed. Repeat aloud in every pause.

[EMMA|en-US] Phrase one. Writing a binary precondition.

[EMMA|en-US] [LENTO] Export running configurations from both firewalls and verify that checksums match before starting.

[PAUSA 6s]

[EMMA|en-US] Export running configurations from both firewalls and verify that checksums match before starting.

[PAUSA 6s]

[EMMA|en-US] Phrase two. Stating an exact execution step with expected output.

[EMMA|en-US] [LENTO] Apply ACL policy version twelve. Expected output: rule count increases by six, and console remains up.

[PAUSA 6s]

[EMMA|en-US] Apply ACL policy version twelve. Expected output: rule count increases by six, and console remains up.

[PAUSA 6s]

[EMMA|en-US] Phrase three. Defining a measurable rollback trigger.

[EMMA|en-US] [LENTO] Initiate rollback immediately if PLC polling latency exceeds fifty milliseconds for two consecutive minutes.

[PAUSA 6s]

[EMMA|en-US] Initiate rollback immediately if PLC polling latency exceeds fifty milliseconds for two consecutive minutes.

[PAUSA 6s]

[EMMA|en-US] Phrase four. Setting a hard clock cutoff.

[EMMA|en-US] [LENTO] Abort and revert at two thirty am Central if post-change validation is not green.

[PAUSA 6s]

[EMMA|en-US] Abort and revert at two thirty am Central if post-change validation is not green.

[PAUSA 6s]

[EMMA|en-US] Phrase five. Proving rollback readiness honestly.

[EMMA|en-US] [LENTO] Rollback was rehearsed in staging on Tuesday and completed in eleven minutes end-to-end.

[PAUSA 6s]

[EMMA|en-US] Rollback was rehearsed in staging on Tuesday and completed in eleven minutes end-to-end.

[PAUSA 6s]

[EMMA|en-US] Phrase six. Defining numeric success criteria.

[EMMA|en-US] [LENTO] Success criteria: zero packet loss across fifty pings and OPC UA sessions green on all lines.

[PAUSA 6s]

[EMMA|en-US] Success criteria: zero packet loss across fifty pings and OPC UA sessions green on all lines.

[PAUSA 6s]

[OLIVER|en-GB] Phrase seven. Oliver's crisp British go or no-go checkpoint.

[OLIVER|en-GB] [LENTO] Proceed only once the plant lead gives the go-ahead; otherwise, stand down and restore the snapshot.

[PAUSA 6s]

[OLIVER|en-GB] Proceed only once the plant lead gives the go-ahead; otherwise, stand down and restore the snapshot.

[PAUSA 6s]

[EMMA|en-US] Rock solid. Checklist precision keeps plants running safely and earns fast CAB approvals.

## Bloco 5 — Desafio rápido

[EMMA|en-US] Three quick challenges. Answer out loud in the pause, then check our model phrasing.

[EMMA|en-US] Challenge one. Rewrite the vague runbook line "Restart it and check if the network looks okay" into a precise, testable step naming the edge switch and a concrete metric.

[PAUSA 7s]

[EMMA|en-US] Reload edge switch B. Expected output: interface comes back up within ninety seconds with zero packet loss across twenty pings.

[EMMA|en-US] Challenge two. State a dual rollback trigger combining a technical threshold and a hard maintenance window cutoff.

[PAUSA 7s]

[EMMA|en-US] Initiate rollback immediately if error rate exceeds two percent, or thirty minutes prior to window close if validation remains incomplete.

[EMMA|en-US] Challenge three. Give a crisp British go or no-go instruction stating that the change waits for authorisation from the plant manager before proceeding.

[PAUSA 7s]

[OLIVER|en-GB] Hold at the checkpoint until the plant manager confirms authorisation; if approval is delayed past zero one thirty, stand down and revert.

[EMMA|en-US] Quick recap. Great Change Requests and runbooks eliminate ambiguity. Write binary preconditions, single-verb steps with expected output, tested rollback plans with hard clock cutoffs, and numeric success criteria.

[EMMA|en-US] In lesson sixty-six, we move from operational documents to peer collaboration: giving sharp, respectful comments in design reviews, configuration diffs, and code reviews. See you there.

[MARK|en-US] Take care, catch you next time.

[OLIVER|en-GB] Cheers, speak soon.
