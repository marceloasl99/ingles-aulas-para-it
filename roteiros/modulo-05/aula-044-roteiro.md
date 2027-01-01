# Aula 044 — Acesso Remoto Seguro (SRA) e PAM: controlando fornecedores externos sem travar a manutenção

## Bloco 1 — Conceito do dia

[EMMA|en-US] Welcome to lesson forty-four. At the end of lesson forty-three, our passive monitoring caught an unauthorized night-shift contractor laptop pushing write commands inside a production zone.

[EMMA|en-US] Today we solve that exact problem at the architectural level using Secure Remote Access, known as SRA, paired with Privileged Access Management, known as PAM.

[EMMA|en-US] Here is the core tension every OT security leader faces. If you leave wide-open vendor VPNs running twenty-four by seven, attackers treat your third-party suppliers like a free highway straight into your PLCs.

[EMMA|en-US] Yet if you shut down remote vendor support completely, one stalled packaging line at three in the morning costs tens of thousands of dollars while you wait for an OEM engineer to fly in.

[NARRADOR|pt-BR] O segredo executivo desta aula é parar de tratar segurança e manutenção como inimigas. Quando você apresenta acesso remoto seguro para a diretoria ou para a fábrica, o argumento vencedor não é bloquear o fornecedor, mas oferecer um caminho rápido, auditável e revogável.

[EMMA|en-US] Mature plants resolve that conflict by replacing standing VPN tunnels with brokered, just-in-time, fully recorded sessions that keep operations in complete control.

## Bloco 2 — Exemplos e contraste

[EMMA|en-US] Let's walk through the five building blocks you need to describe cleanly in architecture reviews and vendor negotiations.

[EMMA|en-US] First, ditch flat corporate VPNs in favor of brokered access through a hardened jump host, sometimes called a bastion host, inside the Level Three point five industrial DMZ.

[EMMA|en-US] Notice why the wording "no direct inbound path" matters so much to auditors.

[EMMA|en-US] [LENTO] External vendors never route straight to controllers; every session terminates inside the industrial DMZ on a hardened jump host.

[EMMA|en-US] Second, eliminate standing privileges with just-in-time access, often shortened to JIT. Instead of leaving vendor accounts active year-round, access opens strictly against an approved maintenance ticket and expires automatically when the window closes.

[EMMA|en-US] Third, give plant operations an explicit approval gate and a kill switch. In safety-critical manufacturing, cybersecurity never overrides the control room.

[EMMA|en-US] Before a vendor connects, the shift supervisor grants approval, and plant staff retain a one-click kill switch to terminate the session immediately if anything looks unsafe.

[EMMA|en-US] Fourth, pair SRA with PAM credential vaulting. Vendors should never write shared PLC passwords on sticky notes or keep them inside personal laptops.

[EMMA|en-US] With credential vaulting and transparent injection, the PAM platform logs the vendor into the target workstation without ever exposing the raw password, then rotates that secret automatically after teardown.

[EMMA|en-US] Fifth, enforce full session recording and keystroke logging across RDP, SSH, and web HMI sessions. Recording solves two problems at once: forensic auditability for security, and fast troubleshooting replay when a vendor changes a setting and leaves.

[EMMA|en-US] What about browser-based, clientless gateways compared with legacy vendor VPN clients? Browser-based portals eliminate the need to deploy fragile VPN software onto contractor laptops and cut down protocol exposure to only the approved target application.

[EMMA|en-US] What about transferring firmware files or vendor project updates? Never let unmanaged external laptops bridge files directly. Route updates through a clean staging kiosk with malware scanning before anything moves inside the control zone.

[EMMA|en-US] One more distinction worth mastering for vendor reviews: session monitoring versus session recording. Live monitoring lets an OT engineer watch actions in real time and intervene immediately, while recording archives immutable evidence for post-incident review and compliance audits.

[EMMA|en-US] Now let's hear from Oliver in London on the transatlantic phrasing you will encounter with European suppliers and auditors.

[OLIVER|en-GB] Right, from a London perspective, watch a few authentic wording differences. Where American teams tend to say vendor, contractor, and centralized defense, British stakeholders more often refer to a third-party supplier or OEM engineer, centralised defence, and authorisation workflows.

[OLIVER|en-GB] You will also hear us talk about a maintenance slot or timetable instead of a schedule, and suspending third-party accounts whilst the engineer is on holiday rather than on vacation.

[OLIVER|en-GB] That said, core technical terms such as jump host, bastion host, session recording, least privilege, just-in-time access, and break-glass workflow are completely shared across both regions.

[OLIVER|en-GB] Also keep an ear out for British understatement when negotiating contracts.

[OLIVER|en-GB] If I tell a supplier that permanent standing access feels less than ideal from an audit standpoint, I am politely telling them we will not sign the contract until it is removed.

[EMMA|en-US] Great catch. In Austin, I put that more bluntly during contract scoping.

[EMMA|en-US] Standing vendor VPN access is off the table. Let's scope ticket-based, just-in-time access with session recording instead.

[NARRADOR|pt-BR] Cuidado com um erro de portunglês: dizer que o fornecedor precisa de acesso livre em emergência soa como negligência. Em inglês executivo, fale em acesso emergencial temporário e controlado, com alerta imediato à segurança.

[EMMA|en-US] Let's make sure we also tie this back to lifecycle hygiene. Whenever a contractor switches teams or finishes a project, their named identity must be disabled immediately, preventing orphaned accounts from lingering inside your jump host directory.

[EMMA|en-US] That distinction separates a frantic firewall exception from a mature break-glass process. Pre-approved emergency workflows let an on-call engineer restore a stalled line in minutes while triggering real-time alerts to the SOC.

## Bloco 3 — Diálogo

[EMMA|en-US] Let's hear this trade-off live. Mark is frustrated because a packaging OEM keeps demanding a permanent VPN account for faster support. Oliver joins from London because the same supplier supports two European plants. Listen naturally.

[MARK|en-US] Emma, Oliver, the OEM support manager pushed back hard this morning. They claim our new SRA platform adds too much friction and threatens our recovery SLA if Line Two stops overnight.

[EMMA|en-US] Classic vendor pushback. Before we concede anything, what exact workflow are they objecting to? Approval timing, credential setup, or file transfer?

[MARK|en-US] Mostly approval timing and logins. They used to fire up a legacy VPN client, type a shared administrator password, and jump straight onto the engineering workstation in ninety seconds.

[OLIVER|en-GB] Right, and that is precisely why our last audit flagged that supplier. Between you and me, permanent shared VPN access is frankly rather indefensible when an unmanaged laptop can push firmware straight to a live controller.

[EMMA|en-US] Agreed, and remember our passive monitoring just caught an unscheduled night-shift write command last week. Let's answer the OEM with speed facts instead of just quoting policy.

[MARK|en-US] Good angle. How do we show them we are not blocking urgent maintenance?

[EMMA|en-US] Offer them two clean paths. For planned maintenance, they submit a ticket ahead of the window, get time-boxed just-in-time access through the jump host, and our PAM vaults and injects the password automatically.

[EMMA|en-US] And for unplanned middle-of-the-night breakdowns, we give them a pre-staged emergency break-glass flow. On-call operations clicks approve, the session opens in under two minutes, and the SOC gets an automatic notification with full video recording.

[OLIVER|en-GB] Spot on. Notice how that actually trims downtime for the OEM too. They no longer waste half an hour hunting for a password tucked inside an outdated spreadsheet, and if a change misfires, both teams can replay the exact session recording straight away.

[MARK|en-US] I like that framing, especially the kill switch. Our shift supervisors were actually nervous about letting any third party touch Line Two remotely without a local way to cut the cord.

[EMMA|en-US] Make the kill switch non-negotiable in the runbook. Tell the OEM that operations holds final authority to terminate any active session instantly if plant conditions shift.

[OLIVER|en-GB] One practical caveat from our Leeds rollout: do test the staging kiosk before the first emergency call. If their engineer tries to upload a controller patch whilst the kiosk blocks executable files, you will lose precious minutes diagnosing permissions instead of fixing the line.

[MARK|en-US] Smart catch. I will schedule a dry run this Thursday with the OEM technician during a quiet shift window, test the browser-based gateway, and confirm the emergency escalation path works end to end.

[EMMA|en-US] Also make sure the vendor contract explicitly requires individual named accounts, MFA, and revocation upon personnel reassignment. No generic support mailbox logins ever again.

[OLIVER|en-GB] Brilliant. Once the supplier sees the two-minute emergency turnaround and automated credential injection, they usually stop grumbling and appreciate how orderly it is.

[EMMA|en-US] Let's step back and highlight four executive moves inside that conversation.

[EMMA|en-US] First, notice I asked what specific step caused friction instead of arguing abstractly about security. Pinpointing approval timing versus logins lets you solve the real bottleneck fast.

[EMMA|en-US] Second, notice how Mark translated shared risk into operational value: the shift supervisor's kill switch turned a security requirement into a local safety feature that operations actually wants.

[EMMA|en-US] Third, hear Oliver's pragmatic operational insight about testing the staging kiosk in a dry run. True senior engineering always anticipates edge cases before an outage strikes.

[EMMA|en-US] Fourth, pay attention to the vocabulary we locked in: brokered access, just-in-time privileges, credential vaulting, session recording, break-glass workflow, and kill switch. Together, they cover virtually every enterprise SRA and PAM conversation.

[NARRADOR|pt-BR] Observe como Emma e Oliver evitaram frases defensivas. Eles não disseram simplesmente que a regra impede exceções. Em vez disso, mostraram como o acesso sob demanda com cofre de senhas e aprovação rápida protege a fábrica e reduz o tempo perdido procurando credenciais antigas.

[EMMA|en-US] Let's replay Oliver's sharpest persuasion line so you absorb the phrasing and calm British authority.

[OLIVER|en-GB] Notice how that actually trims downtime for the OEM too. They no longer waste half an hour hunting for a password tucked inside an outdated spreadsheet, and if a change misfires, both teams can replay the exact session recording straight away.

## Bloco 4 — Treino ativo

[EMMA|en-US] Time to shadow eight high-precision sentences on Secure Remote Access and PAM. Repeat aloud during every pause, first slowly and then at natural executive pace.

[EMMA|en-US] Phrase one. Describing brokered DMZ termination.

[EMMA|en-US] [LENTO] External vendors never route straight to controllers; every session terminates on a hardened jump host.

[PAUSA 6s]

[EMMA|en-US] External vendors never route straight to controllers; every session terminates on a hardened jump host.

[PAUSA 6s]

[EMMA|en-US] Phrase two. Defining just-in-time access.

[EMMA|en-US] [LENTO] Access opens strictly against an approved maintenance ticket and expires automatically when the window closes.

[PAUSA 6s]

[EMMA|en-US] Access opens strictly against an approved maintenance ticket and expires automatically when the window closes.

[PAUSA 6s]

[EMMA|en-US] Phrase three. Positioning the operator kill switch.

[EMMA|en-US] [LENTO] Plant operations holds final authority and retains a one-click kill switch to terminate any active session.

[PAUSA 6s]

[EMMA|en-US] Plant operations holds final authority and retains a one-click kill switch to terminate any active session.

[PAUSA 6s]

[EMMA|en-US] Phrase four. Explaining credential vaulting and rotation.

[EMMA|en-US] [LENTO] PAM vaults and injects credentials transparently, then rotates each password automatically after session teardown.

[PAUSA 6s]

[EMMA|en-US] PAM vaults and injects credentials transparently, then rotates each password automatically after session teardown.

[PAUSA 6s]

[EMMA|en-US] Phrase five. Justifying full session recording.

[EMMA|en-US] [LENTO] Full session recording gives security clear audit evidence and gives engineers fast troubleshooting replay.

[PAUSA 6s]

[EMMA|en-US] Full session recording gives security clear audit evidence and gives engineers fast troubleshooting replay.

[PAUSA 6s]

[EMMA|en-US] Phrase six. Framing emergency break-glass access.

[EMMA|en-US] [LENTO] Our pre-staged break-glass workflow restores vendor support in under two minutes while alerting the SOC immediately.

[PAUSA 6s]

[EMMA|en-US] Our pre-staged break-glass workflow restores vendor support in under two minutes while alerting the SOC immediately.

[PAUSA 6s]

[EMMA|en-US] Phrase seven. Requiring named accounts in contracts.

[EMMA|en-US] [LENTO] Every supplier engineer must use an individual named account protected by MFA rather than shared logins.

[PAUSA 6s]

[EMMA|en-US] Every supplier engineer must use an individual named account protected by MFA rather than shared logins.

[PAUSA 6s]

[EMMA|en-US] Phrase eight. British understatement in vendor pushback.

[OLIVER|en-GB] [LENTO] Permanent standing access feels rather indefensible from an audit standpoint, so we ought to phase it out straight away.

[PAUSA 6s]

[OLIVER|en-GB] Permanent standing access feels rather indefensible from an audit standpoint, so we ought to phase it out straight away.

[PAUSA 6s]

[EMMA|en-US] Excellent cadence. Notice how crisp those verbs sound: terminate, expire, vault, inject, rotate, replay, and revoke.

## Bloco 5 — Desafio rápido

[EMMA|en-US] Three real-world pushback drills. Speak your answer aloud in the pause, then compare with our model phrasing.

[EMMA|en-US] Challenge one. A vendor claims they need a permanent VPN with a shared admin password so they can react quickly to night-shift breakdowns. Reframe the solution without hurting maintenance speed.

[PAUSA 7s]

[EMMA|en-US] Permanent standing access is off the table, yet we will not slow down urgent repairs. Our pre-staged break-glass flow opens a recorded jump-host session with vaulted credentials in under two minutes.

[EMMA|en-US] Challenge two. A plant manager worries a remote contractor might make a dangerous mistake while logged into a live HMI. Explain how SRA keeps operations in control.

[PAUSA 7s]

[EMMA|en-US] Operations explicitly approves every incoming session first, monitors live activity, and keeps a one-click kill switch ready to disconnect the vendor immediately if plant safety shifts.

[EMMA|en-US] Challenge three. Explain to a British auditor why you route vendor firmware files through a staging kiosk instead of direct laptop sharing.

[PAUSA 7s]

[OLIVER|en-GB] Unmanaged supplier laptops introduce unnecessary malware risk, so we stage every firmware update through a scanned kiosk whilst ensuring urgent maintenance slots stay completely unblocked.

[EMMA|en-US] Strong recap. Replace flat vendor VPNs with brokered jump hosts in the industrial DMZ, just-in-time ticket-based access, operator approval with a kill switch, vaulted password injection, session recording, and scanned staging kiosks.

[EMMA|en-US] Now that remote entry points are tightly controlled, lesson forty-five zooms out to the big architectural question: how do you adapt Zero Trust across converged IT and OT environments without breaking deterministic industrial constraints? See you there.

[MARK|en-US] Schedule that dry run before Friday, see you in the next one.

[OLIVER|en-GB] Cheers, catch you shortly.
