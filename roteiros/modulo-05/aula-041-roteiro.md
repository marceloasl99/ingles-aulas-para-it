# Aula 041 — Normativa ISA/IEC 62443: Zones, Conduits, Security Levels e requisitos de maturidade

## Bloco 1 — Conceito do dia

[EMMA|en-US] Welcome to lesson forty-one, and welcome to Module Five, dedicated to industrial cybersecurity, identity, and defense. Today we unpack the foundational global framework for securing operational technology: ISA IEC sixty-two four forty-three.

[EMMA|en-US] If you work on converged IT and OT teams, you will hear this standard referenced in architecture reviews, vendor RFPs, and executive audits. Knowing the concepts is half the battle; articulating them crisply in English is the other half.

[EMMA|en-US] At its core, ISA IEC sixty-two four forty-three treats industrial systems differently from corporate IT. Safety, reliability, and physical availability come first, so you cannot simply drop enterprise policies onto a factory floor and hope for the best.

[EMMA|en-US] The standard is organized into four groups. Part one covers general concepts. Part two covers policies, procedures, and security management systems for asset owners and service providers.

[EMMA|en-US] Part three focuses on system-level risk assessment and technical requirements. Part four addresses component suppliers and secure product development. That structure gives everyone a shared vocabulary, from the plant manager to the OEM engineer.

[NARRADOR|pt-BR] Um erro clássico de brasileiros nessa norma é misturar os conceitos de padrão voluntário e obrigação legal. Em inglês corporativo, diferenciar conformidade técnica de obrigação regulatória muda completamente o peso da sua recomendação em uma auditoria.

[EMMA|en-US] In practice, three building blocks dominate everyday conversations: zones, conduits, and security levels. Add maturity levels when you evaluate how repeatable your processes really are, and you have the vocabulary to lead any OT security review.

## Bloco 2 — Exemplos e contraste

[EMMA|en-US] Let's start with zones and conduits, defined in part three dash two. A zone is a logical or physical grouping of assets that share common security requirements, such as a safety instrumented system or a packaging line.

[EMMA|en-US] Listen to how naturally we frame this in an engineering meeting.

[EMMA|en-US] [LENTO] We should group these controllers into a separate zone because they share the same criticality and risk profile.

[EMMA|en-US] Once you define your zones, nothing should talk across them by accident. That brings us to conduits: the logical communication paths that connect zones and enforce security controls like inspection, authentication, and traffic filtering.

[EMMA|en-US] Remember that a conduit is not just a cable or a single VLAN. It represents the entire logical path and the policies protecting it.

[EMMA|en-US] Every conduit between the plant control zone and the industrial DMZ must restrict traffic strictly to whitelisted protocols and documented ports.

[EMMA|en-US] Next up are security levels, running from SL zero to SL four. SL zero means no specific requirement. SL one protects against casual or coincidental misuse, like an operator clicking the wrong button.

[EMMA|en-US] SL two defends against intentional attacks using simple means and low resources. SL three raises the bar to sophisticated attacks using moderate resources and ICS-specific skills.

[EMMA|en-US] SL four addresses state-level adversaries with extended resources and advanced persistent capabilities.

[EMMA|en-US] Crucially, the standard separates three flavors of security level. SL-T is your target level, derived from risk assessment. SL-C is capability, meaning what a vendor product can natively deliver. SL-A is achieved, reflecting how the system actually operates today.

[EMMA|en-US] Hear how a senior architect summarizes a gap between those three.

[EMMA|en-US] Although our risk assessment sets SL-T at three for this zone, the legacy controllers only offer SL-C one, so our SL-A depends heavily on compensating controls.

[EMMA|en-US] Those technical requirements map to seven foundational requirements: identification and authentication, use control, system integrity, data confidentiality, restricted data flow, timely response to events, and resource availability.

[OLIVER|en-GB] Right, and from a London advisory perspective, two wording distinctions matter enormously. First, whilst Americans talk about a security program and defense, we write programme and defence in our audit reports, and we favour conformance when referencing a technical standard.

[OLIVER|en-GB] Second, listen to how we frame maturity levels from part two dash four, which assess process repeatability from level one, initial, up to level four, improving.

[OLIVER|en-GB] On paper, the plant have got strong technical controls, yet their change governance still sits at maturity level two. Until procedures are consistently defined and measured across shifts, I am slightly hesitant to sign off on full conformance.

[EMMA|en-US] Notice Oliver's classic British understatement there: "I am slightly hesitant" means the gap is a serious blocker. Also catch the plural verb with a collective noun in "the plant have got", and his crisp phrasing "sign off on full conformance".

[EMMA|en-US] In Austin, I would frame that more directly.

[EMMA|en-US] Technically, the controls look solid, but our process maturity is stuck at level two. We need documented, repeatable procedures before we can prioritize certification.

[OLIVER|en-GB] Precisely. Another subtle pitfall concerns SL four targets. Sometimes a board asks for SL four everywhere, which is frankly quite ambitious given legacy plant budgets.

[OLIVER|en-GB] In the UK, I might say: aiming for SL four across every legacy line is a rather bold ask without significant capital investment. Let us focus on high-consequence zones first.

[EMMA|en-US] Translation for global calls: "rather bold ask" means unrealistic and expensive. And notice that core terms like zone, conduit, risk assessment, and security level are identical in both the US and the UK.

[NARRADOR|pt-BR] Fique atento ao verbo usado com a norma: quando alguém fala em atender a um padrão técnico voluntário, prefira falar em conformidade técnica. Reserva-se o termo de compliance regulatório para leis ou requisitos contratuais obrigatórios.

[EMMA|en-US] Before we jump into the dialogue, one quick reminder on numbers in fast speech. We say "sixty-two four forty-three", "part three dash two", and "SL three". Never pause awkwardly trying to read every single digit as a separate sentence.

## Bloco 3 — Diálogo

[EMMA|en-US] Let's step into a live architecture review. Mark is dialing in from the Midwest plant with a draft zone-and-conduit diagram. Oliver joins from London to review audit readiness before an external assessment.

[MARK|en-US] Thanks for making time, both. I finished grouping the packaging and blending lines into zones based on physical proximity, and I put one big conduit between the floor and the corporate network.

[EMMA|en-US] Hold on, Mark. Physical proximity is rarely the right boundary on its own. Under part three dash two, we want to group assets by shared risk and consequence, not just by which building they sit in.

[MARK|en-US] Fair point. The blending line feeds a pressurized reactor, whereas packaging is purely mechanical. So if blending goes down or gets tampered with, the safety impact is way higher.

[OLIVER|en-GB] Spot on, Mark. Putting both lines in the same zone forces you to either over-protect packaging at unnecessary cost, or leave blending dangerously exposed. I would split them straight away and isolate the safety instrumented system in its own zone.

[MARK|en-US] Makes sense. What about the target security level? Leadership floated SL four across the entire Midwest plant, just to be safe.

[EMMA|en-US] That sounds great in a slide deck, but SL four assumes state-level threats with custom exploits and massive budgets. Have we actually run a detailed risk assessment to justify SL-T four?

[OLIVER|en-GB] Quite. Aiming for SL four on every conveyor is a rather brave use of capital. In my view, SL-T two for packaging and SL-T three for the critical blending conduit is far more proportionate, whilst keeping the safety system strictly segregated.

[MARK|en-US] Okay, I can back that up with numbers. One snag, though: the blending PLCs are ten years old. Their native capability is barely SL-C one. How do we close that gap without ripping out the whole line?

[EMMA|en-US] That is exactly where compensating controls come in. If SL-C falls short of SL-T, we harden the surrounding conduit with protocol-aware firewalls, strict access control, and continuous monitoring so our SL-A still meets the risk threshold.

[OLIVER|en-GB] And do not forget part two dash four when we brief the OEM integrator. We ought to ask what maturity level they maintain for patch validation and configuration backups, because clever hardware alone will not cover weak procedures.

[MARK|en-US] Good catch. I will redraw the conduit diagram tonight, separate blending from packaging, and draft the compensating control matrix before we circle back next week.

[OLIVER|en-GB] Brilliant. Drop the updated pack over before Thursday if you can, and I will review the conformance wording straight away.

[EMMA|en-US] Great call. Now let's dissect four sharp moves from that dialogue.

[EMMA|en-US] First, notice how we pushed back on physical grouping without attacking Mark's work: "physical proximity is rarely the right boundary on its own". Framing around risk instead of blame keeps engineers aligned.

[EMMA|en-US] Second, look at the crisp distinction between SL-T, SL-C, and SL-A. Mark instantly understood why legacy hardware did not require a full rip-and-replace: compensating controls bridge the gap between native capability and achieved posture.

[EMMA|en-US] Third, catch Oliver's executive vocabulary: "spot on", "proportionate", "segregated", "updated pack", and "straight away". And notice his polite pushback: "a rather brave use of capital" politely kills an unrealistic SL four mandate.

[EMMA|en-US] Fourth, hear the difference between a product requirement and a maturity check. Asking the integrator about maturity levels shifts the conversation from shiny features to repeatable operational discipline.

[NARRADOR|pt-BR] Repare também no ritmo da resposta americana quando Emma diz que algo soa ótimo em apresentação, mas não se sustenta sem avaliação de risco. Essa forma educada e direta de cortar exageros funciona muito melhor do que dizer apenas que a ideia está errada.

[EMMA|en-US] Let's replay that pivotal exchange about bridging the gap on legacy PLCs so the phrasing locks in.

[MARK|en-US] One snag, though: the blending PLCs are ten years old. Their native capability is barely SL-C one. How do we close that gap without ripping out the whole line?

[EMMA|en-US] That is exactly where compensating controls come in. If SL-C falls short of SL-T, we harden the surrounding conduit with protocol-aware firewalls, strict access control, and continuous monitoring so our SL-A still meets the risk threshold.

[OLIVER|en-GB] And do not forget part two dash four when we brief the OEM integrator. We ought to ask what maturity level they maintain for patch validation and configuration backups, because clever hardware alone will not cover weak procedures.

## Bloco 4 — Treino ativo

[EMMA|en-US] Time to shadow. Eight executive-grade sentences built straight around ISA IEC sixty-two four forty-three. Repeat out loud in every pause, focusing on confident rhythm and clear acronyms.

[EMMA|en-US] Phrase one. Defining zones by risk, not location.

[EMMA|en-US] [LENTO] We should group these controllers into a separate zone based on shared risk and consequence.

[PAUSA 6s]

[EMMA|en-US] We should group these controllers into a separate zone based on shared risk and consequence.

[PAUSA 6s]

[EMMA|en-US] Phrase two. Describing strict conduit controls.

[EMMA|en-US] [LENTO] Every conduit crossing into the control zone must enforce protocol-aware filtering and least privilege.

[PAUSA 6s]

[EMMA|en-US] Every conduit crossing into the control zone must enforce protocol-aware filtering and least privilege.

[PAUSA 6s]

[EMMA|en-US] Phrase three. Explaining the SL-T, SL-C, and SL-A gap.

[EMMA|en-US] [LENTO] When native capability falls short of target, compensating controls bridge the gap to achieved security.

[PAUSA 6s]

[EMMA|en-US] When native capability falls short of target, compensating controls bridge the gap to achieved security.

[PAUSA 6s]

[EMMA|en-US] Phrase four. Pushing back on blanket SL four mandates.

[EMMA|en-US] [LENTO] Have we run a formal risk assessment to justify SL-T four across non-critical lines?

[PAUSA 6s]

[EMMA|en-US] Have we run a formal risk assessment to justify SL-T four across non-critical lines?

[PAUSA 6s]

[EMMA|en-US] Phrase five. Highlighting legacy constraints cleanly.

[EMMA|en-US] [LENTO] Ripping out legacy controllers is not viable, so we are hardening the surrounding conduit instead.

[PAUSA 6s]

[EMMA|en-US] Ripping out legacy controllers is not viable, so we are hardening the surrounding conduit instead.

[PAUSA 6s]

[EMMA|en-US] Phrase six. Addressing process maturity with an OEM.

[EMMA|en-US] [LENTO] We need to verify the integrator's maturity level for patch validation and configuration backups.

[PAUSA 6s]

[EMMA|en-US] We need to verify the integrator's maturity level for patch validation and configuration backups.

[PAUSA 6s]

[EMMA|en-US] Phrase seven. Summarizing audit readiness.

[EMMA|en-US] [LENTO] Technically the controls are solid, yet repeatable cross-shift procedures remain our biggest maturity gap.

[PAUSA 6s]

[EMMA|en-US] Technically the controls are solid, yet repeatable cross-shift procedures remain our biggest maturity gap.

[PAUSA 6s]

[EMMA|en-US] Phrase eight. British advisory phrasing from Oliver.

[OLIVER|en-GB] [LENTO] Aiming for SL four on every legacy line is rather disproportionate to actual risk.

[PAUSA 6s]

[OLIVER|en-GB] Aiming for SL four on every legacy line is rather disproportionate to actual risk.

[PAUSA 6s]

[EMMA|en-US] Solid job. If any acronym felt clumsy, hit rewind twenty seconds and run it once more until SL-T, SL-C, and SL-A roll off the tongue naturally.

## Bloco 5 — Desafio rápido

[EMMA|en-US] Three quick scenarios. Speak your answer out loud during the pause, then compare with our model response.

[EMMA|en-US] Challenge one. A colleague proposes putting the safety system and the packaging line into the same zone because they sit in the same building. Push back diplomatically in one or two sentences.

[PAUSA 7s]

[EMMA|en-US] Physical proximity is not the right boundary here. Under part three dash two, we should group assets by shared risk and consequence, so the safety system belongs in its own isolated zone.

[EMMA|en-US] Challenge two. A legacy PLC only supports SL-C one, but your target is SL-T three. Explain briefly how you meet SL-A without replacing the hardware.

[PAUSA 7s]

[EMMA|en-US] We cannot hit SL-T three natively on that PLC, so we apply compensating controls around the conduit, including protocol inspection, strict access limits, and continuous monitoring to reach our achieved target.

[EMMA|en-US] Challenge three. In a British-led review, someone asks whether a plant is compliant with the standard when it actually has immature procedures. Answer concisely using conformance and maturity language.

[PAUSA 7s]

[OLIVER|en-GB] The technical controls are largely sorted, yet full conformance requires documented process maturity across shifts, not just isolated hardware hardening.

[EMMA|en-US] Quick recap. ISA IEC sixty-two four forty-three organizes OT security around risk-based zones, policy-enforced conduits, target versus capability versus achieved security levels, and repeatable process maturity.

[EMMA|en-US] Use compensating controls when legacy gear lags behind, and push back on blanket SL four mandates with clear risk data.

[EMMA|en-US] Next up in lesson forty-two, we move from diagrams on paper to real plant-floor visibility: defense in depth and OT asset inventory, discovering what is actually connected without knocking over production. See you there.

[MARK|en-US] Stay safe out on the floor, see you next lesson.

[OLIVER|en-GB] Cheers, catch you shortly.
