# Aula 023 — Collocations técnicas de precisão: verbos e adjetivos que nativos combinam (mitigate risk, deploy a fix, heavy latency)

## Bloco 1 — Conceito do dia

[EMMA|en-US] Welcome to lesson twenty-three. Today we tackle one of the biggest separators between strong intermediate English and true C-one precision: technical collocations.

[EMMA|en-US] A collocation is simply a natural partnership between words that native speakers expect to hear together. When your grammar is spotless yet you swap in an unnatural verb or adjective, listeners pause for half a second to translate your phrasing.

[EMMA|en-US] For example, everyone understands strong latency or make a diagnostic. Nothing is grammatically broken there. Yet an experienced engineer always expects heavy latency or high latency, and run a diagnostic.

[EMMA|en-US] Think of collocations as muscle memory for technical credibility. Using mitigate risk, deploy a fix, contain a breach, and isolate a fault signals immediately that you operate in real production environments, not textbooks.

[NARRADOR|pt-BR] Em português dizemos fazer um diagnóstico, forte latência e aplicar uma correção. Se traduzirmos essas duplas palavra por palavra, o inglês até fica compreensível, mas soa ligeiramente artificial em uma sala cheia de engenheiros sêniores.

[EMMA|en-US] Today we organize our collocations into three operational families: managing risk and security, describing network and system symptoms, and executing clean engineering actions.

[EMMA|en-US] Watch also for precision inside the words themselves. Mitigate risk is not a fancy synonym for eliminate risk. It means reducing likelihood or impact when total elimination is unrealistic or too expensive.

## Bloco 2 — Exemplos e contraste

[EMMA|en-US] Family one: risk and security. Memorize these verbs as locked pairs: mitigate risk, contain a breach, close a gap, patch a vulnerability, remediate a finding, and enforce a policy.

[EMMA|en-US] Notice what disappears: you stop leaning on weak verbs like do, make, or fix for every single noun.

[EMMA|en-US] [LENTO] We enforced least-privilege policies to close the audit gap and mitigate residual risk.

[EMMA|en-US] At normal speed: we cannot eliminate every legacy exposure on line four overnight, so we put compensating controls in place to mitigate the risk and contain any potential lateral movement.

[EMMA|en-US] Family two: symptoms, metrics, and performance. Listen carefully to the adjectives natives attach to technical nouns: high latency or heavy latency, severe packet loss, intermittent outage, steep spike, degraded performance, and sustained load.

[EMMA|en-US] Notice how strong or big rarely fit these nouns. You do not tell an SRE there was a big packet loss or a strong spike. You say severe packet loss and a steep spike, or a sharp spike.

[EMMA|en-US] Since yesterday's firewall change, the historian conduit has shown heavy latency, intermittent dropouts, and degraded performance under sustained load.

[EMMA|en-US] Family three: engineering actions and recovery. Lock in these pairs: deploy a fix, ship a patch, push a hotfix, run a diagnostic, isolate the fault, trigger a failover, validate the change, and restore service.

[EMMA|en-US] Notice the subtle difference between deploy a fix and apply a patch. Both are natural, though deploy a fix works for code, config, or architecture changes, while ship a patch or push a hotfix implies urgent vendor or software delivery.

[EMMA|en-US] Our top priority is to restore service safely, isolate the fault in the aggregation layer, and then deploy a permanent fix during Saturday's window.

[OLIVER|en-GB] Right, from London, the reassuring news is that core technical collocations like mitigate risk, deploy a fix, contain a breach, and heavy latency are identical on both sides of the Atlantic.

[OLIVER|en-GB] Where you will spot genuine British flavour is in a few surrounding engineering nouns and verbs. We lean very heavily on the word fault. We isolate a fault, diagnose a fault, and raise a fault ticket, whereas American teams often favour issue, bug, or outage.

[OLIVER|en-GB] You will also hear us say rectify a defect or remediate a finding in formal audits, and remember British spelling in your written reports: optimise, minimise, prioritise, and analyse, always with an S rather than a Z.

[OLIVER|en-GB] Listen to how I would frame a remediation update to an executive board in London: we have raised a fault ticket, rectified the routing defect, and prioritised a programme of works to minimise residual exposure.

[EMMA|en-US] Compare that with Austin: we opened an incident ticket, deployed a fix for the routing issue, and prioritized a rollout schedule to minimize residual risk. Same engineering truth, distinctly local polish.

[NARRADOR|pt-BR] Cuidado com uma troca traiçoeira em auditorias ou comitês: dizer que uma regra elimina o risco soa ingênuo em cibersegurança. Falar em mitigar o risco ou minimizar a exposição mostra maturidade profissional.

[EMMA|en-US] One quick check on high versus heavy. High latency is the universal metric phrase when citing numbers, like high latency above eighty milliseconds. Heavy latency describes the felt operational drag across a link or application. Both are completely natural.

[EMMA|en-US] Also watch run versus make. We run a diagnostic, run a test, run a capture, and run an audit. Never make a diagnostic, and never make a test. Save make for decisions, assumptions, or tradeoffs.

[EMMA|en-US] Add two more high-value architecture pairs to your daily kit: reduce blast radius and verify a hypothesis. When you say "this segmentation shrinks the blast radius," every senior architect nods immediately.

[OLIVER|en-GB] Quite right. On the British side, we also escalate an incident, stand down a war room, and document lessons learnt. Notice "learnt" alongside "learned" in UK emails, whilst "learned" dominates in Austin.

[EMMA|en-US] And watch how crisp verbs kill filler words. Instead of "we tried to make the problem smaller and stop it from spreading," say "we contained the fault and reduced the blast radius." Five seconds saved, twice the clarity.

## Bloco 3 — Diálogo

[EMMA|en-US] Let's hear these collocations working naturally in a post-incident triage call. Mark is calling from the Midwest plant after an overnight slowdown, Oliver joins from London to review audit exposure, and we need a crisp recovery summary.

[MARK|en-US] Hey Emma, hey Oliver. Thanks for jumping on early. After last night's policy update, the primary historian link began showing heavy latency and intermittent packet drops under sustained load.

[EMMA|en-US] How quickly did it escalate? Are we seeing degraded performance on the operator HMIs, or is it isolated to the collector conduit?

[MARK|en-US] Good news on the floor: operators did not lose visibility, so we avoided an outage. Still, we hit a steep spike in latency right at shift handover, and automated alerts triggered a failover to the backup link.

[OLIVER|en-GB] Sensible design paying off, then. Have you run a diagnostic on the firewall pair to isolate the fault, or are we still looking at the vendor's routing table?

[MARK|en-US] We ran a packet capture and isolated the fault to a deep packet inspection rule that was accidentally enabled on the historian port.

[EMMA|en-US] Classic side effect. If we disable inspection on that single conduit temporarily, does that violate any audit policy we are enforcing?

[OLIVER|en-GB] We need to be precise there. Removing inspection completely would widen the gap we closed last quarter. Instead, let us enforce strict IP allow-listing and rate limits to mitigate the risk while we raise a fault ticket with the vendor.

[EMMA|en-US] Agreed. So let's lay out the immediate action plan. First, deploy a temporary config fix to clear the heavy latency and confirm service stability. Second, document compensating controls so we stay compliant with the audit.

[MARK|en-US] And third, once the vendor ships a permanent patch, we validate the change in staging before touching production again.

[OLIVER|en-GB] Spot on. I will note in the European risk register that we contained the impact promptly, remediated the misconfiguration, and minimised operational exposure.

[EMMA|en-US] Perfect. One crisp update like that beats a twenty-minute ramble any day. Our colleague from Brazil will draft the post-incident summary using those exact findings.

[MARK|en-US] One quick follow-up before we drop: should I escalate this to the vendor account lead now, or wait until the packet capture lands in their queue?

[OLIVER|en-GB] Escalate it straight away, Mark. Attach the capture as soon as it finishes, note how we contained the blast radius, and ask them to verify our hypothesis on that inspection rule.

[EMMA|en-US] Let's examine four collocation wins from that call. First, Mark nailed the symptom cluster without a single weak adjective: heavy latency, intermittent packet drops, sustained load, degraded performance, and steep spike.

[EMMA|en-US] Second, notice how natural the verb switches were: triggered a failover, ran a diagnostic, ran a packet capture, isolated the fault, and deployed a fix. Every single verb locked straight onto its technical partner.

[EMMA|en-US] Third, hear Oliver's security precision: enforce strict allow-listing, mitigate the risk, raise a fault ticket, remediated the misconfiguration, and minimised operational exposure. Notice how nothing got overstated as eliminated.

[EMMA|en-US] Fourth, notice a classic Brazilian trap that never appeared: nobody said make a capture, big latency, or apply a solution. Swapping those generic pairs out is the fastest route to sounding effortless in C-one meetings.

[NARRADOR|pt-BR] Vale reparar também no contraste preciso entre as falas: o Mark explicou que a equipe evitou uma parada total, enquanto a Emma propôs uma correção temporária de configuração. Palavras simples, mas combinadas com precisão cirúrgica para descrever impacto operacional real.

[EMMA|en-US] Let's replay Mark and Oliver's quick exchange so those pairings echo cleanly in your ear.

[MARK|en-US] We ran a packet capture and isolated the fault to a deep packet inspection rule that was accidentally enabled on the historian port.

[OLIVER|en-GB] We need to be precise there. Removing inspection completely would widen the gap we closed last quarter. Instead, let us enforce strict IP allow-listing and rate limits to mitigate the risk while we raise a fault ticket with the vendor.

## Bloco 4 — Treino ativo

[EMMA|en-US] Time for eight precision shadowing sentences. Repeat out loud in every pause, noticing how each verb-noun and adjective-noun pair flows like a single fixed chunk.

[EMMA|en-US] Phrase one. Risk mitigation and residual exposure.

[EMMA|en-US] [LENTO] We enforced least-privilege policies to close the gap and mitigate residual risk.

[PAUSA 6s]

[EMMA|en-US] We enforced least-privilege policies to close the gap and mitigate residual risk.

[PAUSA 6s]

[EMMA|en-US] Phrase two. Describing symptoms with sharp adjectives.

[EMMA|en-US] [LENTO] The historian link showed heavy latency and severe packet loss under sustained load.

[PAUSA 7s]

[EMMA|en-US] The historian link showed heavy latency and severe packet loss under sustained load.

[PAUSA 7s]

[EMMA|en-US] Phrase three. Spike and degraded performance.

[EMMA|en-US] [LENTO] We hit a steep spike in latency and degraded performance at shift handover.

[PAUSA 7s]

[EMMA|en-US] We hit a steep spike in latency and degraded performance at shift handover.

[PAUSA 7s]

[EMMA|en-US] Phrase four. Diagnostic action verb pairing.

[EMMA|en-US] [LENTO] We ran a diagnostic and isolated the fault in the aggregation layer.

[PAUSA 6s]

[EMMA|en-US] We ran a diagnostic and isolated the fault in the aggregation layer.

[PAUSA 6s]

[EMMA|en-US] Phrase five. Failover and service restoration.

[EMMA|en-US] [LENTO] Automated alerts triggered a failover and helped us restore service quickly.

[PAUSA 6s]

[EMMA|en-US] Automated alerts triggered a failover and helped us restore service quickly.

[PAUSA 6s]

[EMMA|en-US] Phrase six. Deploying fixes and shipping patches.

[EMMA|en-US] [LENTO] We will deploy a temporary fix until the vendor ships a permanent patch.

[PAUSA 6s]

[EMMA|en-US] We will deploy a temporary fix until the vendor ships a permanent patch.

[PAUSA 6s]

[EMMA|en-US] Phrase seven. Security containment phrasing.

[EMMA|en-US] [LENTO] Compensating controls helped contain the breach and prevent lateral movement.

[PAUSA 6s]

[EMMA|en-US] Compensating controls helped contain the breach and prevent lateral movement.

[PAUSA 6s]

[EMMA|en-US] Phrase eight. British engineering framing with Oliver.

[OLIVER|en-GB] [LENTO] We raised a fault ticket, rectified the defect, and minimised operational exposure.

[PAUSA 7s]

[OLIVER|en-GB] We raised a fault ticket, rectified the defect, and minimised operational exposure.

[PAUSA 7s]

[EMMA|en-US] Nice work. Collect collocations in pairs, never as isolated flashcards. When you learn latency, store heavy latency and steep spike right alongside it. When you learn blast radius, keep reduce and contain right beside it.

## Bloco 5 — Desafio rápido

[EMMA|en-US] Three quick precision challenges. Answer out loud in the pause, replacing generic verbs and adjectives with exact technical collocations.

[EMMA|en-US] Challenge one. Replace the clumsy sentence: we made a test and saw strong latency after the change. Say it like a senior SRE.

[PAUSA 6s]

[EMMA|en-US] We ran a diagnostic and spotted heavy latency and degraded performance right after the change.

[EMMA|en-US] Challenge two. Tell the audit committee you cannot remove every legacy risk this month, so you are reducing impact with compensating controls and closing the biggest exposure first.

[PAUSA 6s]

[EMMA|en-US] We cannot eliminate legacy risk this month, so we are mitigating the risk with compensating controls and closing the highest-priority gap first.

[EMMA|en-US] Challenge three. Report in British executive style that your team opened a ticket for the bug, fixed the defect, and deployed an update.

[PAUSA 6s]

[OLIVER|en-GB] We raised a fault ticket, rectified the defect, and deployed a fix to restore normal service.

[EMMA|en-US] Quick recap. Pair risk with mitigate, breaches with contain, vulnerabilities with patch, findings with remediate, latency with high or heavy, diagnostics with run, and fixes with deploy. Precision collocations instantly elevate your authority without adding a single complex grammar rule.

[EMMA|en-US] In lesson twenty-four, we decode high-signal idioms and corporate metaphors you hear every week: silver bullet, single point of failure, boil the ocean, and low-hanging fruit. See you there.

[MARK|en-US] Catch you in lesson twenty-four.

[OLIVER|en-GB] Cheers, speak soon.
