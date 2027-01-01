# Aula 056 — Planos de Resposta a Incidentes, backups imutáveis, DRP e tomada de decisão em cenário de ransomware

## Bloco 1 — Conceito do dia

[EMMA|en-US] Welcome to lesson fifty-six. In our last session, you learned how to translate a cyber incident into plain business impact for non-technical executives.

[EMMA|en-US] The moment that briefing ends, the hard operational questions land on your desk. Should we invoke the disaster recovery plan? Are our backups actually clean? And what happens if executives ask whether paying a ransom is faster?

[EMMA|en-US] Today we cover incident response plans, immutable backups, disaster recovery planning, and ransomware decision-making at an executive engineering level.

[EMMA|en-US] At this stage, knowing the acronyms is table stakes. What separates senior leaders is speaking precisely about integrity, recovery thresholds, and legal exposure while the clock is ticking.

[EMMA|en-US] Three technical pillars anchor every serious recovery discussion. First, an immutable backup uses write-once, read-many storage or object lock so attackers cannot encrypt or delete it before expiration.

[EMMA|en-US] Second, air-gapped or offline golden images stay isolated from production networks, giving you a trustworthy baseline when domain controllers or engineering workstations are compromised.

[EMMA|en-US] Third, disaster recovery planning runs on two measurable clocks: recovery point objective, or RPO, which sets acceptable data loss, and recovery time objective, or RTO, which sets acceptable downtime.

[NARRADOR|pt-BR] Um ponto crucial no nível executivo é não confundir backup existente com backup confiável. Em incidentes de sequestro de dados, o invasor costuma permanecer dormente na rede por semanas tentando atingir justamente as cópias de segurança antes de disparar o ataque.

[EMMA|en-US] Add ransomware governance on top of that. Modern attacks rarely stop at encryption; double extortion pairs locked systems with threatened leaks of stolen engineering files or customer contracts.

[EMMA|en-US] Let's practice the exact language needed to defend clean recovery, challenge premature shortcuts, and guide leadership calmly through a high-stakes decision.

## Bloco 2 — Exemplos e contraste

[EMMA|en-US] Start with invoking the incident response plan and verifying backup integrity. Notice how senior engineers avoid saying "we have backups" without proof of isolation and clean verification.

[EMMA|en-US] [LENTO] Before we authorize any restore, we must verify the cryptographic hash of our immutable snapshots inside a clean-room environment.

[EMMA|en-US] At normal meeting pace, listen to how crisp and decisive that sounds.

[EMMA|en-US] Before we authorize any restore, we must verify the cryptographic hash of our immutable snapshots inside a clean-room environment.

[EMMA|en-US] Now connect backups to RPO and RTO trade-offs. Executives love clean numbers, so tie every engineering choice back to data loss and outage duration.

[EMMA|en-US] Our hot standby cuts the RTO to under two hours, while our offline historian archive leaves us with a four-hour RPO on historical telemetry.

[EMMA|en-US] Notice the precision in "hot standby", "offline archive", and "historical telemetry". You are not guessing; you are stating operational boundaries clearly.

[EMMA|en-US] Next comes the toughest sentence in cybersecurity leadership: pushing back on paying a ransom without sounding naive about business pressure.

[EMMA|en-US] Paying the ransom offers no guarantee of safe decryption, does not erase the exfiltration risk, and could trigger serious sanctions exposure.

[EMMA|en-US] Notice we never make the decision alone in a technical bridge. Bring in legal counsel, cyber insurance, law enforcement, and executive leadership before any negotiation is even contemplated.

[EMMA|en-US] We are escalating this to legal counsel and our cyber insurer now so the board can weigh the regulatory and sanctions risk before touching any external channel.

[EMMA|en-US] Also distinguish IT failover from OT safe state. In a factory, you do not blindly reboot a PLC to chase an ERP recovery window; manual fallback comes first whenever safety allows.

[EMMA|en-US] Line two can run in manual fallback while we rebuild the staging server from a verified golden image.

[EMMA|en-US] Add one more practical distinction that wins trust with infrastructure directors: cold standby, warm standby, and hot standby. Each tier trades cloud spend against recovery speed during a declared disaster.

[EMMA|en-US] A warm standby cuts our recovery clock dramatically without forcing us to pay for a full active-active plant mirror year-round.

[EMMA|en-US] And remember the failback trap. Recovering into a backup site is only half the exercise; failing back prematurely before the primary environment is fully sanitized can reintroduce the exact same intrusion.

[EMMA|en-US] We will hold off on failback to primary Austin servers until forensics certifies the root cause closed and credentials rotated across every tier.

[OLIVER|en-GB] Right, and from London let me highlight a few subtle transatlantic shifts you will hear on global crisis calls. First, Americans typically say "make a decision", whereas in Britain we very often say "take a decision".

[OLIVER|en-GB] Second, we tend to speak of "ring-fenced backups" and a "recovery rehearsal" where American teams might say "isolated snapshots" and a "recovery drill". The technical controls are identical; only the phrasing shifts.

[OLIVER|en-GB] Listen carefully to how I would frame the ransomware question to a nervous European board.

[OLIVER|en-GB] Before the board take a decision, I am keen we verify our ring-fenced copies in a sandbox. Honestly, paying out would set a rather brave precedent for the organisation.

[EMMA|en-US] Hear Oliver's British touches: "the board take", plural collective verb; "ring-fenced copies"; "take a decision"; "organisation" style phrasing; and "a rather brave precedent", which in British understatement means reckless.

[OLIVER|en-GB] Quite right. And remember that "disaster recovery plan", "ransomware", "air-gapped", and "failover" work identically in Austin and in London. Save the regional shift for phrasing, not invented jargon.

[NARRADOR|pt-BR] Fique atento a essa diferença sutil de estilo: no Reino Unido, dizer que uma decisão seria corajosa demais é um aviso sério contra um erro estratégico grave. Traduzir ao pé da letra faz você perder completamente o alerta do executivo britânico.

[EMMA|en-US] One quick trap before the dialogue. Never say "recover the data back" or "do a backup recovery plan". Use tight collocations: "restore from backup", "invoke the DRP", "validate integrity", and "execute failover".

## Bloco 3 — Diálogo

[EMMA|en-US] Let's step into the crisis bridge right after the executive briefing. Mark is calling from the Midwest plant where ransomware struck a staging server and probed the plant historian. Oliver joins from London to align on governance and legal exposure.

[MARK|en-US] Emma, quick update from the plant. We isolated the staging segment and killed the suspicious service account. The encrypted server is off the network, and line two is still running normally.

[EMMA|en-US] Good call isolating first. Have we confirmed whether the attacker touched our immutable backup vault or the domain controllers?

[MARK|en-US] Our cloud vault has object lock enabled, so those snapshots cannot be altered or purged. However, I am holding off on restoring the local plant historian until we scan for dormant persistence.

[OLIVER|en-GB] Wise precaution, Mark. In our last recovery rehearsal, we caught a stale image carrying an unpatched remote agent. Have the forensics team finished checking our ring-fenced golden images?

[MARK|en-US] Almost. They are validating cryptographic hashes in the clean room now. Best estimate puts us at a six-hour RTO if we rebuild clean instead of touching the tainted host.

[EMMA|en-US] Hold on. The executive sponsor just messaged me asking a blunt question: since this looks like double extortion, should we even ask the threat actor for a decryptor to beat the six-hour mark?

[OLIVER|en-GB] With respect, I would advise against it straightaway. Even before we discuss sanctions screening and reporting obligations, paying out rarely buys reliable decryption and never guarantees the stolen data gets deleted.

[MARK|en-US] Agreed. And from an operations standpoint, I would rather run manual fallback on line two for one shift than put an untrusted decryptor anywhere near our engineering workstations.

[EMMA|en-US] That settles the engineering recommendation. We formally invoke the disaster recovery plan, keep the compromised segment quarantined, and rebuild strictly from verified golden images inside the clean room.

[OLIVER|en-GB] Brilliant. I will alert our legal counsel and cyber insurer in London whilst you brief Austin. Once the board take a formal decision, we can confirm external notification timelines for both jurisdictions.

[MARK|en-US] Works for me. Give me twenty minutes and I will share the verified RPO delta, the step-by-step restore sequence, and the failback checklist before we reconnect.

[EMMA|en-US] Solid plan. Let's keep the channel tight and avoid speculative updates until the hashes come back green.

[EMMA|en-US] Let's unpack four sharp moments from that dialogue. First, Mark used "killed the suspicious service account" and "holding off on restoring until we scan for dormant persistence". That shows real operational discipline.

[EMMA|en-US] Second, notice how Mark never treated the local backup as automatically safe. Rebuilding clean inside a clean room beats chasing speed with a tainted image.

[EMMA|en-US] Third, hear how firmly Emma framed the governance boundary: "formally invoke the disaster recovery plan", "keep the compromised segment quarantined", and "verified golden images". Zero hedging where integrity matters.

[EMMA|en-US] Fourth, catch Oliver's diplomatic steel: "with respect, I would advise against it straightaway", "whilst", "recovery rehearsal", and "once the board take a formal decision". Firm, composed, and unmistakable.

[NARRADOR|pt-BR] Repare também em dois termos técnicos muito naturais usados pelo Mark: o delta de RPO, que significa a diferença real de dados perdidos entre o último backup limpo e o incidente, e a lista de retorno à operação normal após a contingência.

[EMMA|en-US] Let's replay the crucial exchange on the ransom question so your ear locks onto how calmly both sides shut down a risky shortcut.

[EMMA|en-US] Hold on. The executive sponsor just messaged me asking a blunt question: since this looks like double extortion, should we even ask the threat actor for a decryptor to beat the six-hour mark?

[OLIVER|en-GB] With respect, I would advise against it straightaway. Even before we discuss sanctions screening and reporting obligations, paying out rarely buys reliable decryption and never guarantees the stolen data gets deleted.

[MARK|en-US] Agreed. And from an operations standpoint, I would rather run manual fallback on line two for one shift than put an untrusted decryptor anywhere near our engineering workstations.

## Bloco 4 — Treino ativo

[EMMA|en-US] Time to shadow eight high-impact phrases from today's crisis scenario. First slow to nail technical clarity, then at live bridge speed. Speak out loud during every pause.

[EMMA|en-US] Phrase one. Verifying integrity before restoring.

[EMMA|en-US] [LENTO] Before we authorize any restore, we must verify the cryptographic hash of our immutable snapshots.

[PAUSA 6s]

[EMMA|en-US] Before we authorize any restore, we must verify the cryptographic hash of our immutable snapshots.

[PAUSA 6s]

[EMMA|en-US] Phrase two. Stating RPO and RTO cleanly.

[EMMA|en-US] [LENTO] Best estimate puts us at a six-hour RTO if we rebuild from clean golden images.

[PAUSA 6s]

[EMMA|en-US] Best estimate puts us at a six-hour RTO if we rebuild from clean golden images.

[PAUSA 6s]

[EMMA|en-US] Phrase three. Explaining immutable protection.

[EMMA|en-US] [LENTO] Our cloud vault has object lock enabled, so those snapshots cannot be altered or purged.

[PAUSA 6s]

[EMMA|en-US] Our cloud vault has object lock enabled, so those snapshots cannot be altered or purged.

[PAUSA 6s]

[EMMA|en-US] Phrase four. Pausing for persistence checks.

[EMMA|en-US] [LENTO] I am holding off on restoring the historian until we scan for dormant persistence.

[PAUSA 6s]

[EMMA|en-US] I am holding off on restoring the historian until we scan for dormant persistence.

[PAUSA 6s]

[EMMA|en-US] Phrase five. Pushing back on paying a ransom.

[EMMA|en-US] [LENTO] Paying the ransom offers no guarantee of safe decryption and creates serious sanctions exposure.

[PAUSA 6s]

[EMMA|en-US] Paying the ransom offers no guarantee of safe decryption and creates serious sanctions exposure.

[PAUSA 6s]

[EMMA|en-US] Phrase six. Protecting plant safety with manual fallback.

[EMMA|en-US] [LENTO] We would rather run manual fallback for one shift than trust an unverified decryptor.

[PAUSA 6s]

[EMMA|en-US] We would rather run manual fallback for one shift than trust an unverified decryptor.

[PAUSA 6s]

[EMMA|en-US] Phrase seven. Involving governance stakeholders early.

[EMMA|en-US] [LENTO] We are escalating to legal counsel and our cyber insurer before touching any external channel.

[PAUSA 6s]

[EMMA|en-US] We are escalating to legal counsel and our cyber insurer before touching any external channel.

[PAUSA 6s]

[EMMA|en-US] Phrase eight. British governance phrasing with Oliver.

[OLIVER|en-GB] [LENTO] Once the board take a formal decision, we can confirm our ring-fenced recovery sequence.

[PAUSA 6s]

[OLIVER|en-GB] Once the board take a formal decision, we can confirm our ring-fenced recovery sequence.

[PAUSA 6s]

[EMMA|en-US] Strong execution. Notice how steady those verbs sound under pressure: verify, rebuild, hold off, escalate, invoke.

## Bloco 5 — Desafio rápido

[EMMA|en-US] Three quick crisis simulations. Respond out loud during each pause, then compare with our model answer.

[EMMA|en-US] Challenge one. A manager asks you to start restoring the affected server immediately to save time. Push back politely and insist on clean-room validation first.

[PAUSA 7s]

[EMMA|en-US] I am holding off on any restore until we validate our immutable snapshots in the clean room and scan for dormant persistence.

[EMMA|en-US] Challenge two. Summarize the trade-off between rebuilding clean for six hours versus running a risky decryptor in front of plant leadership.

[PAUSA 7s]

[MARK|en-US] Rebuilding clean puts us at a six-hour RTO, and running manual fallback on line two is far safer than introducing an untrusted decryptor.

[EMMA|en-US] Challenge three. Using Oliver's British register, tell a European board why paying double extortion demands is reckless before legal counsel reviews the exposure.

[PAUSA 7s]

[OLIVER|en-GB] With respect, paying out before legal counsel review sanctions exposure would set a rather brave precedent and offers no guarantee the stolen data stays private.

[EMMA|en-US] Quick recap. Anchor recovery decisions on immutable backups, object lock, air-gapped golden images, and crisp RPO and RTO targets. Separate IT speed from OT safety, escalate ransomware decisions to legal and insurance, and watch out for British phrasing like "take a decision" and "ring-fenced copies".

[EMMA|en-US] Once the fire is out and systems are back online, leadership wants answers. In lesson fifty-seven, we run blameless post-mortems and root cause analysis without turning lessons learned into a witch hunt. See you there.

[MARK|en-US] Stay sharp, see you in the next one.

[OLIVER|en-GB] Cheers, speak shortly.
