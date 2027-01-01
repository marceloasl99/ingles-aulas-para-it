# Aula 047 — Gestão de vulnerabilidades em OT: compensating controls e priorização baseada em risco real

## Bloco 1 — Conceito do dia

[EMMA|en-US] Welcome to lesson forty-seven. Now that we have cleaned up identities in lesson forty-six, we face the classic industrial dilemma: what do you do when a critical vulnerability hits a PLC or legacy workstation that you simply cannot patch?

[EMMA|en-US] In corporate IT, the textbook playbook says scan aggressively, sort by CVSS score, and patch within thirty days. On a factory floor, running that exact playbook can trip a safety controller or halt an entire production line.

[EMMA|en-US] Today we cover OT vulnerability management: how to speak fluently about risk-based prioritization, passive assessment, compensating controls, and formal exception governance.

[NARRADOR|pt-BR] O maior erro de profissionais vindos de TI é tratar qualquer alerta crítico como emergência imediata de atualização. Em inglês executivo de OT, você precisa mostrar critério: distinguir severidade teórica de risco operacional real.

[EMMA|en-US] Senior leaders do not want a spreadsheet with three hundred red CVEs. They want a defensible decision: patch now, mitigate with compensating controls until the next scheduled outage, or formally accept the residual risk.

## Bloco 2 — Exemplos e contraste

[EMMA|en-US] Let's start with why raw CVSS scores mislead in OT. A CVSS nine point eight vulnerability sounds terrifying on paper. Yet if that device sits air-gapped behind a strict firewall with no path from IT or the internet, its real-world likelihood drops sharply.

[EMMA|en-US] Risk-based prioritization weighs five factors together: CVSS severity, known exploitation such as the CISA KEV catalog, exploit probability like EPSS, network reachability, and asset criticality including physical safety impact.

[EMMA|en-US] Listen to how cleanly you frame that distinction during a review.

[EMMA|en-US] Raw CVSS severity alone does not drive our remediation queue; we prioritize vulnerabilities based on active exploitation, network exposure, and safety criticality.

[EMMA|en-US] Notice also how we find vulnerabilities safely. Active port sweeps and aggressive scanners can crash fragile legacy firmware. In OT, we lean on passive asset inventory, protocol fingerprinting, and matching firmware versions against an SBOM, a Software Bill of Materials.

[EMMA|en-US] Now comes the centerpiece phrase of today's lesson: compensating controls. When a vendor has not released a certified patch, or when taking the line down costs fifty thousand dollars an hour, you wrap the asset in layered defenses instead.

[EMMA|en-US] Common OT compensating controls include tight VLAN segmentation, strict firewall ACLs, virtual patching through IPS signatures, application allowlisting, disabling unused services and ports, locking USB interfaces, and setting physical PLC key switches to run mode.

[EMMA|en-US] Note the modern terminology shift: say application allowlisting rather than whitelisting. It is the accepted standard across North American and European engineering teams.

[EMMA|en-US] [LENTO] When we cannot patch immediately, we deploy compensating controls to reduce exposure until the next scheduled turnaround.

[EMMA|en-US] Notice the word turnaround. In continuous-process industries like oil, gas, and chemicals, a planned maintenance shutdown is often called a turnaround. In discrete manufacturing, you also hear scheduled outage or planned downtime.

[EMMA|en-US] And when residual risk still remains, never leave it buried in an email thread. Put it through a formal, time-bound risk acceptance workflow signed off by the asset owner, the plant manager, and the security lead.

[OLIVER|en-GB] From London, a quick word on British usage and boardroom nuance. We spell it prioritisation, catalogue, and programme, and whilst Americans frequently say turnaround or scheduled outage, our European plants often refer to a planned shutdown or maintenance window.

[OLIVER|en-GB] You will also hear senior executives in the United Kingdom lean heavily on the phrase risk appetite. Rather than calling an unpatched controller reckless, we are far more likely to say it sits outside our current risk appetite.

[OLIVER|en-GB] Listen carefully to British understatement in risk reviews. If I tell a committee that an exception is "rather difficult to defend to the insurers", I am not being mildly cautious. I am telling you to fix it before signing anything.

[OLIVER|en-GB] One last check: terms like compensating controls, virtual patching, residual risk, and allowlisting mean exactly the same thing in Austin and London. Only the spelling of words like prioritisation and the tone of escalation really shift.

[NARRADOR|pt-BR] Cuidado com uma tradução traiçoeira: falar em "aceitar o risco" sem contexto soa passivo demais. Em reuniões avançadas, sempre associe a aceitação de risco a um prazo determinado, a controles compensatórios ativos e a uma revisão formal agendada.

[EMMA|en-US] Let's practice one more high-impact verb: remediate versus mitigate. Remediating removes the root vulnerability, usually by patching or upgrading. Mitigating reduces its likelihood or blast radius through compensating controls. Never tell an auditor you remediated a flaw when you only restricted access to it.

[EMMA|en-US] Here is that exact precision in one executive sentence.

[EMMA|en-US] We have mitigated the immediate exposure through segmentation and allowlisting, and full remediation is scheduled for the third-quarter turnaround.

[EMMA|en-US] One quick bonus metric helps in board briefings: EPSS, the Exploit Prediction Scoring System. Unlike raw CVSS, EPSS estimates the probability that a flaw will actually be exploited in the wild over the next thirty days.

[OLIVER|en-GB] Very useful alongside the CISA KEV catalogue. Remember as well that a virtual patch at the perimeter firewall buys breathing room, yet it never replaces proper OEM-certified firmware testing once the next planned shutdown arrives.

[EMMA|en-US] Spot on. Communicate both layers transparently: interim risk reduction today, and permanent vendor-certified patching queued in the maintenance calendar.

## Bloco 3 — Diálogo

[EMMA|en-US] Let's drop into a real triage call. A weekly report just flagged forty critical CVEs on the packaging line at the Midwest plant. Mark is pushing back against an emergency shutdown, and Oliver joins from London to align on risk governance.

[MARK|en-US] Emma, I just got escalated because an IT scanner template tagged forty critical vulnerabilities on packaging line two. The vendor has not even certified the patch yet, and shutting down mid-week will cost us two hundred thousand dollars.

[EMMA|en-US] Hold on, let's slow this down and triage properly. First, who ran an active scan against line two? We agreed months ago to stick strictly to passive inventory matching on that zone.

[MARK|en-US] False alarm on that part, it came from an automated SBOM import tied to our firmware catalog, not an active probe. Still, management sees forty red flags and wants a patch plan by Friday.

[EMMA|en-US] Good. Let's cut through the noise. Out of those forty CVEs, how many appear in the CISA KEV catalog or carry a known exploit path crossing the Industrial DMZ?

[MARK|en-US] Three are in KEV, and only one affects the engineering workstation sitting right below the DMZ firewall. The rest sit on isolated controllers running behind strict ACLs.

[OLIVER|en-GB] Right, that completely reframes the conversation. Presenting forty uncontextualised scores to the board only breeds panic. I suggest we isolate that one exposed workstation straight away and focus our remediation narrative on genuine reachability.

[EMMA|en-US] Agreed. Can we lock down that workstation today with application allowlisting, tightened firewall rules, and disabled USB ports?

[MARK|en-US] Yes, operations can apply those compensating controls during tonight's shift gap without dropping production. Full OS patching still has to wait until the planned turnaround in eight weeks.

[OLIVER|en-GB] Sensible plan. Just be careful with the wording in your executive summary. Do not claim the flaw is remediated tonight; state clearly that it is mitigated via compensating controls, and attach a time-bound risk acceptance signed off until the shutdown.

[MARK|en-US] Got it. And what about the other thirty-nine vulnerabilities deeper inside the cell?

[EMMA|en-US] Document them in our risk register with passive monitoring enabled and confirm physical PLC key switches stay in run mode. If any OEM releases a certified patch before the turnaround, we re-evaluate inside the regular change board.

[OLIVER|en-GB] Just note that if the single exposed workstation remains reachable from corporate IT overnight, that would be rather difficult to defend to the insurers. So let us get those ACLs tightened before close of play today.

[MARK|en-US] Consider it done. I will push the updated ticket in an hour and circle back once monitoring confirms traffic stays clean.

[MARK|en-US] Oh, one detail for the exception form: how long should we set the expiration date before the next mandatory risk review?

[EMMA|en-US] Set it to expire one week after the scheduled turnaround, Mark. That forces engineering to confirm the patch actually landed and verified cleanly before anyone closes the risk entry.

[EMMA|en-US] Look at how sharp that dialogue was. First, Emma immediately separated passive SBOM matching from risky active scanning, catching a governance risk before defending the schedule.

[EMMA|en-US] Second, notice the phrase "cut through the noise" to focus leadership on the three KEV items and the single reachable asset rather than forty raw scores.

[EMMA|en-US] Third, Oliver nailed the executive distinction between "remediated" and "mitigated", protecting the team from over-promising to auditors.

[EMMA|en-US] Fourth, hear Oliver's British idioms: "close of play" meaning end of the business day, and "rather difficult to defend to the insurers" as polite urgency to finish the ACL change tonight.

[NARRADOR|pt-BR] Repare também na distinção que Oliver destacou ao dizer que os controles serão mantidos até a janela programada. Nunca misture mitigar com remediar em relatórios executivos: essa única distinção evita cobranças futuras de auditoria e mostra maturidade de segurança industrial.

[EMMA|en-US] Let's replay Oliver's two key lines at natural speed so you catch both the technical nuance and the tone.

[OLIVER|en-GB] Do not claim the flaw is remediated tonight; state clearly that it is mitigated via compensating controls, and attach a time-bound risk acceptance signed off until the shutdown.

[OLIVER|en-GB] Just note that if the single exposed workstation remains reachable from corporate IT overnight, that would be rather difficult to defend to the insurers. So let us get those ACLs tightened before close of play today.

## Bloco 4 — Treino ativo

[EMMA|en-US] Let's shadow seven core phrases from today's session. Slow pass first, repeat during the pause, then match natural speed.

[EMMA|en-US] Phrase one. Replacing raw CVSS sorting with real risk prioritization.

[EMMA|en-US] [LENTO] Raw CVSS severity alone does not drive our remediation queue; we prioritize by active exploitation and reachability.

[PAUSA 7s]

[EMMA|en-US] Raw CVSS severity alone does not drive our remediation queue; we prioritize by active exploitation and reachability.

[PAUSA 7s]

[EMMA|en-US] Phrase two. Protecting fragile OT assets from active probes.

[EMMA|en-US] [LENTO] We rely on passive inventory and SBOM matching instead of aggressive active scanning on production networks.

[PAUSA 7s]

[EMMA|en-US] We rely on passive inventory and SBOM matching instead of aggressive active scanning on production networks.

[PAUSA 7s]

[EMMA|en-US] Phrase three. Framing compensating controls cleanly.

[EMMA|en-US] [LENTO] When we cannot patch immediately, we deploy compensating controls until the next scheduled turnaround.

[PAUSA 6s]

[EMMA|en-US] When we cannot patch immediately, we deploy compensating controls until the next scheduled turnaround.

[PAUSA 6s]

[EMMA|en-US] Phrase four. Precision between mitigate and remediate.

[EMMA|en-US] [LENTO] We have mitigated the immediate exposure through segmentation, and full remediation is scheduled for the turnaround.

[PAUSA 7s]

[EMMA|en-US] We have mitigated the immediate exposure through segmentation, and full remediation is scheduled for the turnaround.

[PAUSA 7s]

[EMMA|en-US] Phrase five. Time-bound risk acceptance language.

[EMMA|en-US] [LENTO] Any residual risk requires a time-bound exception signed off by both the asset owner and plant leadership.

[PAUSA 7s]

[EMMA|en-US] Any residual risk requires a time-bound exception signed off by both the asset owner and plant leadership.

[PAUSA 7s]

[EMMA|en-US] Phrase six. Focusing executives on what matters.

[EMMA|en-US] [LENTO] Out of forty flagged vulnerabilities, only one carries an active exploit path crossing the Industrial DMZ.

[PAUSA 7s]

[EMMA|en-US] Out of forty flagged vulnerabilities, only one carries an active exploit path crossing the Industrial DMZ.

[PAUSA 7s]

[EMMA|en-US] Phrase seven. British executive risk phrasing with Oliver.

[OLIVER|en-GB] [LENTO] Leaving an unpatched workstation reachable from IT sits well outside our current risk appetite.

[PAUSA 6s]

[OLIVER|en-GB] Leaving an unpatched workstation reachable from IT sits well outside our current risk appetite.

[PAUSA 6s]

[EMMA|en-US] Great rhythm. Notice how clear and calm those statements sound when you replace panic with structured risk language.

## Bloco 5 — Desafio rápido

[EMMA|en-US] Three fast scenarios. Respond out loud in the pause, then check our model answer.

[EMMA|en-US] Challenge one. Leadership demands that you patch a critical legacy PLC tomorrow morning. Push back diplomatically using risk prioritization and compensating controls.

[PAUSA 7s]

[EMMA|en-US] Patching before OEM certification risks an unplanned outage. Instead, let us isolate it with strict ACLs and allowlisting now and schedule remediation for the next turnaround.

[EMMA|en-US] Challenge two. A junior engineer writes in a ticket that a vulnerability was "remediated" simply by restricting firewall access. Correct that wording precisely.

[PAUSA 7s]

[EMMA|en-US] Firewall restrictions mitigate the exposure by reducing reachability; full remediation only happens once we apply the vendor patch or retire the vulnerable service.

[EMMA|en-US] Challenge three. Explain briefly to a London auditor why you use SBOM matching rather than active scanners on a live production cell.

[PAUSA 7s]

[OLIVER|en-GB] Active scanners can crash fragile legacy firmware, so we match firmware inventories against SBOMs passively and monitor traffic without touching the line.

[EMMA|en-US] Quick recap. Never rank OT vulnerabilities by raw CVSS alone; combine exploitation, reachability, and safety impact. Avoid active probing on sensitive cells, deploy layered compensating controls like segmentation and allowlisting, keep formal time-bound risk acceptances, and never confuse mitigate with remediate.

[EMMA|en-US] In lesson forty-eight, we step beyond the plant walls into cloud, hybrid environments, and IIoT, connecting the factory to the cloud without opening the back door. See you there.

[MARK|en-US] Catch you in the next lesson.

[OLIVER|en-GB] Cheers, speak soon.
