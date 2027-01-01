# Aula 008 — Falando siglas, endereços IP, versões, portas, métricas e números complexos em alta velocidade

## Bloco 1 — Conceito do dia

[EMMA|en-US] Welcome to lesson eight. You can nail connected speech, stress, and vowels, and still stumble hard the moment an engineer asks you to read an IP range, a firewall port, or a quarterly uptime metric out loud.

[EMMA|en-US] Today we master the operational voice: speaking acronyms, IP addresses, software versions, network ports, SLAs, and complex business numbers smoothly at real meeting speed.

[EMMA|en-US] Nothing drains confidence on a live incident bridge faster than translating numbers syllable by syllable from Portuguese. When native engineers read technical figures, they rely on strict rhythm, smart digit grouping, and automatic stress patterns.

[EMMA|en-US] Today covers four core pillars. First, knowing which acronyms are spelled letter by letter and which are pronounced as actual words.

[EMMA|en-US] Second, chunking IP addresses, subnets, ports, and software versions so listeners can type them accurately without asking you to repeat yourself.

[EMMA|en-US] Third, delivering latency, throughput, uptime, percentages, and years cleanly. Fourth, spotting the subtle transatlantic differences with Oliver, especially around zero, decimals, dates, and the word "and" inside large numbers.

[NARRADOR|pt-BR] E atenção à armadilha mais clássica de brasileiros: ler endereço de rede ou porta como se fosse um número de telefone interminável, ou falar ponto e barra no ritmo errado. Em inglês, o segredo é agrupar os dígitos em blocos curtos e previsíveis.

[EMMA|en-US] Let us jump straight into the patterns you actually say during troubleshooting bridges, architecture reviews, and executive readouts.

## Bloco 2 — Exemplos e contraste

[EMMA|en-US] Start with acronyms. Some are always spelled letter by letter, with stress falling cleanly on the very last letter: BGP, OSPF, TLS, DNS, SSH, MFA, VPN, SLA, SLO, MTTR, KPI, ROI, RFC, ADR, and CVE.

[EMMA|en-US] Notice that final-letter beat. You do not give every letter equal robotic weight. You glide through the first letters and land gently on the last one.

[EMMA|en-US] [LENTO] We rotated the TLS key, enforced MFA on the VPN, and logged the CVE inside the RFC.

[EMMA|en-US] Other acronyms are pronounced like normal words: SCADA, VLAN, SaaS, PaaS, IaaS, JSON, YAML, ASCII, BIOS, and GUI, which sounds like "gooey". And NGINX is pronounced "engine X".

[EMMA|en-US] A few sit right in the middle and accept two pronunciations globally. SQL can be "sequel" or letter by letter. SIEM can sound like "seem" or "sim". IAM is usually spelled out letter by letter, though some teams say it casually.

[EMMA|en-US] Hear them smoothly at work speed:

[EMMA|en-US] Our SCADA mirror pushes JSON alerts into the SIEM, while the NGINX proxy sits on VLAN twenty and talks to the SQL cluster.

[EMMA|en-US] Next up: IP addresses, subnet masks, and ports. Never read an octet digit by digit when a crisp pair or hundred sounds cleaner, and always mark separators with "dot" and "slash".

[EMMA|en-US] [LENTO] Ten dot twenty dot thirty dot forty slash twenty-four. One ninety-two dot one sixty-eight dot one dot ten.

[EMMA|en-US] Now listen to IP version four, IP version six, and common ports at real bridge speed. Notice how engineers pair four-digit ports and pronounce port four forty-three instead of "four hundred forty-three".

[EMMA|en-US] Please allow outbound traffic from one seventy-two dot sixteen dot zero dot zero slash sixteen on port four forty-three, and keep port twenty-two locked down to the bastion host.

[EMMA|en-US] For a four-digit port like RDP, you will hear "thirty-three eighty-nine" or single digits "three three eight nine" when someone wants zero ambiguity. On noisy audio, single digits always beat clever shortcuts.

[EMMA|en-US] Software versions use "point" instead of "dot" in English. Never translate the Portuguese comma decimal into English either; decimals and version segments always stay clear.

[EMMA|en-US] We upgraded the controller from version two point eleven point four to version three point zero point one, and rolled out firmware build four point twelve on Friday.

[EMMA|en-US] Now look at reliability metrics, throughput, and percentages. Say "percent" after the number, never before, and pronounce decimal digits individually after "point".

[EMMA|en-US] Listen: ninety-nine point nine nine percent is four nines. Ninety-nine point nine nine five is never read as "ninety-nine point nine hundred ninety-five". Always go digit by digit after the decimal point.

[EMMA|en-US] We hit ninety-nine point nine five percent uptime, two point four gigabits per second throughput, and sub-twelve-millisecond latency across the core link.

[EMMA|en-US] For years, split four-digit years naturally: "twenty twenty-six" or "two thousand twenty-six". For large amounts, note how "fourteen hundred" works neatly for round hundreds like one thousand four hundred.

[OLIVER|en-GB] Right, and from London there are four crisp transatlantic splits to watch whenever numbers fly past on a call.

[OLIVER|en-GB] First, zero. In America you nearly always hear "zero", or "oh" inside codes and phone numbers. In Britain, we also say "nought" for decimals and standalone zeroes, so zero point five becomes "nought point five".

[OLIVER|en-GB] Second, the word "and" inside hundreds and years. In British English we consistently say "one hundred and forty milliseconds" and "two thousand and twenty-six", whereas Americans often drop "and".

[EMMA|en-US] Spot on. In Austin I typically say "one hundred forty milliseconds" and "twenty twenty-six", or "two thousand twenty-six".

[OLIVER|en-GB] Third, dates. If someone in London says "the fourth of August" or writes day first, do not mix it up with American month-first order. Say the month name aloud in global calls to eliminate every chance of confusion.

[OLIVER|en-GB] Fourth, good news on "billion": in modern British finance and tech, one billion means the exact same thousand million as in America. No historical confusion left there.

[NARRADOR|pt-BR] Dica de ouro para reuniões com o mundo inteiro: mesmo dominando números rápidos, nunca leia uma data apenas com algarismos de mês e dia. Falar o nome do mês por extenso evita erros caros de janela de manutenção entre Brasil, Estados Unidos e Londres.

[EMMA|en-US] One more pro tip on decimals and currency. In the States we say "zero point zero five percent" or simply "point zero five percent", and quote budgets in dollars. Oliver will quote European figures in pounds or euros.

## Bloco 3 — Diálogo

[EMMA|en-US] Let us listen to a high-speed incident triage call. Mark is reading firewall rules and firmware versions from the Midwest plant, while Oliver checks European SLA metrics from London. Notice how effortlessly every acronym, IP, port, and metric lands.

[MARK|en-US] Emma, I am looking at the conduit between the DMZ and the historian on VLAN forty. Traffic from ten dot twenty-four dot ten dot zero slash twenty-four is timing out on port four forty-three.

[EMMA|en-US] Hang on, is that after we bumped the proxy to version three point twelve point one, or on the old build?

[MARK|en-US] On the new build, version three point twelve point one. Interestingly, SSH on port twenty-two still reaches the jump host at one ninety-two dot one sixty-eight dot fifty dot twelve, so routing looks fine.

[OLIVER|en-GB] Jumping in with the London numbers. Since oh eight hundred UTC, our SLA dipped from ninety-nine point nine nine percent to ninety-nine point eight seven percent. Latency jumped from eighteen milliseconds to one hundred and forty-two milliseconds.

[EMMA|en-US] Ouch, that is a sharp hit. What about the failover tunnel on port thirty-three eighty-nine and the SIEM feed?

[MARK|en-US] Port three three eight nine is blocked by design on that zone, and the SIEM is still receiving JSON events over TLS one point three. Peak throughput dropped from two point four gigabits per second to roughly point six.

[OLIVER|en-GB] Wait a second. Let us check the latest CVE note for that proxy version.

[OLIVER|en-GB] If the memory patch requires an upgrade to version three point twelve point two, we can slot it in on the twelfth of November, two thousand and twenty-six, well before the Q four audit.

[EMMA|en-US] Good catch. Let us pull the RFC together today, run a quick packet capture on one seventy-two dot sixteen dot zero dot zero slash sixteen, and cap our downtime target under nought, sorry, zero point zero five percent for the year.

[MARK|en-US] Sounds solid. I will share the baseline MTTR of twenty-two minutes and our KPI snapshot in Slack, and confirm the SQL cluster replica stayed green.

[OLIVER|en-GB] Brilliant. I will send the updated SLA brief across straight after this call, showing all costs in pounds as well as dollars so finance can sign off. Talk shortly.

[EMMA|en-US] Let us dissect five precision details from that call. First, hear how cleanly Mark paired acronyms with final-letter stress: DMZ, SSH, TLS, MTTR, and KPI, alongside word-style VLAN and SIEM. Zero awkward pauses before any acronym.

[EMMA|en-US] Second, notice how Mark read IP addresses and ports: "ten dot twenty-four dot ten dot zero slash twenty-four", "port four forty-three", and then switched deliberately to single digits "three three eight nine" for clarity over a busy call.

[EMMA|en-US] Third, hear "version three point twelve point one" and "TLS one point three". Notice "point" for every version and metric, while "dot" stays strictly for IP addresses and hostnames.

[EMMA|en-US] Fourth, catch Oliver's British number markers: "one hundred and forty-two milliseconds", "the twelfth of November, two thousand and twenty-six", and "pounds".

[EMMA|en-US] Fifth, hear how smoothly I caught myself and smiled past "nought" versus "zero", and how Mark said "point six" for zero point six gigabits per second. That is effortless real-world engineering English.

[NARRADOR|pt-BR] Repare como ninguém interrompeu para soletrar tudo do zero porque cada número saiu no ritmo certo: bloco curto para endereço de rede, par natural para porta conhecida, dígito por dígito depois da vírgula decimal e nome do mês por extenso.

[EMMA|en-US] Let us replay Mark and Oliver's densest lines so your ear locks onto that fast, clean delivery.

[MARK|en-US] Traffic from ten dot twenty-four dot ten dot zero slash twenty-four is timing out on port four forty-three. On the new build, version three point twelve point one.

[OLIVER|en-GB] Since oh eight hundred UTC, our SLA dipped from ninety-nine point nine nine percent to ninety-nine point eight seven percent. Latency jumped from eighteen milliseconds to one hundred and forty-two milliseconds.

## Bloco 4 — Treino ativo

[EMMA|en-US] Time to shadow. Eight high-density technical lines packed with acronyms, IPs, ports, versions, and metrics. First slow so your tongue maps the rhythm, then at live bridge speed.

[EMMA|en-US] Phrase one. Acronyms with final-letter stress.

[EMMA|en-US] [LENTO] We rotated the TLS key, enforced MFA, and logged the CVE inside the RFC.

[PAUSA 6s]

[EMMA|en-US] We rotated the TLS key, enforced MFA, and logged the CVE inside the RFC.

[PAUSA 6s]

[EMMA|en-US] Phrase two. Word-like acronyms and mixed tech names.

[EMMA|en-US] [LENTO] The SCADA mirror pushes JSON alerts into the SIEM on VLAN twenty.

[PAUSA 6s]

[EMMA|en-US] The SCADA mirror pushes JSON alerts into the SIEM on VLAN twenty.

[PAUSA 6s]

[EMMA|en-US] Phrase three. IP range and CIDR block with "dot" and "slash".

[EMMA|en-US] [LENTO] Allow traffic from ten dot twenty dot thirty dot zero slash twenty-four.

[PAUSA 6s]

[EMMA|en-US] Allow traffic from ten dot twenty dot thirty dot zero slash twenty-four.

[PAUSA 6s]

[EMMA|en-US] Phrase four. Classic network ports paired naturally.

[EMMA|en-US] [LENTO] Keep port four forty-three open and lock port twenty-two to the bastion host.

[PAUSA 6s]

[EMMA|en-US] Keep port four forty-three open and lock port twenty-two to the bastion host.

[PAUSA 6s]

[EMMA|en-US] Phrase five. Software versions using "point".

[EMMA|en-US] [LENTO] We upgraded the proxy from version two point eleven point four to three point zero point one.

[PAUSA 7s]

[EMMA|en-US] We upgraded the proxy from version two point eleven point four to three point zero point one.

[PAUSA 7s]

[EMMA|en-US] Phrase six. Decimal-by-decimal uptime percentage.

[EMMA|en-US] [LENTO] Our SLA dipped from ninety-nine point nine nine percent to ninety-nine point eight seven percent.

[PAUSA 7s]

[EMMA|en-US] Our SLA dipped from ninety-nine point nine nine percent to ninety-nine point eight seven percent.

[PAUSA 7s]

[EMMA|en-US] Phrase seven. Throughput and latency metrics.

[EMMA|en-US] [LENTO] Throughput held at two point four gigabits per second with twelve-millisecond latency.

[PAUSA 6s]

[EMMA|en-US] Throughput held at two point four gigabits per second with twelve-millisecond latency.

[PAUSA 6s]

[EMMA|en-US] Phrase eight. British zero, "and", and date order with Oliver.

[OLIVER|en-GB] [LENTO] Latency reached one hundred and forty milliseconds, with nought point five percent packet loss.

[PAUSA 7s]

[OLIVER|en-GB] Latency reached one hundred and forty milliseconds, with nought point five percent packet loss.

[PAUSA 7s]

[EMMA|en-US] Outstanding. Numbers lose all intimidation once you hear them as rhythmic chunks rather than strings of individual digits.

## Bloco 5 — Desafio rápido

[EMMA|en-US] Three rapid-fire bridge challenges. Speak the entire line out loud in the pause without rushing or dropping a separator, then compare with our model answer.

[EMMA|en-US] Challenge one. Report that the subnet one ninety-two dot one sixty-eight dot fifty dot zero slash twenty-four is blocked on port four forty-three.

[PAUSA 7s]

[EMMA|en-US] Traffic from one ninety-two dot one sixty-eight dot fifty dot zero slash twenty-four is currently blocked on port four forty-three.

[EMMA|en-US] Challenge two. Announce an upgrade to firmware version three point twelve point two and say your uptime target is ninety-nine point nine five percent.

[PAUSA 7s]

[EMMA|en-US] We are upgrading to firmware version three point twelve point two, keeping our uptime target at ninety-nine point nine five percent.

[EMMA|en-US] Challenge three. Give a global update saying the RFC review is scheduled for November twelfth, twenty twenty-six, with latency under twenty-five milliseconds.

[PAUSA 7s]

[OLIVER|en-GB] The RFC review is scheduled for the twelfth of November, two thousand and twenty-six, assuming latency stays under twenty-five milliseconds.

[EMMA|en-US] Quick recap. Stress the final letter of spelled-out acronyms, keep "dot" and "slash" crisp in IPs, use "point" for versions and decimals read digit by digit, say "percent" after the number, spell out months on global calls, and recognize British "nought" and "and" effortlessly.

[EMMA|en-US] In lesson nine, we shift into fast-speech comprehension: everyday informal reductions like "gonna", "wanna", "kinda", "outta", and "lemme": how to catch every one instantly, and exactly when you should and should not use them at work. See you there.

[MARK|en-US] Catch you in the next one.

[OLIVER|en-GB] Cheers, speak shortly.
