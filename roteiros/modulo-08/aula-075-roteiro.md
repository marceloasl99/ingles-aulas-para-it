# Aula 075 — Avaliando fornecedores de IA: separando hype de valor mensurável e fazendo perguntas técnicas duras

## Bloco 1 — Conceito do dia

[EMMA|en-US] Welcome to lesson seventy-five. In lesson seventy-four, we dug into privacy, IP indemnity, and sub-processor chains inside AI contracts. Today we put those skills to work in the buying room.

[EMMA|en-US] Our focus is evaluating AI vendors: cutting through marketing hype, isolating measurable business value, and asking tough technical questions before anyone signs a multi-year commitment.

[EMMA|en-US] Every enterprise inbox right now is flooded with breathless AI pitches. Vendors flash choreographed demos, promise massive productivity gains, and toss around fuzzy terms like "autonomous", "proprietary", and "enterprise-ready".

[EMMA|en-US] A senior technical leader never falls for the polished demo. Your job is to separate real engineering leverage from a thin wrapper bolted onto a public API with a hefty markup.

[EMMA|en-US] Three evaluation lenses keep you sharp: proof of value on your own messy data, transparent architecture and failure modes, and total cost of ownership including exit strategy.

[NARRADOR|pt-BR] Em reuniões de avaliação comercial, muita gente hesita em apertar o fornecedor por medo de soar grosseiro. Em inglês executivo, perguntas diretas sobre dados reais, falhas e saída contratual transmitem maturidade, não hostilidade.

[EMMA|en-US] Today you will build a calm, incisive vocabulary to pressure-test demos, anchor proofs of concept to hard baselines, and spot vendor lock-in early.

## Bloco 2 — Exemplos e contraste

[EMMA|en-US] Start with the vocabulary that strips away marketing fluff: "vaporware", "thin wrapper", "cherry-picked demo", and "smoke and mirrors".

[EMMA|en-US] Use "smoke and mirrors" informally with trusted peers. In a room with vendors or executives, dial it back into cool, surgical phrasing like "unverified claims" or "controlled demo environment".

[EMMA|en-US] [LENTO] Before we advance this vendor past discovery, we need to validate those claims on a messy, representative dataset rather than a cherry-picked demo.

[EMMA|en-US] Naturally now.

[EMMA|en-US] Before we advance this vendor past discovery, we need to validate those claims on a messy, representative dataset rather than a cherry-picked demo.

[EMMA|en-US] Catch how crisp that is: "advance past discovery", "messy, representative dataset", and "cherry-picked demo". Nobody can argue with fair testing on real inputs.

[EMMA|en-US] Second, lock in the language of measurable value. Never approve a proof of concept without three elements: a pre-agreed baseline, a clear success threshold, and an explicit walk-away criterion.

[EMMA|en-US] Listen to how cleanly that frames executive discipline.

[EMMA|en-US] We will tie the pilot to three measurable KPIs: triage cycle time, precision against engineer review, and total token spend per thousand tickets.

[EMMA|en-US] Notice "total token spend per thousand tickets". Vendors love quoting per-seat license prices while hiding variable inference costs, prompt engineering labor, and data-cleaning overhead.

[EMMA|en-US] Third, master tough architecture and exit questions. Ask about evaluation harnesses, model portability, latency under load, hallucination rates, and data portability if you leave.

[EMMA|en-US] [LENTO] How portable are our fine-tuned workflows, embeddings, and audit histories if we decide to switch vendors twelve months from now?

[EMMA|en-US] At meeting speed:

[EMMA|en-US] How portable are our fine-tuned workflows, embeddings, and audit histories if we decide to switch vendors twelve months from now?

[OLIVER|en-GB] From London, here are a few transatlantic buying nuances worth keeping sharp. Terms like "PoC", "vendor lock-in", "thin wrapper", and "total cost of ownership" are shared across both markets.

[OLIVER|en-GB] Phrases like "bake-off" and "head-to-head trial" are common in both markets. A clearer UK shift is saying "bespoke" where Americans usually say "custom".

[OLIVER|en-GB] You will also hear "commercials" meaning pricing and payment terms, "exit clause" or "off-boarding plan", and "value for money" alongside ROI.

[OLIVER|en-GB] And listen to the polite British scalpel when a sales rep dodges a question about accuracy: "That slide looks remarkably polished; I would be very grateful to see the underlying failure-mode metrics as well."

[EMMA|en-US] Love that line. "Remarkably polished" paired with asking for failure-mode metrics gently tells everyone in the room that the slide lacked hard evidence.

[OLIVER|en-GB] Quite. And remember one subtle clue: when a vendor insists their benchmark score is "proprietary and confidential", that is usually a polite cue to dig much deeper.

[NARRADOR|pt-BR] Dica prática de vocabulário: evite traduzir "custo oculto" de forma vaga. Em avaliações sérias, fale diretamente em custos de integração, limpeza de dados, consumo variável de inferência e esforço de governança após a implantação.

[EMMA|en-US] Also practice the phrase "differentiated moat". Ask yourself: does this vendor own durable domain integration, or could our internal team reproduce eighty percent of the workflow next quarter?

[EMMA|en-US] Another high-value lens is operational overhead after day one. Many buyers calculate license spend accurately yet forget integration labor, prompt tuning, eval maintenance, and human review time.

[EMMA|en-US] Native executives call that the "build-versus-buy calculus" or the "hidden run cost". Even when you buy software, your engineers still own data hygiene, access control, monitoring, and periodic vendor re-evaluations.

[EMMA|en-US] Hear how clearly that lands in a budget conversation.

[EMMA|en-US] Before we champion this purchase, we should compare the annual subscription plus integration labor against the true run cost of maintaining our own lightweight RAG service.

[OLIVER|en-GB] Exactly right. In London we frequently ask whether a proposed supplier delivers "genuine IP and operational uplift" or merely shifts routine maintenance from our backlog onto an expensive quarterly invoice.

[EMMA|en-US] And never skip reference checks. Ask the vendor for two existing customers running comparable scale in regulated environments, and ask those references one disarming question: "What broke during month two that nobody mentioned in the sales cycle?"

[EMMA|en-US] That single question surfaces real deployment friction faster than fifty pages of marketing case studies.

## Bloco 3 — Diálogo

[EMMA|en-US] Let's step into a vendor debrief right after a flashy AI operations demo. Mark is checking plant integration reality from the Midwest, Oliver is scrutinizing commercials and exit risk from London, and I am leading the technical scorecard from Austin.

[MARK|en-US] Honest reaction right off the bat: that demo looked slick, yet I am skeptical. Every ticket they ran through it had textbook phrasing and clean JSON tags.

[EMMA|en-US] Same takeaway here. It had classic cherry-picked demo energy. Whenever I asked about malformed OPC UA error codes or noisy logs, the sales engineer pivoted straight back to the roadmap.

[OLIVER|en-GB] Classic dodge. I noticed the exact same pattern when I pressed them on underlying accuracy. Their slide looked remarkably polished, though they seemed rather shy about sharing false-positive rates or hallucination counts.

[MARK|en-US] Plus, let's talk about architecture. They pitched it as a "proprietary industrial AI platform", yet when I asked about model updates, they admitted it routes straight to a frontier commercial API.

[EMMA|en-US] So under the hood, it is largely a thin wrapper plus a prompt library and a nice UI. That raises a fair question about long-term markup and vendor lock-in.

[OLIVER|en-GB] Precisely. On the commercials, they pushed for a three-year commitment with steep annual minimums and no clear exit clause. Even worse, they hinted that our indexed knowledge embeddings stay locked in their proprietary format.

[MARK|en-US] Ouch. That's a non-starter for me. If we pull the plug in year two, we shouldn't have to rebuild our entire knowledge base from scratch.

[EMMA|en-US] Let's keep them in the running only if they clear a strict head-to-head trial against one competitor and our internal RAG baseline. Same messy dataset, same thirty-day clock.

[OLIVER|en-GB] Very sensible. Let's tie the bake-off to measurable criteria: accuracy on unseen historical tickets, latency under peak load, total token spend, and a clean export test on day twenty-five.

[MARK|en-US] I like the export test idea. Nothing keeps a vendor honest like proving your data actually comes back cleanly before you write a big check.

[EMMA|en-US] And let's include a written walk-away threshold. If the tool fails to beat our internal baseline by at least twenty percent on triage speed without increasing rework, we pass.

[OLIVER|en-GB] Agreed. I will fold those metrics into the evaluation scorecard and send it over before tomorrow's debrief with procurement.

[EMMA|en-US] Oh, and Mark, before procurement sets the next call, let's request two manufacturing reference calls with customers at comparable ticket volume.

[MARK|en-US] Smart move. I definitely want to ask them what broke in month two and how fast vendor support actually responded when their API throttled during peak shift.

[OLIVER|en-GB] Brilliant question. Unscripted customer references usually reveal more in twenty minutes than an entire quarter of vendor briefings.

[EMMA|en-US] Let's break down four razor-sharp phrases from that debrief.

[EMMA|en-US] First, Mark opened with "Honest reaction right off the bat" and later called the lock-in "a non-starter". Both sound effortless, direct, and authentically American in an internal debrief.

[EMMA|en-US] Second, notice "pivoted straight back to the roadmap". That exposes a classic sales deflection tactic: promising future features to cover present engineering gaps.

[EMMA|en-US] Third, Oliver introduced "the commercials" and "a clean export test". Testing data export during the trial itself is one of the smartest anti-lock-in moves a leader can make.

[EMMA|en-US] Fourth, hear "tie the bake-off to measurable criteria" and "a written walk-away threshold". Agreeing on when you will walk away protects the team from sunk-cost pressure later.

[NARRADOR|pt-BR] Observe o poder do critério de desistência por escrito. Quando você define antes do piloto o mínimo de ganho exigido, ninguém consegue empurrar uma ferramenta fraca só porque já gastou tempo testando.

[EMMA|en-US] Let's replay that sharp wrap-up between Oliver, Mark, and me so the executive cadence stays fresh.

[OLIVER|en-GB] Very sensible. Let's tie the bake-off to measurable criteria: accuracy on unseen historical tickets, latency under peak load, total token spend, and a clean export test on day twenty-five.

[MARK|en-US] I like the export test idea. Nothing keeps a vendor honest like proving your data actually comes back cleanly before you write a big check.

[EMMA|en-US] And let's include a written walk-away threshold. If the tool fails to beat our internal baseline by at least twenty percent on triage speed without increasing rework, we pass.

## Bloco 4 — Treino ativo

[EMMA|en-US] Time for active shadowing. Eight sharp evaluation phrases you can drop straight into your next vendor call. Repeat out loud in every pause.

[EMMA|en-US] Phrase one. Demanding real test data.

[EMMA|en-US] [LENTO] Before we advance past discovery, we need to validate those claims on a messy, representative dataset.

[PAUSA 6s]

[EMMA|en-US] Before we advance past discovery, we need to validate those claims on a messy, representative dataset.

[PAUSA 6s]

[EMMA|en-US] Phrase two. Pinning value to hard metrics.

[EMMA|en-US] [LENTO] We will tie the pilot to triage cycle time, precision against engineer review, and total token spend.

[PAUSA 6s]

[EMMA|en-US] We will tie the pilot to triage cycle time, precision against engineer review, and total token spend.

[PAUSA 6s]

[EMMA|en-US] Phrase three. Probing portability and lock-in.

[EMMA|en-US] [LENTO] How portable are our fine-tuned workflows, embeddings, and audit histories if we switch vendors next year?

[PAUSA 6s]

[EMMA|en-US] How portable are our fine-tuned workflows, embeddings, and audit histories if we switch vendors next year?

[PAUSA 6s]

[EMMA|en-US] Phrase four. Naming a thin wrapper calmly.

[EMMA|en-US] [LENTO] Under the hood, it looks largely like a thin wrapper around a commercial API, which raises lock-in questions.

[PAUSA 6s]

[EMMA|en-US] Under the hood, it looks largely like a thin wrapper around a commercial API, which raises lock-in questions.

[PAUSA 6s]

[EMMA|en-US] Phrase five. Calling out sales deflection.

[EMMA|en-US] [LENTO] Whenever we asked about noisy logs or failure modes, they pivoted straight back to the roadmap.

[PAUSA 6s]

[EMMA|en-US] Whenever we asked about noisy logs or failure modes, they pivoted straight back to the roadmap.

[PAUSA 6s]

[EMMA|en-US] Phrase six. Protecting yourself from sunk cost.

[EMMA|en-US] [LENTO] Let us define a written walk-away threshold before the trial begins, including a clean data export test.

[PAUSA 6s]

[EMMA|en-US] Let us define a written walk-away threshold before the trial begins, including a clean data export test.

[PAUSA 6s]

[EMMA|en-US] Phrase seven. Oliver's surgical British pushback.

[OLIVER|en-GB] [LENTO] That slide looks remarkably polished; I would be very grateful to see the underlying failure-mode metrics too.

[PAUSA 6s]

[OLIVER|en-GB] That slide looks remarkably polished; I would be very grateful to see the underlying failure-mode metrics too.

[PAUSA 6s]

[EMMA|en-US] Phrase eight. Asking the sharpest customer reference question.

[EMMA|en-US] [LENTO] Before we finalize the shortlist, we want to ask existing customers what broke during month two after launch.

[PAUSA 6s]

[EMMA|en-US] Before we finalize the shortlist, we want to ask existing customers what broke during month two after launch.

[PAUSA 6s]

[EMMA|en-US] Strong finish. Notice how calm and unshakeable every single question sounds. No aggression, pure rigor.

## Bloco 5 — Desafio rápido

[EMMA|en-US] Three quick scenarios. Answer aloud during each pause, then compare with the model reply.

[EMMA|en-US] Challenge one. A vendor just showed a flawless scripted demo and asks to move straight to annual contracting. Push back for real data testing.

[PAUSA 7s]

[EMMA|en-US] That was an impressive demo, yet before we advance to contracting we need a short trial on a messy, representative dataset measured against our internal baseline.

[EMMA|en-US] Challenge two. Ask a tough question about total cost of ownership and exit portability in one crisp sentence.

[PAUSA 7s]

[EMMA|en-US] Beyond license fees, what is our projected token spend under peak load, and how cleanly can we export our embeddings and audit logs if we leave?

[EMMA|en-US] Challenge three. A sales rep brushes off an accuracy question with a shiny summary slide. Respond politely with British understatement.

[PAUSA 7s]

[OLIVER|en-GB] That slide looks remarkably polished; I would be very grateful to see the underlying false-positive and failure-mode metrics before we take this further.

[EMMA|en-US] Quick recap. Test on messy, representative data; compare against an internal baseline with hard KPIs and a walk-away threshold; expose thin wrappers and hidden inference costs; and verify clean data export before signing.

[EMMA|en-US] In lesson seventy-six, we shift into offensive and defensive security engineering: threat modeling AI systems, covering prompt injection, data poisoning, and context leakage. See you there.

[MARK|en-US] Take care, catch you in the next one.

[OLIVER|en-GB] Cheers, speak shortly.
