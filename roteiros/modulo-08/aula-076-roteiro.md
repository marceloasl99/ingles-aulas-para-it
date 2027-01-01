# Aula 076 — Threat modeling de sistemas com IA: prompt injection, envenenamento de dados e vazamento de contexto

## Bloco 1 — Conceito do dia

[EMMA|en-US] Welcome to lesson seventy-six. In lesson seventy-five, we grilled AI vendors to separate hype from measurable value. Today we shift into offensive and defensive security engineering: threat modeling AI systems.

[EMMA|en-US] Traditional threat modeling maps assets, trust boundaries, and known failure modes. AI adds a slippery new layer because instructions and untrusted data travel through the exact same text channel.

[EMMA|en-US] You will hear security teams reference the OWASP Top Ten for LLMs and MITRE ATLAS. Those frameworks catalog the new attack surface, starting with three threats every lead must articulate clearly.

[EMMA|en-US] First is prompt injection. Direct injection tries to override system rules in chat; indirect injection hides malicious instructions inside a PDF, email, or ticket attachment the model later reads.

[EMMA|en-US] Second is data poisoning. An attacker tampers with training sets, fine-tuning examples, or retrieval knowledge bases so the model steadily learns unsafe recommendations or backdoor behaviors.

[EMMA|en-US] Third is context leakage. Sensitive data from one user, plant, or tenant bleeds into another person's answer through shared embeddings, careless caching, or overly broad retrieval permissions.

[NARRADOR|pt-BR] Na conversa em português, muita gente mistura injeção de comando, envenenamento e vazamento como se fossem tudo o mesmo erro de configuração. Em revisões de arquitetura em inglês, separar cada vetor mostra domínio imediato do risco.

[EMMA|en-US] Let us practice the exact phrasing senior architects use to name these trust-boundary breaks and propose concrete controls without sounding alarmist.

## Bloco 2 — Exemplos e contraste

[EMMA|en-US] Start with indirect prompt injection, the threat teams underestimate most. Notice how crisp and technical the warning sounds when you name the untrusted input source directly.

[EMMA|en-US] [LENTO] Any untrusted document retrieved at runtime becomes an indirect prompt injection vector once it enters the model context.

[EMMA|en-US] At natural speed:

[EMMA|en-US] Any untrusted document retrieved at runtime becomes an indirect prompt injection vector once it enters the model context.

[EMMA|en-US] Follow up immediately with the control, separating data from privileged execution:

[EMMA|en-US] We treat retrieved text strictly as untrusted data and enforce tool-level authorization outside the model itself.

[EMMA|en-US] Next is data poisoning, especially in RAG pipelines fed by shared folders or vendor manuals. You do not need to retrain a foundation model to poison an operational assistant.

[EMMA|en-US] If an attacker alters a single maintenance runbook inside the knowledge store, retrieval poisoning can silently steer engineers toward an unsafe configuration.

[EMMA|en-US] To protect that pipeline, describe provenance and integrity checks in plain engineering language:

[EMMA|en-US] Every document ingested into the vector store requires signed provenance, version control, and an automated integrity check before indexing.

[EMMA|en-US] Now listen to context leakage across teams or business units. Avoid saying the AI accidentally mixes things up. Frame it around authorization boundaries and tenant isolation.

[EMMA|en-US] Without document-level access controls applied prior to retrieval, the assistant can leak restricted telemetry from one site into another team's prompt window.

[EMMA|en-US] Remember excessive agency too. An injected instruction becomes truly dangerous only when the model holds permissions to send emails, close tickets, or write commands without deterministic checks.

[EMMA|en-US] Prompt injection is annoying in a chatbot; paired with excessive agency, it becomes a lateral-movement path across production systems.

[EMMA|en-US] Also check insecure output handling, a risk teams frequently miss. When an LLM generates SQL queries, shell commands, or HTML straight into downstream tools, unvalidated output becomes a classic injection path.

[EMMA|en-US] Treat model outputs with the exact same skepticism you apply to raw user input: validate schemas, escape strings, and run parameterized queries every single time.

[OLIVER|en-GB] Right, and from London let us note a couple of subtle vocabulary shifts. Core security terms like prompt injection, data poisoning, and attack surface are identical on both sides of the Atlantic.

[OLIVER|en-GB] Where British teams diverge is phrasing and spelling. In our threat models, we write defence, sanitise, and compartmentalise, whilst Americans spell defense, sanitize, and compartmentalize.

[OLIVER|en-GB] We also talk frequently about ring-fencing context and keeping blast radius firmly contained. Listen to how naturally that lands in an EMEA architecture review.

[OLIVER|en-GB] We must sanitise untrusted attachments and ring-fence retrieval permissions, otherwise one compromised ticket could poison the entire knowledge base.

[OLIVER|en-GB] And if a colleague insists the system prompt alone blocks attackers, British understatement does the heavy lifting politely.

[OLIVER|en-GB] Relying solely on a system prompt for defence strikes me as somewhat optimistic against indirect injection.

[EMMA|en-US] Compare that with how we put it in Austin: relying on the system prompt alone will not stop indirect injection; we need hard enforcement at the API boundary.

[EMMA|en-US] Also watch the verb poison versus contaminate. Both work, yet data poisoning is the locked-in security collocation. Likewise, say trust boundary, never trust border, when mapping data flows.

[NARRADOR|pt-BR] Cuidado com traduções literais: não diga que o modelo foi hackeado com palavras. Em segurança de IA, fale em fronteira de confiança violada, instruções não confiáveis e controle de acesso antes da busca.

[EMMA|en-US] Now let us hear Mark, Oliver, and me stress-test a real RAG assistant during a pre-pilot threat modeling review.

## Bloco 3 — Diálogo

[EMMA|en-US] Mark wants to connect our new troubleshooting assistant to supplier PDFs and historic incident tickets next week. Oliver dialed in from London to run a rapid MITRE ATLAS check before we approve the test.

[MARK|en-US] Emma, Oliver, thanks for carving out thirty minutes. The assistant works great in the lab. Next step is indexing supplier bulletins and old shift tickets so technicians stop hunting across folders.

[EMMA|en-US] Before we wire up live tickets, let us walk through the trust boundaries. Right now, external emails and vendor PDFs flow straight into the same retrieval index as approved runbooks, correct?

[MARK|en-US] Yeah, all into one vector store. We figured a strong system prompt telling the model to ignore weird instructions would cover us during the pilot.

[OLIVER|en-GB] Forgive me, Mark, but relying solely on a system prompt for defence strikes me as somewhat optimistic. Hidden text inside an external PDF can trigger indirect prompt injection before the model even weighs your instructions.

[MARK|en-US] Fair catch. We tested a couple of obvious chat tricks like ignore previous instructions, and it blocked them. I did not think about a poisoned PDF slipping instructions through the side door.

[EMMA|en-US] That is exactly why we map both direct and indirect paths. Even without a malicious PDF, what prevents cross-site context leakage if a technician in one region queries the shared index?

[MARK|en-US] Hmm, currently the retrieval query uses a service account with read access to every plant folder. The app filters sensitive records after the model drafts the answer.

[OLIVER|en-GB] Ah, that creates an awkward gap. Post-generation filtering still lets restricted data enter the context window, so an attacker can coax it out through rephrased questions. We need to enforce permissions prior to retrieval and ring-fence each site's partition.

[EMMA|en-US] Agreed. And what about data poisoning on the ingestion side? If anyone with folder access drops an edited procedure in there, the assistant starts treating tampered text as authoritative truth.

[MARK|en-US] So we are looking at three gates before pilot: signed provenance on approved runbooks, access control enforced at retrieval time, and isolating raw external tickets from the trusted store.

[EMMA|en-US] Exactly. One more check: does the assistant hold write permissions to our ticketing system or network tools during this pilot?

[MARK|en-US] Not yet. Read-only drafts only, and a technician copies anything into a change ticket manually.

[OLIVER|en-GB] Brilliant. Keeping it strictly read-only curbs excessive agency whilst we close those retrieval gaps. If you send over the revised data-flow diagram by Thursday, my team are happy to sign off the threat model.

[EMMA|en-US] Sounds like a solid plan. Let us unpack five sharp moves from that dialogue.

[EMMA|en-US] First, notice how I reframed the debate immediately around trust boundaries instead of blaming Mark's lab test. That keeps engineers collaborative under scrutiny.

[EMMA|en-US] Second, Oliver distinguished post-generation filtering from enforcement prior to retrieval. In executive and security reviews alike, that timing difference is the entire difference between privacy theater and real isolation.

[EMMA|en-US] Third, hear the phrase slip instructions through the side door. Mark naturally paraphrased indirect injection without sounding stiff, showing that crisp analogies reinforce technical labels.

[EMMA|en-US] Fourth, notice Oliver's British usage: defence, whilst, brilliant, and my team are with a plural verb. All authentic, effortless EMEA signals.

[EMMA|en-US] Fifth, watch how Mark summarized all three remediation gates in one concise sentence. Closing a threat modeling call with explicit exit criteria speeds up sign-off every time.

[EMMA|en-US] Before we move on, add one quick red-teaming mindset to your toolkit. When reviewing any AI feature, ask three rapid questions out loud.

[EMMA|en-US] What untrusted content enters the context window? Who can tamper with the knowledge source before indexing? And what is the worst action the model could trigger if tricked?

[EMMA|en-US] If you answer those three questions clearly during design review, you catch ninety percent of AI-specific risk before a single line hits production.

[EMMA|en-US] Also watch one subtle distinction between poisoning training data and poisoning retrieval indexes. Foundation-model training poisoning targets the vendor upstream, while retrieval poisoning happens inside your own shared folders and ticketing feeds.

[EMMA|en-US] Knowing that difference keeps remediation practical: you cannot retrain a vendor's frontier model, yet you fully control provenance, hashing, and approval queues inside your company's vector store.

[OLIVER|en-GB] Quite right. In EMEA audits, assessors increasingly ask for tamper-evident ingestion logs alongside periodic adversarial testing, typically once a fortnight during high-risk pilots.

[EMMA|en-US] One tiny habit cements executive trust here: always map each threat back to a standard label from OWASP or MITRE ATLAS, then immediately translate it into a concrete engineering gate.

[NARRADOR|pt-BR] Repare também na delicadeza de Oliver ao pedir desculpas antes de discordar e chamar o plano de otimista demais. No Reino Unido, essa combinação suaviza o golpe, mas qualquer gestor sênior entende na hora que o desenho atual não passa na revisão.

[EMMA|en-US] Let us replay that critical middle exchange so the phrasing locks in.

[OLIVER|en-GB] Forgive me, Mark, but relying solely on a system prompt for defence strikes me as somewhat optimistic. Hidden text inside an external PDF can trigger indirect prompt injection before the model even weighs your instructions.

[MARK|en-US] Fair catch. We tested a couple of obvious chat tricks like ignore previous instructions, and it blocked them. I did not think about a poisoned PDF slipping instructions through the side door.

[EMMA|en-US] That is exactly why we map both direct and indirect paths. Even without a malicious PDF, what prevents cross-site context leakage if a technician in one region queries the shared index?

## Bloco 4 — Treino ativo

[EMMA|en-US] Time to shadow seven core threat-modeling statements. First slow to feel the stress and linking, then at normal meeting pace. Speak out loud during every pause.

[EMMA|en-US] Phrase one. Calling out indirect prompt injection.

[EMMA|en-US] [LENTO] Any untrusted document retrieved at runtime becomes an indirect prompt injection vector once it enters the model context.

[PAUSA 7s]

[EMMA|en-US] Any untrusted document retrieved at runtime becomes an indirect prompt injection vector once it enters the model context.

[PAUSA 7s]

[EMMA|en-US] Phrase two. Separating data from privileged execution.

[EMMA|en-US] [LENTO] We treat retrieved text strictly as untrusted data and enforce tool-level authorization outside the model itself.

[PAUSA 7s]

[EMMA|en-US] We treat retrieved text strictly as untrusted data and enforce tool-level authorization outside the model itself.

[PAUSA 7s]

[EMMA|en-US] Phrase three. Preventing retrieval data poisoning.

[EMMA|en-US] [LENTO] Every document ingested into the vector store requires signed provenance and an integrity check before indexing.

[PAUSA 6s]

[EMMA|en-US] Every document ingested into the vector store requires signed provenance and an integrity check before indexing.

[PAUSA 6s]

[EMMA|en-US] Phrase four. Stopping context leakage at retrieval time.

[EMMA|en-US] [LENTO] Without access controls applied prior to retrieval, the assistant can leak restricted telemetry across tenants.

[PAUSA 6s]

[EMMA|en-US] Without access controls applied prior to retrieval, the assistant can leak restricted telemetry across tenants.

[PAUSA 6s]

[EMMA|en-US] Phrase five. Linking injection to excessive agency.

[EMMA|en-US] [LENTO] Prompt injection paired with excessive agency creates a lateral-movement path across production systems.

[PAUSA 6s]

[EMMA|en-US] Prompt injection paired with excessive agency creates a lateral-movement path across production systems.

[PAUSA 6s]

[EMMA|en-US] Phrase six. Framing clear remediation gates.

[EMMA|en-US] [LENTO] Keeping the pilot strictly read-only curbs excessive agency while we close those retrieval gaps.

[PAUSA 6s]

[EMMA|en-US] Keeping the pilot strictly read-only curbs excessive agency while we close those retrieval gaps.

[PAUSA 6s]

[EMMA|en-US] Phrase seven. Oliver's diplomatic British challenge.

[OLIVER|en-GB] [LENTO] Relying solely on a system prompt for defence strikes me as somewhat optimistic against indirect injection.

[PAUSA 7s]

[OLIVER|en-GB] Relying solely on a system prompt for defence strikes me as somewhat optimistic against indirect injection.

[PAUSA 7s]

[EMMA|en-US] Strong execution. Notice how steady and factual your tone stays when describing serious attack paths.

## Bloco 5 — Desafio rápido

[EMMA|en-US] Three quick pressure checks. Respond out loud in each pause, then compare with the model answer.

[EMMA|en-US] Challenge one. A developer says the app checks permissions after the model writes its answer, so sensitive data is safe. Challenge that architecture directly.

[PAUSA 7s]

[EMMA|en-US] Post-generation filtering still pulls restricted data into the context window. We need to enforce document-level access controls prior to retrieval.

[EMMA|en-US] Challenge two. Explain in one sentence why putting unverified vendor PDFs straight into a shared RAG store creates risk.

[PAUSA 7s]

[EMMA|en-US] Unverified PDFs create both indirect prompt injection and data poisoning risk unless we isolate them and verify signed provenance before indexing.

[EMMA|en-US] Challenge three. Push back politely in British style against a team planning to defend an AI agent using only a detailed system prompt.

[PAUSA 7s]

[OLIVER|en-GB] Relying solely on a system prompt for defence strikes me as somewhat optimistic; we ought to enforce tool permissions and sanitisation outside the model.

[EMMA|en-US] Quick recap. Treat retrieved text as untrusted data, require provenance before indexing, enforce access control prior to retrieval, and curb excessive agency with hard API boundaries.

[EMMA|en-US] In lesson seventy-seven, we take these defenses straight into operations: AI-assisted SOC and OT workflows, human-in-the-loop oversight, and responsible automation. See you there.

[MARK|en-US] Catch you in the next one.

[OLIVER|en-GB] Cheers, speak soon.
