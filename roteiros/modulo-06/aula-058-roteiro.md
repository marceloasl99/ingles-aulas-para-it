# Aula 058 — Métricas de confiabilidade: SLA, SLO, MTTR, MTTD e uptime explicados com precisão

## Bloco 1 — Conceito do dia

[EMMA|en-US] Welcome to lesson fifty-eight. In lesson fifty-seven, you led a blameless post-mortem and assigned verified remediation actions. Immediately afterward, executives and clients ask a sharper question: how reliable is our platform, and did we breach our commitments?

[EMMA|en-US] Today we break down reliability metrics: SLA, SLO, SLI, error budget, MTTD, MTTR, and uptime, so you can explain availability and risk with surgical precision.

[EMMA|en-US] Nothing drains credibility faster on a senior engineering call than mixing up an internal objective with a contractual agreement, or quoting MTTR without saying what the R actually stands for.

[EMMA|en-US] First, separate the three reliability tiers. An SLI, or service level indicator, is the raw measured signal, like successful API requests or historian query latency.

[EMMA|en-US] An SLO, or service level objective, is the internal engineering target built on that signal, giving your team a realistic safety margin.

[EMMA|en-US] An SLA, or service level agreement, is the external contract promising remedies, usually service credits, if performance drops below a looser threshold.

[EMMA|en-US] Second, track the clock of an incident. MTTD is mean time to detect: how long before monitoring spots a real problem.

[EMMA|en-US] MTTR needs explicit definition every time you say it, because teams use the R for restore, recover, repair, or resolve. Always clarify which one you mean.

[NARRADOR|pt-BR] Esse detalhe separa quem apenas decora siglas de quem lidera operações globais. Um tempo médio de restauração costuma ser muito menor do que o tempo médio de resolução definitiva da causa raiz; misturar os dois números em uma reunião gera ruído imediato com a diretoria.

[EMMA|en-US] Third, know the math behind the nines of uptime, and remember how these ongoing metrics differ from RPO and RTO, which measure disaster recovery objectives from lesson fifty-six.

## Bloco 2 — Exemplos e contraste

[EMMA|en-US] Start by framing the SLO versus SLA buffer. Senior architects never set their internal SLO identical to the client-facing SLA because one bad afternoon leaves zero room to maneuver.

[EMMA|en-US] [LENTO] Our contractual SLA guarantees ninety-nine point nine percent uptime, while our internal SLO targets ninety-nine point nine five percent to preserve a buffer.

[EMMA|en-US] Listen at natural executive speed.

[EMMA|en-US] Our contractual SLA guarantees ninety-nine point nine percent uptime, while our internal SLO targets ninety-nine point nine five percent to preserve a buffer.

[EMMA|en-US] Now connect that gap to error budgets. One hundred percent minus the SLO equals your allowable unreliability for releases, experiments, and incidents.

[EMMA|en-US] We burned eighty percent of our monthly error budget during Tuesday's outage, so non-critical deployments are frozen until reliability stabilizes.

[EMMA|en-US] Memorize the rough yearly downtime behind the classic nines so you never stall in front of a CFO.

[EMMA|en-US] Three nines, or ninety-nine point nine percent, allows roughly eight point seven six hours of downtime a year. Four nines cuts that sharply to about fifty-two point six minutes per year.

[EMMA|en-US] And five nines allows barely five point two six minutes annually, which is why promising five nines across legacy plant networks is rarely realistic or cost-effective.

[EMMA|en-US] Remember also the intermediate step teams often quote: three and a half nines, or ninety-nine point nine five percent, leaves roughly four point three eight hours of downtime across an entire year.

[EMMA|en-US] Keep recovery metrics distinct from reliability metrics too. RPO and RTO measure your ceiling during a major disaster, whereas MTTD, MTTR, and SLOs track everyday operational health across normal quarters.

[EMMA|en-US] Next, demonstrate precision with MTTD and MTTR. Notice how I explicitly label recovery versus root-cause resolution right inside the sentence.

[EMMA|en-US] Our MTTD dropped to six minutes after deploying passive alerts, and MTTR, measured to service restoration, fell from forty-five minutes to eighteen. Full root-cause resolution averaged three days.

[EMMA|en-US] Also distinguish availability from reliability. A system that flaps briefly twenty times a week might still brag about impressive uptime percentages while wrecking production shifts.

[EMMA|en-US] Add one subtle point executives love hearing: mean time between failures, or MTBF, paired with rolling windows. Knowing a line runs smoothly for nine hundred hours between glitches gives far better context than one raw average.

[EMMA|en-US] Watch out for averages hiding painful outliers too. A median recovery time of ten minutes sounds great until one brutal eight-hour Sunday outage breaks every shift schedule in the region.

[OLIVER|en-GB] Right, and from London there are three real transatlantic nuances worth flagging before you present these numbers globally. First, the core acronyms, SLA, SLO, SLI, MTTD, MTTR, and uptime, are completely identical in Britain and the United States.

[OLIVER|en-GB] Where phrasing splits is around maths and contracts. Americans say "math" and "zero point one percent"; in Britain we say "maths", often write "per cent" as two words, and frequently read zero as "nought", as in "nought point one per cent".

[OLIVER|en-GB] Second, be careful with the word "penalty" in commercial calls. Under English contract law, true punitive penalties can be unenforceable, so both sides carefully stick to "service credits" and agreed remedies per annum.

[OLIVER|en-GB] Listen to how I would walk a European executive through an SLA near-miss.

[OLIVER|en-GB] The maths is tight this quarter. With nought point one per cent allowance per annum, another planned works overrun could trigger service credits under the client contract.

[EMMA|en-US] Sharp contrast: "maths", "nought point one per cent", "per annum", "planned works" where US teams say "planned maintenance", and "service credits" instead of loose talk about "penalties".

[NARRADOR|pt-BR] E repare em outro erro frequente de brasileiros: falar em multa contratual usando sempre a palavra de punição. Em contratos corporativos globais, sobretudo sob influência britânica, prefira falar em créditos de serviço ou compensações previstas no acordo.

[EMMA|en-US] One quick distinction before the dialogue: uptime covers scheduled versus unscheduled downtime. Always confirm whether planned maintenance windows are excluded from the SLA calculation before declaring victory.

## Bloco 3 — Diálogo

[EMMA|en-US] Let's join the monthly reliability review after the Midwest historian incident. Emma leads from Austin, Mark pushes back from the plant perspective, and Oliver brings the UK client-contract lens.

[MARK|en-US] Honestly, I am surprised leadership flagged last Tuesday so heavily. Even with the historian failover, our quarterly uptime still sits at ninety-nine point nine two percent, comfortably above our SLA.

[EMMA|en-US] On paper, yes, because the contractual SLA is three nines. The catch is our internal SLO sits at ninety-nine point nine five percent, and Tuesday blew right past our ninety-nine point nine five percent quarterly SLO error budget.

[MARK|en-US] Fair point, though most of that downtime came from our manual verification step before bringing the historian back online. That pushed our MTTR way up.

[EMMA|en-US] Let's be explicit about which MTTR we are quoting here. Time to acknowledge was four minutes, and MTTD was six minutes thanks to the new passive alerts. Time to restore the historian was seventy-two minutes.

[OLIVER|en-GB] And if we measure MTTR through to full root-cause resolution, including closing the firewall lifecycle gap, the figure runs closer to four days. Our London clients care deeply about the distinction.

[MARK|en-US] Understood. Still, if we exclude the scheduled maintenance window from two weeks ago, surely our external numbers keep us well clear of any breach?

[OLIVER|en-GB] They do for this quarter, Mark, provided the planned works stayed inside the agreed Sunday slot. We are already within nought point zero two per cent of breaching our quarterly SLA and issuing service credits; even a thirty-minute outage puts us over the line.

[EMMA|en-US] That is why I am proposing a temporary freeze on non-critical feature changes for the plant telemetry pipeline until our automated failover test passes consistently.

[MARK|en-US] I can live with that if security patches and safety fixes remain exempt. We still need reliability on the shift floor, not just green dashboards in Austin.

[OLIVER|en-GB] Agreed. Keeping reliability tied to shift stability makes far more sense than chasing vanity uptime percentages. Let us also verify our vendor SLA wording ahead of next week's renewal, just in case we face an upstream fault.

[EMMA|en-US] Great segue, Oliver. I will circulate the updated SLI dashboard, label every MTTR definition clearly, and confirm the maintenance exclusions before Thursday's executive packet goes out.

[EMMA|en-US] Let's dissect four standout moments from that call. First, Mark fell into the classic trap of celebrating uptime above SLA while ignoring internal SLO burn. Emma corrected that instantly without dismissing plant reality.

[EMMA|en-US] Second, notice how Emma broke down three distinct clocks: MTTD, time to acknowledge, and time to restore. Never lump detection, triage, and recovery inside one blurry metric.

[EMMA|en-US] Third, hear Oliver add the fourth dimension, full root-cause resolution, and protect the commercial side by distinguishing "service credits" from vague breaches.

[EMMA|en-US] Fourth, catch the phrase "vanity uptime percentages" and "headroom". Executives instantly respect engineers who separate noisy dashboards from genuine operational stability.

[NARRADOR|pt-BR] Repare também em como o Mark negociou a trava de mudanças com maturidade: ele aceitou congelar alterações não críticas desde que correções de segurança e de estabilidade operacional seguissem liberadas. É exatamente assim que se equilibra confiabilidade com chão de fábrica.

[EMMA|en-US] Let's replay that sharp commercial moment where Oliver lays out how tight the error budget really is.

[MARK|en-US] Understood. Still, if we exclude the scheduled maintenance window from two weeks ago, surely our external numbers keep us well clear of any breach?

[OLIVER|en-GB] They do for this quarter, Mark, provided the planned works stayed inside the agreed Sunday slot. We are already within nought point zero two per cent of breaching our quarterly SLA and issuing service credits; even a thirty-minute outage puts us over the line.

## Bloco 4 — Treino ativo

[EMMA|en-US] Time to shadow eight precise reliability phrases. First slow, then at crisp meeting speed. Repeat out loud in every pause.

[EMMA|en-US] Phrase one. Separating SLA from SLO.

[EMMA|en-US] [LENTO] Our contractual SLA guarantees three nines, while our internal SLO targets ninety-nine point nine five percent.

[PAUSA 6s]

[EMMA|en-US] Our contractual SLA guarantees three nines, while our internal SLO targets ninety-nine point nine five percent.

[PAUSA 6s]

[EMMA|en-US] Phrase two. Invoking the error budget cleanly.

[EMMA|en-US] [LENTO] We burned nearly the entire quarterly error budget, so non-critical changes are temporarily frozen.

[PAUSA 6s]

[EMMA|en-US] We burned nearly the entire quarterly error budget, so non-critical changes are temporarily frozen.

[PAUSA 6s]

[EMMA|en-US] Phrase three. Translating nines into real hours.

[EMMA|en-US] [LENTO] Three nines allows roughly eight point seven six hours of unplanned downtime each year.

[PAUSA 6s]

[EMMA|en-US] Three nines allows roughly eight point seven six hours of unplanned downtime each year.

[PAUSA 6s]

[EMMA|en-US] Phrase four. Defining MTTR unambiguously.

[EMMA|en-US] [LENTO] When I quote MTTR, I mean mean time to restore service, not full root-cause resolution.

[PAUSA 6s]

[EMMA|en-US] When I quote MTTR, I mean mean time to restore service, not full root-cause resolution.

[PAUSA 6s]

[EMMA|en-US] Phrase five. Reporting MTTD progress concisely.

[EMMA|en-US] [LENTO] Passive alerting cut our MTTD down to six minutes during peak shift hours.

[PAUSA 6s]

[EMMA|en-US] Passive alerting cut our MTTD down to six minutes during peak shift hours.

[PAUSA 6s]

[EMMA|en-US] Phrase six. Checking maintenance exclusions.

[EMMA|en-US] [LENTO] Always confirm whether planned maintenance windows are excluded before reporting SLA compliance.

[PAUSA 6s]

[EMMA|en-US] Always confirm whether planned maintenance windows are excluded before reporting SLA compliance.

[PAUSA 6s]

[EMMA|en-US] Phrase seven. Distinguishing uptime from real stability.

[EMMA|en-US] [LENTO] Impressive uptime figures mean little if brief flapping keeps disrupting the production floor.

[PAUSA 6s]

[EMMA|en-US] Impressive uptime figures mean little if brief flapping keeps disrupting the production floor.

[PAUSA 6s]

[EMMA|en-US] Phrase eight. British contract phrasing with Oliver.

[OLIVER|en-GB] [LENTO] The maths leaves minimal headroom before another outage triggers service credits under the contract.

[PAUSA 6s]

[OLIVER|en-GB] The maths leaves minimal headroom before another outage triggers service credits under the contract.

[PAUSA 6s]

[EMMA|en-US] Well done. Clear metrics build executive trust faster than any slide deck.

## Bloco 5 — Desafio rápido

[EMMA|en-US] Three rapid-fire metrics challenges. Answer out loud during each pause, then compare with our model phrasing.

[EMMA|en-US] Challenge one. A colleague asks why your team panicked when quarterly uptime was still above the client SLA. Explain using SLO and error budget.

[PAUSA 7s]

[EMMA|en-US] We stayed above the external SLA, yes, but our stricter internal SLO lost almost its entire error budget, leaving zero buffer against another incident.

[EMMA|en-US] Challenge two. A director quotes a forty-minute MTTR without defining it. Clarify professionally why recovery and root-cause resolution must stay separated.

[PAUSA 7s]

[MARK|en-US] Just to align terms, is that forty minutes to restore service, or full root-cause resolution? Separating both clocks gives leadership an accurate reliability picture.

[EMMA|en-US] Challenge three. Using Oliver's British register, warn a commercial lead that the company is already close to issuing contractual remedies this quarter.

[PAUSA 7s]

[OLIVER|en-GB] The maths is rather tight this quarter; we are already within nought point zero two per cent of triggering service credits, so one more unplanned outage risks pushing us over the line.

[EMMA|en-US] Quick recap. SLIs measure the signal, SLOs guard your internal buffer, and SLAs govern external remedies like service credits. Always define which R your MTTR represents, remember three nines versus four nines math, and watch UK nuances like "maths", "nought", and "planned works".

[EMMA|en-US] What happens when an SLA breach is not your fault at all, and an external vendor starts stalling on an emergency bridge? In lesson fifty-nine, we master critical escalation and vendor management under pressure. See you there.

[MARK|en-US] Catch you in lesson fifty-nine.

[OLIVER|en-GB] Cheers, speak shortly.
