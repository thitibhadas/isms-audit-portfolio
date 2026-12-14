# Risk Scoring Rationale and Revisions

Risk scores are judgements. This file records why scores changed and what evidence was used, so a reviewer can follow and challenge the reasoning.

## Revision 1.1 — December 2026

| Risk | Before | After | Reason |
|---|---|---|---|
| R06 DDoS | L3 × I4 = 12 (Medium) | L3 × **I5** = **15 (High)** | Same-day delivery made up 51.78% of the global online grocery market in 2025, and Asia-Pacific is the fastest-growing region (20.95% CAGR to 2031) [1]. A same-day order lost during an outage cannot be recovered later, so a multi-hour outage at a promotion peak is a severe impact, not a major one. |
| R13 Server room | L1 × I5 = 5 (Low, accepted) | **L2** × I5 = **10 (Medium, mitigate)** | Grocery-sector commentary warns that climate risk is underestimated and cites refrigeration failures in record heat [2]. ISO/IEC 27001:2022 Amendment 1 (2024) also requires organisations to consider whether climate change is a relevant issue (clauses 4.1 and 4.2). Bangkok flood and heat exposure makes a once-in-2–5-years event plausible for a single on-premises room. Treatment changed from Accept to Mitigate. |

**Not changed:** the high cyber scores (R01, R02, R03) were kept. The same commentary notes that cyber attack is one risk the grocery sector already gives a clear owner and board attention [2], which supports keeping it as a managed, high-priority risk rather than lowering it.

**Business-model check:** public websites of Bangkok online grocers show the same pattern as SiamFresh: a hosted web shop with third-party apps (e.g. subscriptions), analytics and marketing scripts, and next-day or same-day delivery. This supports including web-shop and third-party risks (R01, R04) and is a candidate for a new risk (third-party script compromise).

## Revision 1.2 — December 2026: new risk R16 Web skimming

| Factor | Score | Reason |
|---|---|---|
| Likelihood | 3 (Possible) | Stripe lists the main causes as outdated CMS or plugins, SQL injection, compromised external scripts (analytics, chat, payment) and weak admin access [3]. SiamFresh has all of these: many third-party scripts with no inventory, an open SQL injection risk (R01) and admins without MFA (R02). |
| Impact | 5 (Severe) | In Japan's Personal Information Protection Commission survey (March 2022) of e-commerce sites hit by unauthorised access, card data leaked in 93% of cases, cards were misused in 77%, and about 80% of businesses temporarily suspended their sites [3]. For SiamFresh a suspension means losing ~95% of revenue, plus PDPA notification for leaked personal data. |
| **Risk** | **15 (High)** | Treat within 30 days; CEO acceptance needed for any residual High risk. |

**Why "card data not stored" is not enough:** skimming steals data *as the customer types it*, before it reaches the payment gateway, so not storing cards does not stop it. The strongest control is to let the gateway host the payment page so card data never passes through SiamFresh pages. The other controls (script inventory, CSP allowlist, SRI, tamper detection) follow PCI DSS v4.0.1 requirements 6.4.3 and 11.6.1, which apply to payment pages [4].

**Considered and kept out of scope: physical card skimming.** The Thai Bankers' Association warns that tampered or non-standard payment terminals can copy card number, name, expiry date and CVV, and advises using only bank-certified EDC, Android POS, mPOS or SoftPOS terminals [5]. This is a different attack from web skimming. SiamFresh does not take card payments on terminals (all card payments are online), so it is not added to the register. If SiamFresh starts card-on-delivery with mPOS, it becomes a new risk. The Bank of Thailand has also held a public hearing (Aug–Sep 2025) on draft Card Fraud Management rules for card issuers, acquirers and card networks [6]; the final status should be checked before relying on it.

## Sources
1. Mordor Intelligence, *Online Grocery Market — Size, Share & Forecast 2026–2031*: https://www.mordorintelligence.com/industry-reports/online-grocery-market (market USD 1.06 trillion in 2026 to USD 1.74 trillion in 2031, CAGR 10.47%).
2. J. Gummer and K. Enright (Sancroft), "The grocery sector's risky approach to risk and how to fix it", *The Grocer*: https://www.thegrocer.co.uk/comment-and-opinion/the-grocery-sectors-risky-approach-to-risk-and-how-to-fix-it/724337.article
3. Stripe, "What is web skimming? Causes, countermeasures and examples from Japan" (updated 2 April 2026): https://stripe.com/en-th/resources/more/web-skimming-in-japan
4. PCI Security Standards Council, guidance on PCI DSS e-commerce requirements 6.4.3 and 11.6.1 (effective after 31 March 2025): https://blog.pcisecuritystandards.org/coffee-with-the-council-podcast-guidance-for-pci-dss-e-commerce-requirements-effective-after-31-march-2025
5. Thai Bankers' Association, "รู้ทันภัย Skimming จากการใช้บัตรกับเครื่องรับชำระเงินที่ไม่น่าเชื่อถือ" (13 August 2026, source: Krungthai Bank): https://www.tba.or.th/%e0%b8%a3%e0%b8%b9%e0%b9%89%e0%b8%97%e0%b8%b1%e0%b8%99%e0%b8%a0%e0%b8%b1%e0%b8%a2-skimming-%e0%b8%88%e0%b8%b2%e0%b8%81%e0%b8%81%e0%b8%b2%e0%b8%a3%e0%b9%83%e0%b8%8a%e0%b9%89%e0%b8%9a%e0%b8%b1%e0%b8%95/
6. Bank of Thailand, public hearing on draft Card Fraud Management rules (28 Aug – 11 Sep 2025): https://www.bot.or.th/th/laws-and-rules/public-hearing/public-hearing-20250828-CFM.html
