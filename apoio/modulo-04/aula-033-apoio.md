# Aula 033 — Firewalls na fronteira TI/OT: políticas, ACLs, NAT, regras least-privilege e mudanças sem janela de parada

*Fase 2 · Módulo 4 — Redes Corporativas, Industriais e Chão de Fábrica*

## 📌 Resumo da regra

Na fronteira TI/OT, troque pedidos vagos por *least privilege*: origem, destino, protocolo, porta e dono de negócio. Diferencie ACL *stateless* de firewall *stateful*, evite *source NAT* interno (que mascara IPs reais e cega sensores passivos) e execute mudanças *hitless* com modo monitor, *session sync* e *commit-confirm*.

## 🇺🇸 vs. 🇬🇧 Tabela rápida

| | 🇺🇸 EUA | 🇬🇧 Reino Unido |
| :--- | :--- | :--- |
| Firewall, ACL, NAT, least privilege | igual | igual |
| Conjunto de firewalls | *firewall fleet / footprint* | *firewall estate* |
| Prazo de duas semanas | *two weeks* | *a fortnight* |
| *Defense / unauthorized* | *defense / unauthorized* | *defence / unauthorised* |
| Recusa executiva | *hard no / cannot approve* | *not comfortable signing off on* |

## 💬 5 frases de ouro

1. **Scope the rule to the exact jump host IP, the target historian address, and TCP port fourteen thirty-three only.** — Restrinja ao IP do *jump host*, *historian* e TCP 1433.
2. **An interface ACL is stateless, whereas the boundary firewall enforces stateful session tracking across zones.** — ACL é *stateless*; firewall faz inspeção *stateful*.
3. **Avoid unnecessary source NAT inside the plant because masking original IPs blinds passive monitoring sensors.** — Evite *source NAT* interno; cega sensores passivos.
4. **Push the policy in monitor mode first, then enforce it with commit-confirm enabled for automatic rollback.** — Suba em monitor; depois aplique com *commit-confirm*.
5. **Temporary exceptions have an unfortunate habit of becoming permanent architecture.** — Exceções temporárias costumam virar arquitetura permanente.

## ⚠️ Alerta de portunglês

- ❌ *"open the subnet"* → ✅ ***scope a least-privilege rule*** (origem, destino, porta, expiração).
- ❌ Tratar *not comfortable signing off on* como dúvida → ✅ no UK, é recusa firme.

## ✍️ Mini-treino

1. Qual o risco do *source NAT* interno?
2. O que é *shadowed rule*?
3. O que significa *in a fortnight*?

**Gabarito:** 1) Mascara IPs e cega sensores passivos · 2) Regra bloqueada por outra mais ampla acima · 3) Em duas semanas.
