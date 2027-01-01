# Aula 049 — Auditorias, assessments e tabletop exercises: conduzindo perguntas difíceis com postura consultiva

## Bloco 1 — Conceito do dia

[EMMA|en-US] Welcome to lesson forty-nine. You can build a solid IAM program, harden vulnerabilities, and secure your Industrial DMZ. Eventually, an external auditor, a regulator, or an insurer will sit across the table and ask you to prove it.

[EMMA|en-US] That is where strong engineers sometimes stumble. Under sharp questioning, people either get defensive or start guessing out loud. Neither habit builds trust.

[EMMA|en-US] Today we cover audits, assessments, and tabletop exercises: how to tell them apart accurately, present evidence with calm authority, and turn tough questions into consultative conversations.

[NARRADOR|pt-BR] Em auditorias internacionais, a postura vale tanto quanto o documento técnico. Tentar adivinhar uma resposta ou justificar uma falha com emoção gera desconfiança imediata. O segredo é ancorar cada frase em escopo, evidência e prazo de correção.

[EMMA|en-US] Remember the golden rule: auditors are not attacking your work. They are stress-testing your controls against a formal standard before a real adversary stress-tests them during an outage.

## Bloco 2 — Exemplos e contraste

[EMMA|en-US] First, keep three core activities sharply separated in your speech. An audit is a formal, evidence-based verification against a standard such as ISA IEC sixty-two four forty-three, ISO twenty-seven thousand and one, or NIS two. It produces findings, not opinions.

[EMMA|en-US] An assessment is a broader, consultative gap evaluation. Instead of issuing a pass-or-fail verdict, it benchmarks maturity, surfaces control gaps, and delivers a prioritized remediation roadmap.

[EMMA|en-US] A tabletop exercise is a discussion-based simulation of a realistic incident scenario. Nobody touches production switches or disconnects PLCs; instead, OT, IT, SOC, legal, and plant leaders walk through decision trees together under escalating prompts called injects.

[EMMA|en-US] Listen to how cleanly you set expectations before a review starts.

[EMMA|en-US] Unlike a formal compliance audit, this assessment evaluates operational maturity and gives us a prioritized remediation roadmap rather than a pass-or-fail score.

[EMMA|en-US] Next, master audit findings vocabulary. A minor or major violation of a required control is a non-conformance or non-conformity. A lesser concern that merits attention without failing the clause is an observation, sometimes framed as an opportunity for improvement.

[EMMA|en-US] When you discuss proof, talk about sampling, audit trails, and evidence packs: exported firewall rules, change tickets, patch approvals, and access-review logs showing that controls actually ran consistently over time.

[EMMA|en-US] Now here is the hardest skill of all: handling questions you cannot answer on the spot. Never bluff and never say "I think we probably enabled that." Separate verified fact from pending verification in one calm move.

[EMMA|en-US] [LENTO] I want to give you an accurate answer rather than speculate. Let me verify that log and send you the signed evidence artifact by tomorrow afternoon.

[EMMA|en-US] Notice how strong and composed that sounds. You protect your credibility, buy time to check real facts, and commit to a concrete deliverable and deadline.

[EMMA|en-US] On the tabletop side, know the lifecycle terms. A facilitator reads escalating injects while participants talk through playbooks and runbooks. A scribe captures timestamps and decisions. Immediately afterward comes the hot wash, a candid debrief capturing lessons learned before memories fade.

[EMMA|en-US] Those findings feed an after-action report with named owners, clear remediation dates, and updated runbooks.

[OLIVER|en-GB] From London, several classic British versus American distinctions show up constantly in audit rooms. Notice spelling first: Americans write artifact, while in the United Kingdom and most ISO templates we write artefact.

[OLIVER|en-GB] Same story with non-conformance versus non-conformity. Both are understood everywhere, yet ISO standards and British auditors overwhelmingly prefer non-conformity, and we also talk about a control shortfall where Americans often say gap or deficiency.

[OLIVER|en-GB] One real lexical split to remember: American emergency teams call the immediate post-exercise debrief a hot wash. In London, you will much more often hear wash-up or debrief, and the term evidence pack is standard audit language on our side.

[OLIVER|en-GB] And tune your ear for British audit understatement. If an assessor says, "with the greatest respect, that workaround might raise an eyebrow with the external auditor", read that as a direct warning that you are heading straight for a major non-conformity.

[NARRADOR|pt-BR] Vale destacar um detalhe cultural: no Brasil às vezes usamos a expressão "apontamento de auditoria" para tudo.

[NARRADOR|pt-BR] Em inglês, diferenciar uma não conformidade formal de uma simples observação ou oportunidade de melhoria ajuda você a negociar o peso real de cada item no plano de ação.

[EMMA|en-US] Let's practice one more high-leverage scoping line. Sometimes an auditor asks about a control outside the site or phase under review. Clarify scope politely without sounding evasive.

[EMMA|en-US] That legacy cell sits outside phase one scope; however, we have compensating controls active today and a full remediation ticket queued for the third quarter.

## Bloco 3 — Diálogo

[EMMA|en-US] Let's step into a mock audit prep session. Oliver is playing the tough external auditor reviewing our Midwest plant before certification. Mark feels slightly defensive, and Emma models how to answer with calm, consultative discipline.

[OLIVER|en-GB] Good afternoon, team. Walking through your ISA IEC sixty-two four forty-three evidence pack, I spotted two gaps. First, show me proof that third-party vendors cannot initiate direct sessions into Level two controllers.

[MARK|en-US] Well, I mean, we locked all that down last year during the firewall refresh. Nobody should be able to jump straight in, so I am pretty confident we are covered there.

[EMMA|en-US] Let me anchor that with exact evidence, Oliver. Mark, feel free to pull up the IDMZ rule export while I frame it.

[EMMA|en-US] Our architecture enforces jump-host mediation inside the Industrial DMZ with explicit deny-all rules from corporate IT to Level two. I do not want to rely on verbal assurance, so we will attach the timestamped ACL export and last week's denied-connection log before close of business.

[OLIVER|en-GB] Much better, thank you. Second question: your tabletop report mentions a ransomware inject on the packaging line, yet I cannot find the updated restoration runbook or the wash-up notes.

[MARK|en-US] To be honest, the shift got busy right after the exercise, and we figured everybody remembered what we talked about. We can clean that up later if you really need a PDF.

[OLIVER|en-GB] With the greatest respect, Mark, informal memory might raise an eyebrow with the external auditor. Without an artefact showing updated playbooks and named owners, that reads as a control shortfall rather than a completed exercise.

[EMMA|en-US] That is completely fair, Oliver, and we appreciate you flagging it during prep rather than during the formal audit.

[EMMA|en-US] What is our honest status today? The exercise ran, we held the hot wash, and the raw scribe notes exist, but the after-action report is still in draft.

[EMMA|en-US] We will finalize the after-action report, assign owners to the two playbook updates, and deliver the signed artifact by Friday afternoon.

[OLIVER|en-GB] Spot on. Notice the difference in confidence when you separate completed work from pending deliverables. Do not bury an incomplete item; own it transparently with a firm date.

[MARK|en-US] Message received. Saying "I am pretty confident" sounds weak when the auditor wants receipts. Next time I will stick to verified facts, scope, and dates.

[EMMA|en-US] Exactly. And once we close those two artifacts, we can schedule a forty-five-minute tabletop refresher focused specifically on restoring the historian from immutable backups.

[OLIVER|en-GB] Brilliant. Keep that posture during the real review and the team are going to sail right through.

[EMMA|en-US] Let's dissect four practical takeaways from that mock audit. First, contrast Mark's nervous hedging, "pretty confident" and "nobody should be able to", with Emma's anchored evidence language. Auditors never certify confidence; they certify artifacts.

[EMMA|en-US] Second, notice Emma's smooth rescue: she never embarrassed Mark in front of the auditor. She pivoted immediately to concrete proof: "I do not want to rely on verbal assurance."

[EMMA|en-US] Third, hear Oliver's gentle British blade: "with the greatest respect" plus "might raise an eyebrow with the external auditor." That politeness masks a very firm warning.

[EMMA|en-US] Fourth, notice the British collective verb at the end: "the team are going to sail right through." In British English, collective nouns like team, board, and committee commonly take a plural verb.

[NARRADOR|pt-BR] Esse é um excelente aprendizado comportamental para quem lidera reuniões globais. Assumir com naturalidade que um relatório ainda está em rascunho, cravando dono e data de entrega, transmite muito mais autoridade do que prometer que tudo está pronto sem prova.

[EMMA|en-US] Let's replay the crucial pivot between Mark, Emma, and Oliver so you lock in that consultative rhythm.

[EMMA|en-US] I do not want to rely on verbal assurance, so we will attach the timestamped ACL export and last week's denied-connection log before close of business.

[OLIVER|en-GB] With the greatest respect, Mark, informal memory might raise an eyebrow with the external auditor. Without an artefact showing updated playbooks and named owners, that reads as a control shortfall rather than a completed exercise.

[EMMA|en-US] We will finalize the after-action report, assign owners to the two playbook updates, and deliver the signed artifact by Friday afternoon.

## Bloco 4 — Treino ativo

[EMMA|en-US] Let's shadow seven high-trust phrases for audits, assessments, and tabletop exercises. Slow first, repeat in the pause, then match natural pace.

[EMMA|en-US] Phrase one. Distinguishing an assessment from a formal audit.

[EMMA|en-US] [LENTO] This assessment evaluates operational maturity and delivers a remediation roadmap rather than a pass-or-fail verdict.

[PAUSA 7s]

[EMMA|en-US] This assessment evaluates operational maturity and delivers a remediation roadmap rather than a pass-or-fail verdict.

[PAUSA 7s]

[EMMA|en-US] Phrase two. Declining to speculate on the spot.

[EMMA|en-US] [LENTO] I want to give you an accurate answer rather than speculate; let me verify the log and follow up tomorrow.

[PAUSA 7s]

[EMMA|en-US] I want to give you an accurate answer rather than speculate; let me verify the log and follow up tomorrow.

[PAUSA 7s]

[EMMA|en-US] Phrase three. Offering verifiable evidence over verbal claims.

[EMMA|en-US] [LENTO] I do not want to rely on verbal assurance, so we will attach the timestamped rule export by close of business.

[PAUSA 7s]

[EMMA|en-US] I do not want to rely on verbal assurance, so we will attach the timestamped rule export by close of business.

[PAUSA 7s]

[EMMA|en-US] Phrase four. Scoping a question cleanly without sounding evasive.

[EMMA|en-US] [LENTO] That legacy cell sits outside phase one scope, with compensating controls active today and remediation queued for next quarter.

[PAUSA 7s]

[EMMA|en-US] That legacy cell sits outside phase one scope, with compensating controls active today and remediation queued for next quarter.

[PAUSA 7s]

[EMMA|en-US] Phrase five. Owning an incomplete deliverable transparently.

[EMMA|en-US] [LENTO] The exercise ran and notes exist, but the after-action report is still in draft and due Friday.

[PAUSA 6s]

[EMMA|en-US] The exercise ran and notes exist, but the after-action report is still in draft and due Friday.

[PAUSA 6s]

[EMMA|en-US] Phrase six. Describing a tabletop debrief naturally.

[EMMA|en-US] [LENTO] Every tabletop exercise closes with a candid hot wash feeding updates directly into our incident runbooks.

[PAUSA 6s]

[EMMA|en-US] Every tabletop exercise closes with a candid hot wash feeding updates directly into our incident runbooks.

[PAUSA 6s]

[EMMA|en-US] Phrase seven. Reading and delivering British audit nuance.

[OLIVER|en-GB] [LENTO] Without an artefact showing named owners, that reads as a control shortfall rather than a completed exercise.

[PAUSA 7s]

[OLIVER|en-GB] Without an artefact showing named owners, that reads as a control shortfall rather than a completed exercise.

[PAUSA 7s]

[EMMA|en-US] Nicely done. Practice those calm transitions until they replace rushed guessing under pressure.

## Bloco 5 — Desafio rápido

[EMMA|en-US] Three quick challenges. Respond out loud during the pause, then compare with our model answer.

[EMMA|en-US] Challenge one. An auditor asks whether every firewall rule was reviewed last quarter, and you are not completely sure. Respond honestly with credibility.

[PAUSA 7s]

[EMMA|en-US] I want to give you an accurate answer rather than speculate. Let me pull last quarter's access-review log and send you the signed evidence artifact by tomorrow.

[EMMA|en-US] Challenge two. A stakeholder confuses a tabletop exercise with a live penetration test. Clarify the difference concisely.

[PAUSA 7s]

[EMMA|en-US] A tabletop exercise is a discussion-based simulation using escalating injects and playbooks; nobody touches or disrupts live production equipment.

[EMMA|en-US] Challenge three. Respond in Oliver's polite British register when a colleague claims "everybody remembers" the lessons learned without writing them down.

[PAUSA 7s]

[OLIVER|en-GB] With the greatest respect, informal memory might raise an eyebrow with the external auditor. Let us document the wash-up in an after-action report with named owners.

[EMMA|en-US] Quick recap. Distinguish audits, assessments, and tabletop exercises clearly. Never rely on verbal assurance or guessing; anchor responses in scope, timestamped evidence, and concrete deadlines. Translate findings accurately across non-conformity, observation, and control shortfall, and feed every hot wash into updated runbooks.

[EMMA|en-US] Next up is lesson fifty, our Module five capstone: a live IT and OT security architecture review bringing Austin, the Midwest plant, London, and Brazil around the same virtual table. See you there.

[MARK|en-US] Great work today, catch you in lesson fifty.

[OLIVER|en-GB] Cheers, speak shortly.
