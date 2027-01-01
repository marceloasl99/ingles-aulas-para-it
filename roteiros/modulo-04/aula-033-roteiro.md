# Aula 033 — Firewalls na fronteira TI/OT: políticas, ACLs, NAT, regras least-privilege e mudanças sem janela de parada

## Bloco 1 — Conceito do dia

[EMMA|en-US] Welcome to lesson thirty-three. We have covered routing at the WAN edge and switching on the floor. Today we stand at the most politically sensitive box in industrial networking: the firewall on the IT OT boundary.

[EMMA|en-US] Whenever IT security and plant operations collide, they usually collide over a firewall rule. Someone asks for an urgent exception, someone else demands least privilege, and nobody wants to risk a line stoppage.

[EMMA|en-US] That makes precise English essential. You need to separate stateless ACLs from stateful firewall policies, explain NAT clearly without causing confusion during troubleshooting, and justify hitless changes when a maintenance window is not available.

[EMMA|en-US] Remember three core principles before diving into examples. First, stateful firewalls track session tables and automatically permit return traffic for initiated flows. Stateless ACLs check each packet independently in both directions.

[EMMA|en-US] Second, explicit allow beats broad trust. Rules are evaluated top down on first match, ending in an implicit deny all. Shadowed rules and stale entries accumulate quietly unless teams audit hit counters regularly.

[EMMA|en-US] Third, NAT is a sharp tool. It solves overlapping RFC nineteen eighteen subnets between sites, yet overusing NAT hides the real source IP address from monitoring tools and complicates incident response on the plant side.

[NARRADOR|pt-BR] Em reuniões de segurança industrial, um erro frequente é dizer apenas abrir a porta ou liberar o acesso, sem especificar origem, destino, protocolo e se existe tradução de endereço.

[NARRADOR|pt-BR] Isso soa impreciso e quase sempre gera retrabalho com a equipe de auditoria e com o pessoal da planta.

## Bloco 2 — Exemplos e contraste

[EMMA|en-US] Start with least-privilege rule wording. Never say "just open that subnet to the server". Frame the exact tuple: source, destination, protocol, port, direction, and business owner.

[EMMA|en-US] [LENTO] We should scope the rule to the exact jump host IP, the target historian address, and TCP port fourteen thirty-three only.

[EMMA|en-US] At natural speed:

[EMMA|en-US] We should scope the rule to the exact jump host IP, the target historian address, and TCP port fourteen thirty-three only.

[EMMA|en-US] Hear how "scope the rule" sounds infinitely sharper than "make the rule smaller". Now add rule hygiene and audit language.

[EMMA|en-US] Three legacy allow rules sit above the explicit deny, yet zero hits have logged in ninety days. They look like prime candidates for removal during cleanup.

[EMMA|en-US] Also know the phrase "shadowed rule". A broad rule placed higher up in the policy table catches traffic first, leaving a tighter rule below it completely unreachable and ineffective.

[EMMA|en-US] Now contrast stateless ACLs with stateful inspection.

[EMMA|en-US] An interface ACL on the core switch is stateless and fast for coarse blocking, whereas the boundary firewall enforces stateful session tracking and application-level logging across security zones.

[EMMA|en-US] Notice the word "coarse". Coarse filtering handles broad subnet blocks in hardware; granular inspection handles exact identities and protocols at the zone boundary.

[EMMA|en-US] Now let's talk NAT: source NAT, destination NAT, and port address translation. Here is how you explain an overlapping subnet fix cleanly after a plant acquisition.

[EMMA|en-US] Both acquired plants use the same ten dot ten dot zero dot zero slash sixteen range, so we apply bidirectional NAT at the boundary until we renumber the legacy site.

[EMMA|en-US] And here is the warning every security architect repeats when OT teams request NAT everywhere.

[EMMA|en-US] Avoid unnecessary source NAT inside the plant boundary because masking original IP addresses blinds our passive sensors and slows down root cause analysis during an incident.

[EMMA|en-US] Finally, talk about changes without a maintenance window, often called hitless changes. The winning formula is staged validation, logging before blocking, and automatic rollback timers.

[EMMA|en-US] Push the policy in monitor mode first so we validate real traffic hits, then enforce it with commit-confirm enabled so the firewall reverts automatically if we lose management reachability.

[EMMA|en-US] Let's pull in Oliver from London for the British perspective on firewall reviews and defensive security vocabulary.

[OLIVER|en-GB] Hello again. Firewalls, ACLs, NAT, least privilege, and stateful inspection are universal terms across both London and Austin. No regional trap there.

[OLIVER|en-GB] Notice two subtle written differences, though: in the UK we write "defence in depth" with a C, and "unauthorised" with an S. Also, when pushing back on an overly broad firewall request, British teams lean on firm politeness.

[OLIVER|en-GB] Listen carefully to how I reject an any-any rule request from an impatient vendor.

[OLIVER|en-GB] I appreciate the vendor is under pressure to finish commissioning, though granting an any-any rule across the IT OT boundary is not something we are comfortable signing off on. Could we start with packet logging and narrow it to the specific ports they actually require?

[EMMA|en-US] Listen to how calm and immovable that sentence is. In Austin, I might trim the cushion slightly:

[EMMA|en-US] We cannot approve an any-any rule on the IT OT boundary. Let's run it in logging mode first and scope the rule down to the exact ports required.

[OLIVER|en-GB] Same line in the sand, different upholstery. Notice also in the UK we sometimes say "firewall estate" to mean the full fleet of managed firewalls across sites, whereas American peers typically say "firewall fleet" or "firewall footprint".

[NARRADOR|pt-BR] Quando um engenheiro britânico diz que não se sente confortável em aprovar uma exceção, entenda como uma recusa firme, não como dúvida pessoal. A polidez preserva o relacionamento com fornecedores e gerentes de fábrica, mas o limite técnico continua inegociável.

## Bloco 3 — Diálogo

[EMMA|en-US] Let's jump into a high-stakes boundary firewall call. A contractor needs telemetry from the Midwest plant historian to reach a corporate analytics platform, and production refuses a daytime shutdown window.

[MARK|en-US] Emma, Oliver, the vendor engineer is pushing hard for a rule allowing the entire corporate analytics subnet straight into the plant historian range before five PM. They want any port open temporarily while they test.

[EMMA|en-US] Hard no on both counts. No direct route from enterprise IT straight into the historian, and no temporary any-any rules that somehow turn permanent for three years.

[OLIVER|en-GB] Quite right. Temporary exceptions have an unfortunate habit of becoming architecture. What is the exact data flow they are after, and does it actually need to traverse straight past the boundary without a broker?

[MARK|en-US] It is read-only SQL queries, just pulling hourly batch totals. There is a read-only replica sitting inside the Industrial DMZ that nobody bothered configuring for them yet.

[EMMA|en-US] Perfect. Scope the least-privilege rule from the analytics collector IP to the DMZ replica only, over TCP port fourteen thirty-three. No direct touch on the control network.

[MARK|en-US] One wrinkle. The analytics platform runs inside a newly acquired cloud VPC whose routing table already uses our industrial DMZ subnet range.

[OLIVER|en-GB] Ah, overlapping RFC nineteen eighteen space. Classic. We can deploy destination NAT at the perimeter firewall so the replica answers on a clean translated address, whilst keeping source NAT turned off internally so our passive monitoring still sees the genuine collector IP.

[EMMA|en-US] Smart compromise. Mark, what about change execution? Production will not grant a downtime window this week.

[MARK|en-US] The firewall pair is running active passive HA with stateful session sync. Pushing a new additive allow rule is completely hitless and will not interrupt active PLC or historian connections.

[EMMA|en-US] Good, double-check rule placement so an existing deny rule does not shadow it, verify the policy validates cleanly in staging, and enable logging on session end so we catch unexpected retries.

[OLIVER|en-GB] And do set an expiry date on the ticket, or review the hit counters in a fortnight. If zero sessions match or the test wraps up, we should pull the rule straight back out before it becomes clutter across the firewall estate.

[MARK|en-US] Got it. Additive rule with commit-confirm, no any-any shortcut, clean DNAT on the overlap, and a two-week review reminder. I will test the failover sync check before promoting the change.

[EMMA|en-US] Let's break down four high-value moments from that exchange. First, Oliver's dry classic: "Temporary exceptions have an unfortunate habit of becoming architecture." Remember that line for your next security review.

[EMMA|en-US] Second, notice "additive rule" and "completely hitless". That tells operations leadership the new rule adds narrow access without tearing down active TCP state tables.

[EMMA|en-US] Third, hear "logging on session end". On industrial firewalls, logging every single packet can flood storage, whereas logging session start or session end gives visibility without choking the appliance.

[EMMA|en-US] Fourth, Mark cited "active passive HA with stateful session sync". That demonstrates deep operational maturity: if a node fails over mid-change, established connections survive cleanly.

[NARRADOR|pt-BR] Repare também no termo britânico usado por Oliver para prazo de duas semanas. Em reuniões europeias você vai ouvir essa expressão o tempo inteiro no lugar de duas semanas. Guardar esse vocabulário evita confusão quando clientes de Londres cobram datas de revisão.

[EMMA|en-US] Replay Oliver's crisp line about overlapping space and NAT so your ear catches the exact flow.

[OLIVER|en-GB] Ah, overlapping RFC nineteen eighteen space. Classic. We can deploy destination NAT at the perimeter firewall so the replica answers on a clean translated address, whilst keeping source NAT turned off internally so our passive monitoring still sees the genuine collector IP.

## Bloco 4 — Treino ativo

[EMMA|en-US] Eight firewall and policy sentences for shadowing. Repeat out loud in each pause to lock in precision and confident pacing.

[EMMA|en-US] Phrase one. Defining exact least-privilege scope.

[EMMA|en-US] [LENTO] Scope the rule to the exact jump host IP, the target historian address, and TCP port fourteen thirty-three only.

[PAUSA 6s]

[EMMA|en-US] Scope the rule to the exact jump host IP, the target historian address, and TCP port fourteen thirty-three only.

[PAUSA 6s]

[EMMA|en-US] Phrase two. Identifying stale rules.

[EMMA|en-US] [LENTO] Three legacy allow rules show zero hits in ninety days and look like prime candidates for removal.

[PAUSA 6s]

[EMMA|en-US] Three legacy allow rules show zero hits in ninety days and look like prime candidates for removal.

[PAUSA 6s]

[EMMA|en-US] Phrase three. Stateless versus stateful contrast.

[EMMA|en-US] [LENTO] An interface ACL is stateless, whereas the boundary firewall enforces stateful session tracking across zones.

[PAUSA 6s]

[EMMA|en-US] An interface ACL is stateless, whereas the boundary firewall enforces stateful session tracking across zones.

[PAUSA 6s]

[EMMA|en-US] Phrase four. Avoiding unnecessary internal NAT.

[EMMA|en-US] [LENTO] Avoid unnecessary source NAT inside the plant because masking original IPs blinds passive monitoring sensors.

[PAUSA 6s]

[EMMA|en-US] Avoid unnecessary source NAT inside the plant because masking original IPs blinds passive monitoring sensors.

[PAUSA 6s]

[EMMA|en-US] Phrase five. Staged hitless rollouts.

[EMMA|en-US] [LENTO] Push the policy in monitor mode first, then enforce it with commit-confirm enabled for automatic rollback.

[PAUSA 6s]

[EMMA|en-US] Push the policy in monitor mode first, then enforce it with commit-confirm enabled for automatic rollback.

[PAUSA 6s]

[EMMA|en-US] Phrase six. Memorable rule governance warning.

[OLIVER|en-GB] [LENTO] Temporary exceptions have an unfortunate habit of becoming permanent architecture.

[PAUSA 5s]

[OLIVER|en-GB] Temporary exceptions have an unfortunate habit of becoming permanent architecture.

[PAUSA 5s]

[EMMA|en-US] Phrase seven. Hitless active-passive change assurance.

[EMMA|en-US] [LENTO] Pushing an additive allow rule on an active passive pair with session sync is completely hitless.

[PAUSA 6s]

[EMMA|en-US] Pushing an additive allow rule on an active passive pair with session sync is completely hitless.

[PAUSA 6s]

[EMMA|en-US] Phrase eight. Diplomatic British refusal.

[OLIVER|en-GB] [LENTO] Granting an any-any rule across the IT OT boundary is not something we are comfortable signing off on.

[PAUSA 6s]

[OLIVER|en-GB] Granting an any-any rule across the IT OT boundary is not something we are comfortable signing off on.

[PAUSA 6s]

[EMMA|en-US] Great rhythm. Phrases like "scope the rule", "stateful session tracking", and "commit-confirm" instantly signal senior security judgment.

## Bloco 5 — Desafio rápido

[EMMA|en-US] Three quick scenarios from the firewall desk. Respond out loud in the pause, then listen to the model answer.

[EMMA|en-US] Challenge one. A vendor asks for a temporary any-any rule from corporate IT into the plant network. Push back firmly yet professionally, and suggest a least-privilege alternative.

[PAUSA 7s]

[EMMA|en-US] We cannot approve an any-any rule across the IT OT boundary; please send the exact source, destination, and ports so we can scope a least-privilege rule.

[EMMA|en-US] Challenge two. Explain why you do not want to enable source NAT on internal OT traffic if your team relies on passive IDS sensors.

[PAUSA 7s]

[EMMA|en-US] Source NAT masks the genuine source IP address, which blinds passive sensors and slows down root cause analysis during an incident.

[EMMA|en-US] Challenge three. Reassure a plant manager that adding a narrow allow rule without a shutdown window will be safe and reversible.

[PAUSA 7s]

[OLIVER|en-GB] This additive rule on our active passive pair is completely hitless, and we have commit-confirm enabled so it rolls back automatically if anything unexpected occurs.

[EMMA|en-US] Quick recap. Distinguish stateful policies from stateless ACLs, specify exact least-privilege tuples, use NAT deliberately without blinding internal visibility, and execute hitless changes with monitor mode, session sync, and rollback timers.

[EMMA|en-US] In lesson thirty-four, we zoom out from the single firewall to the full architecture blueprint: the Purdue Model, microsegmentation, defending Levels zero through five, and protecting the Industrial DMZ. See you there.

[MARK|en-US] Catch you in the next lesson.

[OLIVER|en-GB] Cheers, speak shortly.
