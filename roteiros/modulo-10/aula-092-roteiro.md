# Aula 092 — Apresentando KPIs, KRIs e métricas de maturidade de segurança sem afogar a diretoria em gráficos

## Bloco 1 — Conceito do dia

[EMMA|en-US] Welcome to lesson ninety-two. In lesson ninety-one, we flipped our boardroom story into the Pyramid Principle, opening with our recommendation first. Today we tackle what sits right underneath those pillars: presenting KPIs, KRIs, and security maturity metrics without drowning executives in charts.

[EMMA|en-US] Every security leader knows the trap. You walk into a quarterly board review with thirty-two colorful graphs: blocked firewall packets, daily SIEM alerts, phishing click logs, and raw vulnerability counts. Halfway through slide four, nobody knows whether the company is safer than last quarter.

[EMMA|en-US] Senior executives do not consume operational telemetry; they consume decision signals. That starts with distinguishing three categories cleanly: KPIs, KRIs, and maturity scores.

[EMMA|en-US] KPIs, or key performance indicators, are backward-looking scorecards that measure how reliably a control or process performs against a target. Think of patch compliance percentage or mean time to detect critical anomalies.

[EMMA|en-US] KRIs, or key risk indicators, are forward-looking early warnings. They track when risk exposure creeps toward a threshold the board refuses to tolerate, such as unpatched critical flaws sitting on internet-facing assets or unmonitored remote vendor tunnels into plant floors.

[EMMA|en-US] Security maturity metrics, meanwhile, place your overall capability on a recognized scale, such as the NIST Cybersecurity Framework or ISA sixty-two four forty-three, showing whether you are reactive, repeatable, managed, or continuously optimizing.

[NARRADOR|pt-BR] Um deslize comum de quem vem da operação é jogar dezenas de contadores de alerta na tela como se volume provasse trabalho. Para um conselho, mostrar dois milhões de ataques bloqueados não responde à única pergunta que importa: nosso risco real subiu ou caiu?

[EMMA|en-US] Every single chart you show a board must earn its place by answering three silent questions: where are we versus target, which way is the trend moving, and what action follows right now.

## Bloco 2 — Exemplos e contraste

[EMMA|en-US] Let's turn raw vanity metrics into executive-grade phrasing. First, the noisy operational version you should leave inside the SOC console.

[EMMA|en-US] Last quarter our perimeter firewalls blocked four point two million intrusion attempts, and the SOC closed eighteen thousand alerts with an average ticket queue of eleven hours.

[EMMA|en-US] Honest executives will quietly think: so what? Four million blocked scans might simply mean the internet stayed noisy. Now hear that reframed into a KRI paired with a KPI and a clear business implication.

[EMMA|en-US] [LENTO] Two critical KRIs breached our tolerance band this quarter: unpatched remote-access gateways on tier-one plants rose from zero to three, triggering an accelerated remediation sprint over the next fourteen days.

[EMMA|en-US] At natural speed:

[EMMA|en-US] Two critical KRIs breached our tolerance band this quarter: unpatched remote-access gateways on tier-one plants rose from zero to three, triggering an accelerated remediation sprint over the next fourteen days.

[EMMA|en-US] Notice the precision. You gave direction of travel, distance from tolerance band, scope in business terms, and an accountable remediation deadline. Zero chart clutter needed.

[EMMA|en-US] Now listen to how you frame security maturity without hiding behind arbitrary point scores.

[EMMA|en-US] Our OT detection maturity moved from tier two point one to tier two point eight against our year-end target of three point zero. The remaining gap sits entirely in two legacy European sites where passive sensors are scheduled for installation next month.

[EMMA|en-US] That sounds like a leader who commands the roadmap. Notice how you did not pretend a jump from two point one to two point eight means total safety; you tied the number directly to the specific residual gap and its scheduled closure.

[OLIVER|en-GB] Right, and from London there is a wonderfully practical vocabulary split on status colours that trips up mixed transatlantic teams.

[OLIVER|en-GB] In the United States, you often hear red, yellow, and green, or stoplight charts. In British board packs, we call that RAG status: red, amber, and green.

[OLIVER|en-GB] Watch out for that acronym, by the way. Earlier in the course, RAG stood for retrieval-augmented generation in AI engineering. In a British governance pack, RAG means red, amber, green status. Context tells you immediately which one is on the table.

[OLIVER|en-GB] Hear how I might phrase a quarterly update for the London audit committee.

[OLIVER|en-GB] Within our quarterly management information pack, vulnerability remediation sits at amber rather than green, purely because two bespoke vendor patches remain overdue. We have applied compensating controls whilst awaiting the formal fix, so overall plant exposure stays within appetite.

[EMMA|en-US] Catch Oliver's crisp British phrasing: management information pack instead of executive dashboard, amber instead of yellow, bespoke instead of custom, whilst, and stays within appetite. Both offices use KPI, KRI, and compensating controls identically.

[EMMA|en-US] Also notice spelling in written slide packs: American decks write analyze, color, favorable, and prioritized, whereas British packs write analyse, colour, favourable, and prioritised. Consistency matters far more than which side of the ocean you choose.

[EMMA|en-US] Here is another crucial skill: flagging watermelon metrics, meaning indicators that look green on the outside while rotting red underneath.

[EMMA|en-US] On paper, corporate patching looks green at ninety-six percent. However, the unpatched four percent includes two legacy engineering workstations controlling high-value lines, so I am deliberately flagging this metric as amber to avoid giving the board false comfort.

[NARRADOR|pt-BR] Essa expressão metafórica de métrica melancia, verde por fora e vermelha por dentro, é fortíssima em reuniões executivas globais. Mostrar transparência quando uma porcentagem alta esconde um ativo crítico constrói muito mais credibilidade do que pintar o painel inteiro de verde.

[EMMA|en-US] Boards have sharp radar for sanitized dashboards. Calling out your own amber or red status early, paired with compensating controls and an owner, signals executive maturity.

## Bloco 3 — Diálogo

[EMMA|en-US] Let's join Emma, Mark, and Oliver as they trim a bloated quarterly board deck down to one crisp metrics narrative before Friday's audit committee meeting.

[MARK|en-US] Okay, I dropped the slide count from twenty-eight down to twelve, but I still feel nervous cutting the monthly alert volume bar chart. That chart shows just how hard the Midwest SOC team worked this quarter.

[EMMA|en-US] I hear you, Mark, and we definitely recognize the team internally. Still, the audit committee does not fund effort; they fund risk reduction. If we open with alert volume, we invite thirty minutes of trivia instead of a five-minute decision on plant patching.

[OLIVER|en-GB] Quite so. If I may make a gentle suggestion, park the raw alert trends in the appendix and surface just three headline measures on the main slide: one KPI for mean time to contain, one KRI for exposed legacy assets, and our overall maturity trend.

[MARK|en-US] Fair enough. What about the corporate patching score? It hit ninety-six percent, which feels like our strongest green headline of the year.

[EMMA|en-US] Hold on. Does that ninety-six percent include the four engineering workstations on packaging line three that cannot reboot until the summer turnaround?

[MARK|en-US] No, those four are exempt from automated IT patching because a reboot kills the PLC handshake. Technically they fall outside the standard denominator.

[OLIVER|en-GB] Ah, classic watermelon metric, then. Green on the surface, decidedly amber once you lift the lid.

[OLIVER|en-GB] Better that we surface the exemption candidly ourselves than wait for an auditor to stumble across it in the footnotes.

[EMMA|en-US] One hundred percent. Let's report ninety-six percent across standard IT endpoints alongside a separate OT line item showing those four exempt workstations, protected by strict jump-host controls and passive monitoring until the turnaround window.

[MARK|en-US] That actually makes my plant look way more in control than pretending the gap doesn't exist.

[OLIVER|en-GB] Precisely. Boards do not expect zero residual risk; they expect an honest view of whether risk sits inside appetite, backed by a sensible plan to close anything drifting past amber.

[EMMA|en-US] And finish each metric slide with the exact same three-beat sentence: where the indicator stands, why it moved, and what decision or action follows. Zero guesswork for the room.

[MARK|en-US] Got it. I will rebuild the metrics page tonight and push the bar charts into the back pocket appendix.

[EMMA|en-US] Let's unpack four sharp lessons from that conversation. First, Emma distinguished internal effort metrics from executive risk-reduction metrics. Effort belongs in team reviews; exposure and control effectiveness belong in the boardroom.

[EMMA|en-US] Second, notice how I caught the hidden denominator problem and Mark candidly confirmed the exemption: leaving four critical workstations out quietly inflated the headline percentage. Always clarify scope and exclusions when reporting high percentages.

[EMMA|en-US] Third, hear Oliver's understated phrase: decidedly amber once you lift the lid. That gentle British idiom turns a potentially awkward transparency gap into a calm, matter-of-fact governance choice.

[EMMA|en-US] Fourth, notice the concept of risk appetite. Saying an exposure stays within appetite or breaches our tolerance band connects engineering reality directly to the language boards use every quarter.

[EMMA|en-US] Notice one more presentation discipline for visual clarity: never show more than three trend lines on one executive slide. When a board sees twelve squiggly curves, attention scatters and nobody spots the breach.

[EMMA|en-US] Pair every metric with three simple visual cues: baseline, target threshold, and trend arrow. One glance should tell a busy non-technical director whether exposure is shrinking, flat, or drifting dangerously upward.

[EMMA|en-US] Let's also replay that sharp exchange where I catch the hidden denominator problem and Mark candidly confirms the exemption. Hear how calmly both offices handle imperfect data.

[MARK|en-US] No, those four are exempt from automated IT patching because a reboot kills the PLC handshake. Technically they fall outside the standard denominator.

[OLIVER|en-GB] Ah, classic watermelon metric, then. Green on the surface, decidedly amber once you lift the lid. Better that we surface the exemption candidly ourselves than wait for an auditor to stumble across it in the footnotes.

[EMMA|en-US] One hundred percent. Report standard IT separately from exempt OT assets, backed by compensating controls.

[NARRADOR|pt-BR] Guarde a diferença prática entre KPI e KRI: o KPI mostra se o processo atingiu a meta do mês; já o KRI avisa antes que uma tendência vire incidente grave. Separar os dois evita discussões confusas sobre prioridade.

## Bloco 4 — Treino ativo

[EMMA|en-US] Let's lock these board-level metrics phrases into muscle memory. Eight phrases, first slow and then at natural boardroom cadence. Repeat out loud in every pause.

[EMMA|en-US] Phrase one. Separating vanity volume from real risk reduction.

[EMMA|en-US] [LENTO] Senior executives do not consume operational telemetry; they consume clear decision signals.

[PAUSA 6s]

[EMMA|en-US] Senior executives do not consume operational telemetry; they consume clear decision signals.

[PAUSA 6s]

[EMMA|en-US] Phrase two. Reporting a KRI threshold breach precisely.

[EMMA|en-US] [LENTO] Two critical KRIs breached our tolerance band this quarter, triggering an accelerated remediation sprint.

[PAUSA 6s]

[EMMA|en-US] Two critical KRIs breached our tolerance band this quarter, triggering an accelerated remediation sprint.

[PAUSA 6s]

[EMMA|en-US] Phrase three. Tying maturity scores to concrete remaining gaps.

[EMMA|en-US] [LENTO] Our OT detection maturity rose to two point eight, with the remaining gap concentrated in two legacy sites.

[PAUSA 6s]

[EMMA|en-US] Our OT detection maturity rose to two point eight, with the remaining gap concentrated in two legacy sites.

[PAUSA 6s]

[EMMA|en-US] Phrase four. Exposing a hidden denominator issue honestly.

[EMMA|en-US] [LENTO] I am deliberately flagging this metric as amber to avoid giving the board false comfort.

[PAUSA 6s]

[EMMA|en-US] I am deliberately flagging this metric as amber to avoid giving the board false comfort.

[PAUSA 6s]

[EMMA|en-US] Phrase five. Linking technical controls to risk appetite.

[EMMA|en-US] [LENTO] Compensating controls remain active until the turnaround window, keeping overall plant exposure within appetite.

[PAUSA 6s]

[EMMA|en-US] Compensating controls remain active until the turnaround window, keeping overall plant exposure within appetite.

[PAUSA 6s]

[EMMA|en-US] Phrase six. Framing every slide around trend and next action.

[EMMA|en-US] [LENTO] Every metric we show answers three questions: status against target, direction of travel, and next action.

[PAUSA 6s]

[EMMA|en-US] Every metric we show answers three questions: status against target, direction of travel, and next action.

[PAUSA 6s]

[EMMA|en-US] Phrase seven. British audit-committee phrasing with Oliver.

[OLIVER|en-GB] [LENTO] Within our quarterly management information pack, vulnerability remediation sits at amber rather than green.

[PAUSA 6s]

[OLIVER|en-GB] Within our quarterly management information pack, vulnerability remediation sits at amber rather than green.

[PAUSA 6s]

[EMMA|en-US] Phrase eight. Clarifying scope and exclusions transparently.

[EMMA|en-US] [LENTO] To avoid inflating the headline percentage, we report exempt OT assets separately from standard IT endpoints.

[PAUSA 6s]

[EMMA|en-US] To avoid inflating the headline percentage, we report exempt OT assets separately from standard IT endpoints.

[PAUSA 6s]

[EMMA|en-US] Crisp and authoritative. Notice how dropping every unnecessary adjective lets the numbers and thresholds carry full weight.

## Bloco 5 — Desafio rápido

[EMMA|en-US] Three rapid challenges. Respond out loud during each pause before checking our model line.

[EMMA|en-US] Challenge one. A director asks why you cut the chart showing three million blocked firewall attempts. Explain why concisely without sounding dismissive.

[PAUSA 7s]

[EMMA|en-US] Blocked packet counts measure external noise rather than internal safety, so I placed that trend in the appendix and kept the main slide focused on exposure and containment time.

[EMMA|en-US] Challenge two. Explain in one clear sentence that a ninety-eight percent patch rate excludes three critical legacy PLCs, so you are rating it amber instead of green.

[PAUSA 7s]

[EMMA|en-US] Although standard IT patching reads ninety-eight percent, three critical legacy PLCs remain exempt until summer shutdown, so I am flagging the metric amber and tracking compensating controls separately.

[EMMA|en-US] Challenge three. In Oliver's British board-pack register, report that patching stays within risk appetite despite two overdue vendor fixes.

[PAUSA 7s]

[OLIVER|en-GB] Whilst two bespoke vendor patches remain slightly overdue, active compensating controls keep our overall plant exposure comfortably within the board's agreed risk appetite.

[EMMA|en-US] Quick recap of lesson ninety-two. Separate KPIs that track performance, KRIs that warn of rising exposure, and maturity tiers anchored to real gaps.

[EMMA|en-US] Ditch vanity graphs, expose watermelon metrics early, watch yellow versus amber across transatlantic packs, and tie every figure to risk appetite and next action.

[EMMA|en-US] In lesson ninety-three, we move from reporting today's numbers to pitching multi-year IT and OT security and AI governance roadmaps. See you there.

[MARK|en-US] Catch you in the next one, everyone.

[OLIVER|en-GB] Cheers, speak shortly.
