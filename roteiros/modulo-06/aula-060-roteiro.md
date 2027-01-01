# Aula 060 — Revisão prática do Módulo 6: Simulação completa de crise cibernética entre Brasil, EUA e Reino Unido

## Bloco 1 — Conceito do dia

[EMMA|en-US] Welcome to lesson sixty, the capstone simulation for module six. Across the past nine sessions, you built the complete toolkit for running IT and OT crises at executive level.

[EMMA|en-US] You started with live troubleshooting, packet captures, and war room command. Then you moved through OT containment, threat intelligence, executive translation, ransomware recovery, blameless post-mortems, reliability metrics, and vendor escalation.

[EMMA|en-US] Today we bring every single piece together in one realistic cross-region cyber crisis connecting our site in Brazil, the Midwest plant, our Austin office, and London.

[EMMA|en-US] No new theory today. Instead, you will hear how senior engineers actually switch gears inside the same hour: jumping from packet loss triage straight into threat containment, supplier accountability, board messaging, and recovery commitments.

[EMMA|en-US] Here is the scenario. At zero two hundred UTC, telemetry from a shared remote gateway linking Brazil and the Midwest plant shows sudden jitter, packet loss, and suspicious outbound beacons. Minutes later, London detects matching indicators of compromise hitting European staging servers.

[NARRADOR|pt-BR] Nesta revisão prática, você assume o papel de liderança técnica do Brasil dentro da sala de crise global. Preste atenção em como o vocabulário muda conforme o interlocutor: precisão técnica com operação, firmeza contratual com o fornecedor e clareza direta com a diretoria.

[EMMA|en-US] Listen closely to how each voice stays calm, structured, and disciplined, even as the crisis escalates across three time zones.

## Bloco 2 — Exemplos e contraste

[EMMA|en-US] Before we drop into the live bridge, let's do a rapid-fire alignment of the six signature switches you will hear across module six.

[EMMA|en-US] Switch one: live triage to containment. Start from neutral evidence, never guesses, then protect safe plant operations before chasing forensics.

[EMMA|en-US] Packet captures show sixty milliseconds of jitter and dropped frames on the gateway. Let's isolate the industrial DMZ conduit immediately and keep production in safe manual fallback.

[EMMA|en-US] Switch two: threat intelligence. Use MITRE Attack for ICS vocabulary cleanly so Austin, London, and Brazil hunt the exact same behavior.

[EMMA|en-US] We are seeing lateral movement attempts over an abused remote service account. Treat those outbound beacons as high-confidence indicators of compromise across all three regions.

[EMMA|en-US] Switch three: ransomware and DRP. Separate backup existence from verified integrity, and tie every option to measurable RPO and RTO clocks.

[EMMA|en-US] Our immutable snapshots pass hash verification in the clean room, giving us a four-hour RTO and zero need to touch unverified decryptors.

[EMMA|en-US] Switch four: reliability metrics. Label MTTR explicitly and distinguish external SLA exposure from internal SLO burn.

[EMMA|en-US] MTTD was eight minutes, and MTTR to restore service tracks at ninety minutes. That burns half our quarterly error budget without breaching the external SLA yet.

[EMMA|en-US] Switch five: vendor escalation. Lock down a single point of contact, time-box diagnostics, and defend access boundaries.

[EMMA|en-US] We will share sanitized logs under NDA, and we need your engineering lead on this bridge with written updates every thirty minutes.

[OLIVER|en-GB] And switch six: transatlantic register during the crisis and the wash-up afterward. On one global call you will hear American operational directness sitting right beside British executive phrasing.

[OLIVER|en-GB] In Austin you hear "vendor", "on-call rotation", "make a decision", "recovery drill", and "post-mortem". In London you often hear "supplier", "on-call rota", "take a decision", "recovery rehearsal", and "post-incident review".

[OLIVER|en-GB] Hear how cleanly both styles align on substance during a cross-region update.

[OLIVER|en-GB] With respect, we cannot afford to be fobbed off whilst our European staging cluster sits exposed. Once the board take a decision on ring-fenced recovery, our team are keen to run a blameless wash-up straightaway.

[EMMA|en-US] Notice there is zero friction between those registers. When you understand both fluently, nothing slows you down on an international bridge.

[NARRADOR|pt-BR] E lembre de uma regra de ouro que atravessa todo o módulo seis: sob pressão, fale em blocos curtos, sempre informando o que sabemos, o que isolamos, quem é o responsável pela próxima ação e em quantos minutos sai a próxima atualização.

[EMMA|en-US] Let's step straight into the global crisis simulation.

## Bloco 3 — Diálogo

[EMMA|en-US] Scene starts at zero two fifteen UTC. The war room is open across Austin, the Midwest plant, London, and Brazil, where you are listening in as the regional incident lead. Let's run all three acts straight through at realistic speed.

[MARK|en-US] War room check-in from the Midwest. At zero two zero two UTC, latency jumped on the industrial DMZ gateway connecting Brazil and our plant historian. Captures show bursty jitter, twelve percent packet loss, and unexpected outbound beacons.

[EMMA|en-US] Thanks, Mark. I am logging you as Midwest operations lead. I will coordinate overall status cadence from Austin, and our lead from Brazil will drive regional containment checks.

[OLIVER|en-GB] Quick threat-intel confirmation from London. Our passive sensors spotted the exact same beacon destination hitting two European staging hosts. Treat those IP addresses as live indicators of compromise linked to credential abuse and lateral movement.

[MARK|en-US] Copy that. I am isolating the shared remote gateway conduit now, keeping the plant line running safely on local fallback. No blind PLC reboots, no disruption to shift safety.

[EMMA|en-US] Good discipline. While Brazil verifies whether their local staging server shares that service account, let's check backup posture in case this turns into ransomware deployment.

[MARK|en-US] Cloud vault object lock is healthy and untouched. Our offline historian golden images are heading into the clean room now for hash verification and persistence scans. Early estimate gives us a four-hour RTO and minimal RPO loss.

[OLIVER|en-GB] Brilliant. Now here is the twist: the affected gateway patch came from an external supplier overnight. Their Tier-one desk just offered us a generic reboot script. With the greatest respect, that is not quite going to cut it on a priority-one bridge.

[EMMA|en-US] Agreed. Mark, keep those cropped packet captures ready. I am escalating straight to their duty manager and demanding a single point of contact, an engineering lead on their EMEA on-call rota, and written updates every thirty minutes.

[MARK|en-US] And I will share sanitized syslog excerpts only under NDA. If they ask for remote shell access into the plant DMZ, it happens strictly through a supervised, recorded session.

[OLIVER|en-GB] Solid boundary. Now let's align our board summary before Austin sends the executive update. What is the plain-language business impact right now?

[EMMA|en-US] Here is the executive headline: production remains safe and running on manual fallback, customer data shows no confirmed exfiltration yet, and containment stopped lateral movement within twelve minutes of detection.

[OLIVER|en-GB] Sharp and measured. Add the commercial clock: MTTD hit eight minutes, and restoring inside four hours keeps us clear of external SLA service credits, though the maths burns a steep chunk of our internal quarterly error budget.

[MARK|en-US] Wait, let me flag one question executives always ask next. If this escalates into double extortion, do we mention ransomware payment options in the initial note?

[OLIVER|en-GB] We simply state that legal counsel and our cyber insurer are engaged before the board take any formal decision, and that verified ring-fenced recovery remains our recommended path.

[EMMA|en-US] Locked. Next status checkpoint is in twenty minutes sharp. And once service is stable and we confirm full root-cause resolution, we schedule a blameless post-incident review anchored on UTC timelines, systemic gaps, and owned remediation actions.

[OLIVER|en-GB] Spot on. Our team in London are ready to co-lead the wash-up with Brazil and Austin so the entire organisation captures the lessons cleanly.

[EMMA|en-US] Now pause and appreciate what just happened inside that three-minute crisis call. You heard five critical executive transitions executed seamlessly.

[EMMA|en-US] First, Mark bridged troubleshooting directly into safe containment: objective jitter and packet loss numbers, then isolating the conduit while preserving manual fallback.

[EMMA|en-US] Second, Oliver tied London telemetry back to threat intelligence using IoCs and lateral movement, avoiding speculation and keeping both regions hunting the same footprint.

[EMMA|en-US] Third, recovery and governance fired automatically: object lock verified, clean-room hash scan, four-hour RTO, legal counsel engaged before any ransom discussion, and ring-fenced recovery recommended.

[EMMA|en-US] Notice that crucial leadership habit: never wait until systems go dark to verify your recovery posture. Run clean-room checks in parallel while containment finishes.

[EMMA|en-US] Fourth, both Emma and Oliver enforced ruthless vendor discipline without raising their voices: rejecting the reboot script, demanding the on-call rota lead, sharing sanitized logs only, and logging SLA clocks.

[EMMA|en-US] Fifth, the close looked forward to reliability and culture: accurate MTTD, separated recovery versus resolution, honest error-budget burn, and a firm commitment to a blameless wash-up rather than finger-pointing.

[NARRADOR|pt-BR] Repare também em como nenhuma voz entrou em pânico ou despejou siglas soltas para impressionar. Cada fala entregou fato verificado, impacto real, limite de segurança e próximo passo com prazo fechado. Essa é a marca registrada do inglês executivo de nível avançado.

[EMMA|en-US] Let's replay that crisp executive summary exchange so you lock in the rhythm of turning chaos into boardroom clarity.

[OLIVER|en-GB] Solid boundary. Now let's align our board summary before Austin sends the executive update. What is the plain-language business impact right now?

[EMMA|en-US] Here is the executive headline: production remains safe and running on manual fallback, customer data shows no confirmed exfiltration yet, and containment stopped lateral movement within twelve minutes of detection.

[OLIVER|en-GB] Sharp and measured. Add the commercial clock: MTTD hit eight minutes, and restoring inside four hours keeps us clear of external SLA service credits, though the maths burns a steep chunk of our internal quarterly error budget.

## Bloco 4 — Treino ativo

[EMMA|en-US] Eight capstone phrases covering every pillar of module six. Shadow slowly first, then at live global-bridge pace. Speak out loud during every pause.

[EMMA|en-US] Phrase one. Live triage backed by captures.

[EMMA|en-US] [LENTO] Captures show bursty jitter, packet loss, and unexpected outbound beacons on the shared industrial gateway.

[PAUSA 6s]

[EMMA|en-US] Captures show bursty jitter, packet loss, and unexpected outbound beacons on the shared industrial gateway.

[PAUSA 6s]

[EMMA|en-US] Phrase two. Safe OT containment.

[EMMA|en-US] [LENTO] We are isolating the shared conduit now while keeping the production line safely on manual fallback.

[PAUSA 6s]

[EMMA|en-US] We are isolating the shared conduit now while keeping the production line safely on manual fallback.

[PAUSA 6s]

[EMMA|en-US] Phrase three. Sharing threat intelligence across regions.

[EMMA|en-US] [LENTO] Treat those outbound destinations as active indicators of compromise linked to credential abuse.

[PAUSA 6s]

[EMMA|en-US] Treat those outbound destinations as active indicators of compromise linked to credential abuse.

[PAUSA 6s]

[EMMA|en-US] Phrase four. Executive plain-language crisis headline.

[EMMA|en-US] [LENTO] Production remains safe on manual fallback, and containment stopped lateral movement within twelve minutes.

[PAUSA 6s]

[EMMA|en-US] Production remains safe on manual fallback, and containment stopped lateral movement within twelve minutes.

[PAUSA 6s]

[EMMA|en-US] Phrase five. Clean-room ransomware recovery posture.

[EMMA|en-US] [LENTO] Object lock is untouched, and clean-room validation puts our verified RTO at four hours.

[PAUSA 6s]

[EMMA|en-US] Object lock is untouched, and clean-room validation puts our verified RTO at four hours.

[PAUSA 6s]

[EMMA|en-US] Phrase six. Reliability metrics and error budget.

[EMMA|en-US] [LENTO] Restoring within four hours avoids external SLA credits, yet consumes half our internal error budget.

[PAUSA 6s]

[EMMA|en-US] Restoring within four hours avoids external SLA credits, yet consumes half our internal error budget.

[PAUSA 6s]

[EMMA|en-US] Phrase seven. Vendor boundary under pressure.

[EMMA|en-US] [LENTO] We will share sanitized logs under NDA and require supervised access through our remote gateway.

[PAUSA 6s]

[EMMA|en-US] We will share sanitized logs under NDA and require supervised access through our remote gateway.

[PAUSA 6s]

[EMMA|en-US] Phrase eight. British closure setting up the post-incident review.

[OLIVER|en-GB] [LENTO] Once service is stable, we shall run a blameless wash-up focused on systemic gaps and owned actions.

[PAUSA 6s]

[OLIVER|en-GB] Once service is stable, we shall run a blameless wash-up focused on systemic gaps and owned actions.

[PAUSA 6s]

[EMMA|en-US] Outstanding work. You just rehearsed an entire global crisis playbook in executive English.

## Bloco 5 — Desafio rápido

[EMMA|en-US] Final module six test: three live prompts putting you in the seat as regional incident lead from Brazil. Answer out loud during every pause, then compare with the model response.

[EMMA|en-US] Challenge one. Open the Brazil war-room check-in: report anomalous latency and beacons, confirm safe containment, and state your next update window.

[PAUSA 8s]

[MARK|en-US] Brazil check-in: captures confirm latency spikes and suspicious outbound beacons on the shared gateway. We isolated the conduit, kept operations safe in manual fallback, and will post the next verified update in twenty minutes.

[EMMA|en-US] Challenge two. Brief a non-technical director on ransomware posture in two crisp sentences, mentioning verified backups, RTO, and why legal counsel is engaged first.

[PAUSA 8s]

[EMMA|en-US] Our immutable backups passed verification in a clean room, putting recovery at a four-hour RTO without trusting external decryptors. Legal counsel and our cyber insurer are already engaged before leadership makes any formal decision.

[EMMA|en-US] Challenge three. In Oliver's calm British register, reject a supplier's scripted checklist and close by committing to a blameless post-incident review once stability returns.

[PAUSA 8s]

[OLIVER|en-GB] With respect, scripted checklists are not quite going to cut it on a priority-one bridge; please loop in your EMEA on-call rota lead straightaway. Once we restore stability, our team are committed to a blameless wash-up focused on systemic remediation.

[EMMA|en-US] Congratulations on completing module six. You can now diagnose live outages, command a war room, contain OT safely, and translate cyber risk for non-technical executives.

[EMMA|en-US] You also govern ransomware recovery, run blameless post-mortems, explain reliability metrics precisely, and hold emergency vendors accountable across American and British calls.

[EMMA|en-US] Surviving the crisis is only half the job; next you have to put permanent architectural decisions in writing so executives approve them cleanly.

[EMMA|en-US] In module seven, lesson sixty-one kicks off written technical communication with RFCs and Architecture Decision Records written with executive clarity. See you there.

[MARK|en-US] Huge milestone. Catch you in module seven.

[OLIVER|en-GB] Well done, truly. Speak soon in lesson sixty-one.
