# Aula 046 — Identidade e Acesso (IAM, SSO, MFA, SAML, OIDC): eliminando contas compartilhadas na planta

## Bloco 1 — Conceito do dia

[EMMA|en-US] Welcome to lesson forty-six. In lesson forty-five, we adapted Zero Trust to industrial constraints. Today we tackle the backbone of that model: Identity and Access Management, often shortened to IAM.

[EMMA|en-US] In our Austin architecture reviews, one finding shows up on almost every plant floor: shared operator accounts. Everyone types the same generic login into the HMI, and accountability vanishes overnight.

[EMMA|en-US] When an incident hits, shared credentials destroy attribution and non-repudiation. Logs only tell you that someone named "operator" changed a setpoint at two in the morning. They never tell you who actually touched the keyboard.

[NARRADOR|pt-BR] Na prática, muitos times mantêm logins compartilhados por medo de atrasar a troca de turno. O desafio de hoje é saber explicar IAM, SSO e MFA em inglês executivo, propondo segurança sem travar a operação.

[EMMA|en-US] To eliminate shared logins cleanly, senior engineers rely on four pillars: IAM governance, Single Sign-On or SSO, strong Multi-Factor Authentication or MFA, and modern federation protocols, specifically SAML and OpenID Connect, known as OIDC.

[EMMA|en-US] Let's make sure we speak about those standards with precision. In corporate IT, teams sometimes blur authentication, authorization, and federation. On an architecture call with auditors or vendors, mixing them up weakens your credibility immediately.

## Bloco 2 — Exemplos e contraste

[EMMA|en-US] Start with the IAM lifecycle. Industry veterans often call it joiner, mover, leaver. Whenever someone joins, changes roles, or leaves the company, their access must update automatically rather than sitting around indefinitely.

[EMMA|en-US] Two access models dominate our discussions. RBAC, role-based access control, grants permissions by job function, like maintenance technician or control engineer. ABAC, attribute-based access control, refines access using context such as shift time, plant location, or device trust.

[EMMA|en-US] Listen to how naturally we frame least privilege in a review.

[EMMA|en-US] Under our least-privilege policy, maintenance engineers only hold elevated permissions during approved change windows, and orphaned accounts are revoked within twenty-four hours of departure.

[EMMA|en-US] Now let's untangle SSO protocols: SAML, OAuth two, and OIDC. Here is the clean distinction native architects use.

[EMMA|en-US] SAML is an XML-based federation standard designed for enterprise workforce SSO. It passes signed assertions from an identity provider to a service provider, so staff log in once to access legacy web portals and SCADA dashboards.

[EMMA|en-US] OAuth two handles delegated authorization, not authentication. It tells an application what resources a user or service can access through scoped tokens.

[EMMA|en-US] OIDC, or OpenID Connect, sits right on top of OAuth two and adds a lightweight identity layer using JSON web tokens. That makes it ideal for modern cloud consoles, mobile apps, and internal APIs.

[EMMA|en-US] [LENTO] SAML handles classic enterprise single sign-on, OAuth two handles delegated authorization, and OIDC adds modern identity verification on top.

[EMMA|en-US] Let's add MFA to the picture. Not all MFA is equal. SMS codes and basic push notifications leave teams exposed to SIM swapping and MFA fatigue, sometimes called prompt bombing, where attackers spam approvals until a tired engineer taps accept.

[EMMA|en-US] That is why mature environments prioritize phishing-resistant MFA, such as FIDO two hardware security keys or client certificates paired with a user credential on managed devices.

[EMMA|en-US] On the plant floor, of course, smartphones may be banned in hazardous areas, and operators wearing heavy gloves cannot tap tiny screens. Good OT architects pair local badge taps or smart cards with rapid user switching instead of weakening security.

[EMMA|en-US] And never forget non-human identities. Service accounts running scheduled backups or historian collectors need vaulted credentials, strict rotation, and monitoring, never hard-coded passwords buried inside scripts.

[OLIVER|en-GB] Right, and from the London office, let me flag a few transatlantic differences you will hear straight away. In British documentation, we spell it authorisation, organisation, standardise, and behaviour, whilst our American colleagues use Z spellings and drop the U.

[OLIVER|en-GB] On the vocabulary side, Americans typically talk about the plant floor and employees going on vacation. In the United Kingdom, we more often say the shop floor, and we suspend remote tokens whilst staff are on holiday.

[OLIVER|en-GB] You will also hear us distinguish between a bespoke role matrix and an off-the-shelf template. Both regions say single sign-on, multi-factor authentication, and shared accounts, so do not invent regional differences where none exist.

[OLIVER|en-GB] Notice one subtle phrasing trap too. When an auditor in London asks whether you have got clean joiner-mover-leaver controls, they are really asking for hard evidence that deactivated staff cannot still log into the historian whilst sipping tea on holiday.

[NARRADOR|pt-BR] Atenção a um detalhe comum de portunglês: em português dizemos que o usuário está autenticado ou autorizado, mas muitos profissionais traduzem "fazer login" de forma literal e misturam substantivo com verbo.

[NARRADOR|pt-BR] Na escrita e na fala, o verbo se separa em duas palavras, e o substantivo pode ir junto ou com hífen.

[EMMA|en-US] In English, say "to log in" as a two-word verb, versus "a shared login" as a single-word noun.

[EMMA|en-US] Keep that distinction crisp, and remember break-glass accounts. Every plant needs an emergency local account in case the identity provider goes unreachable. Keep it locked in a digital vault, rotate its secret after every use, and trigger an immediate alert whenever it fires.

[EMMA|en-US] Here is how an architect states that cleanly to leadership.

[EMMA|en-US] We are keeping one vaulted break-glass account per cell for emergencies, with real-time alerting to the SOC the second anyone checks it out.

[EMMA|en-US] Also track standing privileges closely. Nobody in operations should sit permanently in domain admin or engineering root groups. Just-in-time elevation grants elevated rights for the exact maintenance window, then revokes them automatically when the ticket closes.

[OLIVER|en-GB] Quite right. Pairing periodic access recertification with automated leaver revocation ensures contractors and former staff never keep lingering remote credentials sitting dormant across sites.

[EMMA|en-US] Clean lifecycle, clean attribution, and zero orphaned rights waiting to be abused.

## Bloco 3 — Diálogo

[EMMA|en-US] Let's hear this play out in a real engineering call. Mark wants to keep shared operator logins on line three at the Midwest plant. Oliver joins from London to review audit risk before next quarter's assessment.

[MARK|en-US] Emma, I read the IAM proposal, and honestly, line three is going to push back hard. Our crews rotate every eight hours, and if everyone has to pull out a phone for MFA mid-shift, response times will tank.

[EMMA|en-US] Fair pushback, Mark. Nobody wants operators fumbling with phones when a conveyor jams. What if we separate engineering access from day-to-day operator switching?

[MARK|en-US] Go on. What does that actually look like during a changeover?

[EMMA|en-US] Operators tap their facility badge on the HMI reader for fast user switching, backed by a short local PIN. Individual attribution stays intact, changeover takes two seconds, and nobody touches a personal phone on the plant floor.

[OLIVER|en-GB] That sounds far more workable. From an audit standpoint, the current shared login is rather exposed. If a setpoint drifts out of tolerance, we have got zero non-repudiation and no way to prove who authorised the change.

[MARK|en-US] Point taken. Still, what about the legacy SCADA web portal and the new OEE dashboard? Are we forcing crews to juggle three different passwords?

[EMMA|en-US] No, that is where SSO earns its keep. We federate the legacy portal with SAML assertions from our central identity provider, and we wire the modern dashboard through OIDC so tokens stay short-lived and scoped.

[OLIVER|en-GB] Brilliant. And for the engineering workstations, I would insist on phishing-resistant MFA using hardware keys rather than push notifications. That neutralises prompt bombing and keeps the auditors very happy indeed.

[MARK|en-US] One last worry. If the WAN drops and we cannot reach Austin's identity provider, does my line freeze?

[EMMA|en-US] Never. Local authentication caches keep running for active operator badges, and each control cell keeps one break-glass account sealed inside our vault. Checking it out fires an alert straight to the SOC, and the password rotates automatically afterward.

[OLIVER|en-GB] Just ensure service accounts are swept up in the same phase. I saw a historian collector in EMEA running on a hard-coded credential a fortnight ago, and unpicking that during an incident was no picnic.

[MARK|en-US] Alright, you won me over. Let's pilot badge switching on line three next month and lock down those service accounts before we expand plant-wide.

[EMMA|en-US] Let's unpack four sharp moments from that call. First, Mark raised a legitimate operational objection with the phrase "response times will tank", and Emma validated it before reframing the design.

[EMMA|en-US] Second, notice how Emma chose precise protocol verbs: we "federate" the legacy portal with SAML, and we "wire" the modern dashboard through OIDC.

[EMMA|en-US] Third, listen to Oliver's understatement: "the current shared login is rather exposed." In London boardroom English, "rather exposed" signals a severe, high-priority audit defect.

[EMMA|en-US] Fourth, notice the cultural phrase "unpicking that during an incident was no picnic" and the British time marker "a fortnight ago", meaning two weeks ago.

[NARRADOR|pt-BR] Vale notar o quanto Emma não impôs a política de TI à força. Ela validou a dor real do chão de fábrica e ofereceu uma alternativa viável. Em reuniões globais, reconhecer a restrição operacional antes de defender o controle abre portas imediatamente.

[EMMA|en-US] Let's replay the key exchange between Mark, Emma, and Oliver at natural pace so those collocations stick.

[MARK|en-US] Emma, I read the IAM proposal, and honestly, line three is going to push back hard. Our crews rotate every eight hours, and if everyone has to pull out a phone for MFA mid-shift, response times will tank.

[EMMA|en-US] Operators tap their facility badge on the HMI reader for fast user switching, backed by a short local PIN. Individual attribution stays intact, changeover takes two seconds, and nobody touches a personal phone on the plant floor.

[OLIVER|en-GB] That sounds far more workable. From an audit standpoint, the current shared login is rather exposed. If a setpoint drifts out of tolerance, we have got zero non-repudiation and no way to prove who authorised the change.

## Bloco 4 — Treino ativo

[EMMA|en-US] Time for shadowing. Seven high-precision phrases from today's lesson. Listen slowly first, repeat in the pause, then repeat again at natural pace.

[EMMA|en-US] Phrase one. Calling out the real risk of shared accounts.

[EMMA|en-US] [LENTO] Shared credentials destroy attribution and non-repudiation during an incident.

[PAUSA 6s]

[EMMA|en-US] Shared credentials destroy attribution and non-repudiation during an incident.

[PAUSA 6s]

[EMMA|en-US] Phrase two. Distinguishing federation protocols cleanly.

[EMMA|en-US] [LENTO] SAML handles enterprise single sign-on, while OIDC layers identity on top of OAuth two.

[PAUSA 7s]

[EMMA|en-US] SAML handles enterprise single sign-on, while OIDC layers identity on top of OAuth two.

[PAUSA 7s]

[EMMA|en-US] Phrase three. Addressing MFA fatigue diplomatically.

[EMMA|en-US] [LENTO] We should prioritize phishing-resistant MFA such as hardware security keys to prevent prompt bombing.

[PAUSA 7s]

[EMMA|en-US] We should prioritize phishing-resistant MFA such as hardware security keys to prevent prompt bombing.

[PAUSA 7s]

[EMMA|en-US] Phrase four. Describing least privilege and account lifecycle.

[EMMA|en-US] [LENTO] Orphaned accounts are revoked within twenty-four hours of departure under our least-privilege policy.

[PAUSA 6s]

[EMMA|en-US] Orphaned accounts are revoked within twenty-four hours of departure under our least-privilege policy.

[PAUSA 6s]

[EMMA|en-US] Phrase five. Solving the plant-floor usability objection.

[EMMA|en-US] [LENTO] Operators tap their facility badge for fast user switching, keeping changeover under two seconds.

[PAUSA 6s]

[EMMA|en-US] Operators tap their facility badge for fast user switching, keeping changeover under two seconds.

[PAUSA 6s]

[EMMA|en-US] Phrase six. Framing emergency break-glass access.

[EMMA|en-US] [LENTO] Checking out the vaulted break-glass account fires an immediate alert to the SOC.

[PAUSA 6s]

[EMMA|en-US] Checking out the vaulted break-glass account fires an immediate alert to the SOC.

[PAUSA 6s]

[EMMA|en-US] Phrase seven. British audit perspective with Oliver.

[OLIVER|en-GB] [LENTO] From an audit standpoint, the current shared login leaves us with zero non-repudiation.

[PAUSA 6s]

[OLIVER|en-GB] From an audit standpoint, the current shared login leaves us with zero non-repudiation.

[PAUSA 6s]

[EMMA|en-US] Solid work. Run through any tongue-twister like non-repudiation one extra time if it felt stiff.

## Bloco 5 — Desafio rápido

[EMMA|en-US] Three quick scenarios. Answer out loud during the pause, then compare with our model response.

[EMMA|en-US] Challenge one. A colleague confuses OAuth two with OIDC on a design review. Clarify the difference in one crisp sentence.

[PAUSA 7s]

[EMMA|en-US] OAuth two handles delegated authorization through scoped tokens, while OIDC adds an identity verification layer on top of it.

[EMMA|en-US] Challenge two. A plant manager worries that requiring MFA on HMIs will slow down emergency responses. Propose a practical OT alternative.

[PAUSA 7s]

[EMMA|en-US] We can use badge-based fast user switching on HMIs and reserve hardware security keys for engineering workstations and remote access.

[EMMA|en-US] Challenge three. An external auditor asks how the plant operates if the corporate identity provider goes offline. Explain your fallback cleanly.

[PAUSA 7s]

[OLIVER|en-GB] Local authentication caches keep active crews running, and each cell holds one vaulted break-glass account that triggers an immediate SOC alert when accessed.

[EMMA|en-US] Quick recap. Eliminate shared logins to restore attribution and non-repudiation. Separate SAML for enterprise SSO, OAuth two for delegated authorization, and OIDC for modern identity. Deploy phishing-resistant MFA where practical, badge switching on the plant floor, and vaulted break-glass accounts for resilience.

[EMMA|en-US] In lesson forty-seven, we shift from identities to unpatchable assets: OT vulnerability management, compensating controls, and risk-based prioritization. See you there.

[MARK|en-US] Stay sharp, see you in the next one.

[OLIVER|en-GB] Cheers, catch you shortly.
