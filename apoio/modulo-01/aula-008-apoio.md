# Aula 008 — Falando siglas, endereços IP, versões, portas, métricas e números complexos em alta velocidade

*Fase 1 · Módulo 1*

## 📌 Resumo da regra

Em chamadas técnicas, ritmo evita erros. **Siglas soletradas** (*TLS, BGP, CVE, RFC*) enfatizam a última letra; outras viram palavras (*SCADA, VLAN, SaaS, JSON, GUI/gooey, NGINX/engine X*). Use **dot/slash** em IPs, **point** em versões e decimais (dígito a dígito após o ponto), **percent** depois do número e **mês por extenso**.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Zero / decimal | *zero / point five* | *zero / nought point five* |
| Centenas e anos | *one hundred forty / twenty twenty-six* | *one hundred and forty / two thousand and twenty-six* |
| Datas | mês/dia | dia/mês |
| *billion* | mil milhões | igual |
| Portas (*443*) | *four forty-three* | igual |

## 💬 5 frases de ouro

1. **We rotated the TLS key, enforced MFA, and logged the CVE inside the RFC.** — Rotacionamos TLS, ativamos MFA e registramos o CVE.
2. **Allow traffic from ten dot twenty dot thirty dot zero slash twenty-four.** — Libere 10.20.30.0/24.
3. **Keep port four forty-three open and lock port twenty-two to the bastion host.** — Abra a 443 e restrinja a 22.
4. **Our SLA dipped from ninety-nine point nine nine percent to ninety-nine point eight seven percent.** — O SLA caiu de 99,99% para 99,87%.
5. **Latency reached one hundred and forty milliseconds, with nought point five percent packet loss.** — Latência de 140 ms, 0,5% de perda.

## ⚠️ Alerta de portunglês

- ❌ Ler *99.95%* como "point ninety-five" → ✅ **dígito a dígito** (*point nine five percent*).
- ❌ Confundir *dot* e *point* → ✅ ***dot*** (IPs/domínios); ***point*** (versões/decimais).

## ✍️ Mini-treino

1. Como ler `192.168.50.0/24` e porta `443`?
2. O que é *nought point five*?
3. Por que falar *twelfth of November*?

**Gabarito:** 1) *one ninety-two dot one sixty-eight dot fifty dot zero slash twenty-four*, *port four forty-three* · 2) 0,5 · 3) Evita inversão dia/mês.
