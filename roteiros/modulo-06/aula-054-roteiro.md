# Aula 054 — Threat Intelligence e MITRE ATT&CK for ICS: descrevendo TTPs, IoCs e movimento lateral

## Bloco 1 — Conceito do dia

[EMMA|en-US] Welcome to lesson fifty-four. In lesson fifty-three, we ring-fenced line two, captured volatile memory from the engineering workstation, and pulled the rogue mini-box offline cleanly. Now our threat intelligence team gets to work reconstructing what the intruder actually tried to do.

[EMMA|en-US] When describing an attack in a senior security briefing, dumping a raw spreadsheet of IP addresses is amateur work. Adversaries swap IP addresses in minutes. Instead, mature defenders anchor their narrative in structured Threat Intelligence and the MITRE Attack for ICS framework.

[EMMA|en-US] Today we master the vocabulary of cyber threat analysis: tactics, techniques, and procedures, known as TTPs, indicators of compromise versus indicators of attack, lateral movement, the Pyramid of Pain, and calibrated confidence language for attribution.

[EMMA|en-US] Notice why MITRE Attack for ICS matters specifically in industrial environments. Standard enterprise IT stops at data theft or encryption. ICS tactics go further: impairing process control, inhibiting response functions, and issuing unauthorized command messages to physical machinery.

[NARRADOR|pt-BR] Um erro comum de quem sai da segurança corporativa para a industrial é misturar indicadores técnicos descartáveis com comportamento do atacante. Em inglês executivo, saber diferenciar o endereço usado hoje da técnica repetida amanhã mostra visão estratégica real.

[EMMA|en-US] Let's walk through how to speak like a principal threat intelligence analyst with Oliver joining from our London office and Mark validating the industrial reality on the plant floor.

## Bloco 2 — Exemplos e contraste

[EMMA|en-US] Start by cleanly separating IoCs from IoAs and TTPs. An indicator of compromise, or IoC, is retrospective forensic evidence: a file hash, a malicious domain, an outbound IP, or a rogue certificate seen after contact.

[EMMA|en-US] An indicator of attack, or IoA, captures live intent as it unfolds: suspicious SMB scanning from an engineering subnet or unauthorized Modbus write commands hitting a PLC outside a maintenance window.

[EMMA|en-US] And TTPs sit at the top of the Pyramid of Pain. Tactics describe the adversary's goal, like Lateral Movement or Inhibit Response Function. Techniques describe how they pursue it. Procedures describe their exact operational tradecraft.

[EMMA|en-US] [LENTO] Blocking an IP or file hash buys you hours, whereas disrupting an adversary's TTPs forces them to retool their entire campaign.

[EMMA|en-US] Notice that crisp verb: "retool". That is classic senior threat intel English. Now add lateral movement and "living off the land", which describes attackers abusing built-in administrative tools instead of dropping loud custom malware.

[EMMA|en-US] After gaining an initial foothold via the rogue device, the actor attempted lateral movement across the flat VLAN using living-off-the-land binaries and cached local credentials.

[EMMA|en-US] Next, look at how you cite specific ICS techniques naturally in spoken English without drowning the listener in unreadable codes.

[EMMA|en-US] Under the Discovery tactic, we observed Remote System Information Discovery against the PLC rack. That activity maps closely to the broader pattern of Unauthorized Command Message preparation and Modify Parameter risk inside Attack for ICS.

[EMMA|en-US] Just as important is structured threat sharing. Global teams exchange enriched observables in standardized machine-readable formats like STIX and TAXII rather than emailing unformatted PDF lists.

[EMMA|en-US] Finally, practice attribution humility. Senior analysts never casually declare which country or named group attacked them on day one. Instead, they use structured estimative language.

[EMMA|en-US] We assess with medium confidence that these behaviors overlap with known commodity staging tooling, pending further reverse engineering of the captured payload.

[OLIVER|en-GB] Right, from London, core labels like TTPs, IoCs, lateral movement, and MITRE Attack for ICS are identical across both regions.

[OLIVER|en-GB] Where British intelligence briefings stand apart is in our estimative phrasing and spelling. We write behaviour, analyse, and intelligence-sharing programme, and we lean heavily on calibrated probability terms like "realistic possibility", "likely", and "highly likely".

[OLIVER|en-GB] For instance, I would brief European leadership like this: based on current telemetry, it is a realistic possibility that the actor was conducting early-stage reconnaissance rather than preparing an immediate destructive payload.

[OLIVER|en-GB] You will also hear us say "threat actor", "pivot", "dwell time", and "shared with our sector intelligence exchange". We almost never jump straight to attribution; we focus on observable behaviour and actionable mitigations.

[EMMA|en-US] In Austin, we phrase that slightly more directly: we have no high-confidence attribution yet, so we are prioritizing behavioral detections over fragile IP blocks.

[OLIVER|en-GB] Quite right. And pay attention to "dwell time", how long an adversary lingers undetected inside the network. Keeping dwell time low matters far more than debating whose flag might be behind a relay server.

[NARRADOR|pt-BR] Preste atenção nessa regra de ouro de inteligência de ameaças: nunca crave autoria sem evidência sólida. Usar expressões calibradas de confiança e falar em possibilidade realista protege a empresa contra decisões jurídicas e de comunicação precipitadas.

[EMMA|en-US] Keep one distinction razor-sharp: IoCs tell you where someone was yesterday. TTPs tell you how to hunt for them tomorrow across every plant in your fleet.

## Bloco 3 — Diálogo

[EMMA|en-US] Let's rejoin Emma, Mark, and Oliver the morning after containment. Forensics finished initial triage of the rogue bay four device and the engineering workstation image. Listen for how they weave IoCs, IoAs, ICS tactics, dwell time, and calibrated confidence into one tight intelligence briefing.

[OLIVER|en-GB] Morning, both. Our analysts in London have parsed the forensic artefacts overnight and enriched the observables against our regional threat-sharing feed. Ready for the intelligence readout?

[EMMA|en-US] Go ahead, Oliver. Walk us through confirmed indicators first, then TTP mapping and cross-site overlap.

[OLIVER|en-GB] Starting with IoCs: we extracted two unique file hashes, one outbound beacon domain, and the spoofed MAC vendor prefix on the bay four mini-box. I have already packaged those into a STIX bundle and pushed them across our European and American gateways.

[MARK|en-US] Good to know. Did any of those hashes or domains show up in the historical logs at the Midwest plant?

[OLIVER|en-GB] Negative on the hashes elsewhere, which suggests short dwell time, roughly forty-two hours between physical plug-in and detection. However, the behavioural picture is where this gets interesting.

[EMMA|en-US] Take us through the Attack for ICS mapping.

[OLIVER|en-GB] Initial access was physical insertion on an unprotected panel jack. Once active, the box ran automated SMB discovery and queried Modbus device metadata across rack three, mapping squarely to Discovery and Network Sniffing.

[MARK|en-US] Hold on. Did it send any Modbus write commands to our controllers, or was it strictly read-only reconnaissance?

[OLIVER|en-GB] Strictly read-only polling on the PLC side, thank goodness. Zero unauthorised command messages and no attempt to modify parameter values or inhibit response functions. That said, it did attempt lateral movement toward the engineering workstation using built-in remote administration scripts.

[EMMA|en-US] Classic living off the land. And that confirms our decision to pull the workstation at end of batch and rotate cached credentials was the right call. Did the jump host in the industrial DMZ hold?

[OLIVER|en-GB] It held completely. Three connection attempts hit the deny rule and died at the conduit boundary. No data exfiltration observed northbound.

[MARK|en-US] Quick practical question from the floor. Should we stop there, or update our passive monitoring rules based on the behavior, not just the beacon domain?

[EMMA|en-US] Definitely hunt on behavior. Attackers swap beacon domains effortlessly, so blocking two hashes sits at the bottom of the Pyramid of Pain. Updating our passive OT detections for unauthorized Modbus metadata sweeps and anomalous SMB scanning catches future attempts regardless of tooling.

[OLIVER|en-GB] Spot on. Regarding attribution, we should be disciplined. Current telemetry shows partial overlap with commodity access brokers, so we assess with low-to-medium confidence that this was opportunistic pre-staging rather than targeted destruction.

[OLIVER|en-GB] It remains a realistic possibility that a secondary access path exists elsewhere in the facility.

[EMMA|en-US] That last sentence is key. Let's push a fleet-wide hunt for those exact TTPs across every plant, lock down unused auxiliary panel jacks physically, and prepare a clean, non-jargon business summary for the executive team this afternoon.

[MARK|en-US] I will inspect every unused panel jack on lines one through four before shift handoff.

[OLIVER|en-GB] Brilliant. I will circulate the STIX package to our sector sharing partner once legal signs off on anonymisation.

[EMMA|en-US] Let's dissect four standout moves in that intelligence call. First, Oliver separated brittle IoCs, such as hashes, domain, and MAC prefix, from behavioral TTPs, showing why the read-only Modbus sweep matters far more than one disposable domain.

[EMMA|en-US] Second, notice the ICS precision: distinguishing read-only discovery from unauthorized command messages, modify parameter, and inhibit response functions. That tells executives immediately whether physical production safety was ever directly commanded.

[EMMA|en-US] Third, hear the phrase dwell time, forty-two hours, paired with living off the land and fleet-wide threat hunting. Those are boardroom-grade operational metrics.

[EMMA|en-US] Fourth, listen to Oliver's disciplined confidence grading: low-to-medium confidence, partial overlap, realistic possibility. Zero sensationalism, zero reckless nation-state guessing, and clear next action to verify no secondary foothold exists.

[NARRADOR|pt-BR] Repare também no cuidado final de Oliver: compartilhar inteligência com parceiros externos exige autorização do jurídico para anonimizar dados da empresa. Esse detalhe mostra maturidade de governança que brilha em entrevistas e comitês globais.

[EMMA|en-US] Let's replay Oliver's disciplined Attack for ICS and confidence-grading moment so it sticks.

[OLIVER|en-GB] Strictly read-only polling on the PLC side, thank goodness. Zero unauthorised command messages and no attempt to modify parameter values or inhibit response functions. That said, it did attempt lateral movement toward the engineering workstation using built-in remote administration scripts.

[OLIVER|en-GB] Current telemetry shows partial overlap with commodity access brokers, so we assess with low-to-medium confidence that this was an opportunistic pre-staging attempt rather than a targeted destructive campaign. It remains a realistic possibility that a secondary access path exists elsewhere in the facility.

## Bloco 4 — Treino ativo

[EMMA|en-US] Eight sharp Threat Intelligence and Attack for ICS phrases. Shadow every one aloud during the pause.

[EMMA|en-US] Phrase one. Explaining the Pyramid of Pain cleanly.

[EMMA|en-US] [LENTO] Blocking an IP or file hash buys you hours, whereas disrupting an adversary's TTPs forces them to retool their campaign.

[PAUSA 6s]

[EMMA|en-US] Blocking an IP or file hash buys you hours, whereas disrupting an adversary's TTPs forces them to retool their campaign.

[PAUSA 6s]

[EMMA|en-US] Phrase two. Describing living-off-the-land lateral movement.

[EMMA|en-US] [LENTO] The actor attempted lateral movement across the flat VLAN using living-off-the-land binaries and cached credentials.

[PAUSA 6s]

[EMMA|en-US] The actor attempted lateral movement across the flat VLAN using living-off-the-land binaries and cached credentials.

[PAUSA 6s]

[EMMA|en-US] Phrase three. Differentiating read-only discovery from physical impact.

[EMMA|en-US] [LENTO] We observed read-only Modbus discovery with zero unauthorized command messages sent to the controllers.

[PAUSA 6s]

[EMMA|en-US] We observed read-only Modbus discovery with zero unauthorized command messages sent to the controllers.

[PAUSA 6s]

[EMMA|en-US] Phrase four. Quantifying attacker dwell time.

[EMMA|en-US] [LENTO] Historical logs confirm a dwell time of roughly forty-two hours between physical insertion and containment.

[PAUSA 6s]

[EMMA|en-US] Historical logs confirm a dwell time of roughly forty-two hours between physical insertion and containment.

[PAUSA 6s]

[EMMA|en-US] Phrase five. Shifting from IoC blocking to behavioral hunting.

[EMMA|en-US] [LENTO] IoCs tell us where someone was yesterday; behavioral TTPs tell us how to hunt across every plant tomorrow.

[PAUSA 6s]

[EMMA|en-US] IoCs tell us where someone was yesterday; behavioral TTPs tell us how to hunt across every plant tomorrow.

[PAUSA 6s]

[EMMA|en-US] Phrase six. Standardized intelligence sharing and legal sign-off.

[EMMA|en-US] [LENTO] We packaged the indicators into a STIX bundle for sharing once legal approves anonymization.

[PAUSA 6s]

[EMMA|en-US] We packaged the indicators into a STIX bundle for sharing once legal approves anonymization.

[PAUSA 6s]

[EMMA|en-US] Phrase seven. Calibrated estimative confidence language.

[EMMA|en-US] [LENTO] We assess with medium confidence that this activity represents opportunistic staging rather than targeted disruption.

[PAUSA 6s]

[EMMA|en-US] We assess with medium confidence that this activity represents opportunistic staging rather than targeted disruption.

[PAUSA 6s]

[EMMA|en-US] Phrase eight. Oliver's British realistic-possibility phrasing.

[OLIVER|en-GB] [LENTO] Based on observed behaviour, it remains a realistic possibility that a secondary access path exists elsewhere in the facility.

[PAUSA 6s]

[OLIVER|en-GB] Based on observed behaviour, it remains a realistic possibility that a secondary access path exists elsewhere in the facility.

[PAUSA 6s]

[EMMA|en-US] Clean, exact, and deeply credible. That is the language of principal cyber defense teams worldwide.

## Bloco 5 — Desafio rápido

[EMMA|en-US] Three intelligence challenges. Answer aloud during the pause, then check our model phrasing.

[EMMA|en-US] Challenge one. A plant director says, "We blocked the bad IP address, so we are completely safe now." Push back diplomatically using IoCs versus TTPs.

[PAUSA 7s]

[EMMA|en-US] Blocking the IP is a useful immediate step, but attackers rotate addresses quickly. To stay safe long term, we are tuning passive detections around the behavioral TTPs: unauthorized Modbus sweeps and lateral movement attempts.

[EMMA|en-US] Challenge two. A VP asks, "Which country hacked us?" Answer honestly using calibrated attribution discipline.

[PAUSA 7s]

[EMMA|en-US] We do not have high-confidence attribution at this stage, and naming a group prematurely would be speculative. Current telemetry shows partial overlap with commodity tooling, so we are keeping our focus on containment and fleet-wide hunting.

[EMMA|en-US] Challenge three. Summarize the threat intel takeaway in British calibrated phrasing, mentioning dwell time and realistic possibility.

[PAUSA 7s]

[OLIVER|en-GB] Dwell time stayed around forty-two hours with read-only discovery only, yet it remains a realistic possibility that another unprotected jack exists, so we are auditing every line.

[EMMA|en-US] Quick recap. Separate fragile IoCs from live IoAs and durable TTPs, map industrial attacks to Attack for ICS tactics like Discovery and Inhibit Response Function, measure dwell time, share cleanly via STIX after legal anonymization, and always grade confidence instead of guessing attribution.

[EMMA|en-US] Now here comes the ultimate leadership test. How do you take everything from lessons fifty-one through fifty-four, from jitter and pcaps to dwell time and Modbus discovery, and brief executives in ninety seconds?

[EMMA|en-US] That is lesson fifty-five: explaining cyber impact to leaders who do not know what a VLAN is. See you there.

[MARK|en-US] Time to drop the jargon. See you in lesson fifty-five.

[OLIVER|en-GB] Cheers, speak soon.