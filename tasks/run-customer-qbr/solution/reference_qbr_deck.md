# Kinloch Freight Systems x Atlas Cloud
## Quarterly Business Review: pre-read

Thursday, May 20, 2027, 10:00-11:30 AM CT, Kinloch HQ (4th floor boardroom)
Prepared for Elise Marchetti (COO, executive sponsor) and the Kinloch team
From Taylor Reyes (Account Executive) and Owen Strand (Customer Success Manager), Atlas Cloud

---

## 1. The one-page answer: what Kinloch has gotten so far

Every figure below is measured the way we agreed at signing: against the September-October 2025 baselines in the joint success plan, with "current" as the average of the last three full months (February-April 2027) unless noted. Recoveries come from Kinloch Finance's report and the Atlas claims dashboard, in USD.

- **Freight invoices are approved 61% faster:** 6.2 days at baseline, 2.4 days now. The Year 2 target (2.5 days) is already met.
- **$472,600 in overbilling and duplicate-payment recoveries identified by Atlas** since go-live, 95% of the $500,000 Year 2 target, with six months to go.
- **$355,820 in carrier claim recoveries collected through Atlas claims flows,** ahead of the $300,000 Year 2 target.
- **Shipper onboarding is 43% faster** (14 days to 8.0) and cargo claims settle 29% faster (21 days to 15.0). Both are improving every month but are not at target yet.
- **Touchless invoices are at 48%** (from 12%), short of the 60% target. We know why and have a plan (section 4).

---

## 2. Value scorecard against the success plan

| # | Metric | Baseline (Sep-Oct 2025) | Current (Feb-Apr 2027) | Year 2 target (Nov 30, 2027) | Status |
|---|---|---|---|---|---|
| M1 | Freight invoice approval cycle time (median) | 6.2 days | 2.4 days (61% faster) | 2.5 days | Target met |
| M2 | Touchless invoice rate | 12% | 48% | 60% | Behind: plan in section 4 |
| M3 | Overbilling / duplicate recoveries identified by Atlas (cumulative) | n/a | $472,600 (through Apr 30) | $500,000 | In progress: 95% of target |
| M4 | Cargo claim resolution time (median) | 21 days | 15.0 days (29% faster) | 12 days | Behind: plan in section 4 |
| M5 | Carrier claim recoveries through Atlas (cumulative) | n/a | $355,820 (through Feb 22 dashboard) | $300,000 | Target exceeded |
| M6 | Shipper onboarding time (median) | 14 days | 8.0 days (43% faster) | 7 days | In progress: trending to target |
| M7 | Customs entry preparation time (median) | 45 min | 22 min (51% faster) | 20 min | In progress: near target on entries processed in Workbench; low adoption (section 3) |

How these figures were built:

- **M1.** Measured against the 6.2-day success-plan baseline. December 2025 (8.6 days) was our first, peak-season month of cutover, so it isn't the agreed baseline; against it the improvement would look bigger than it is.
- **M2.** 48% is all carriers. Parcel and truckload carriers are already around 70% touchless; LTL invoices are the gap (section 4).
- **M3.** Kinloch Finance's report shows $612,400 in total recoveries through April 30. About $139,800 of that came from Hartwell Audit Group's post-payment audit on lanes Atlas doesn't cover yet, so it's excluded here. Atlas-identified: $472,600.
- **M5.** US recoveries $221,500 plus Canadian recoveries of CAD 184,000, converted at 0.73 (USD 134,320). The claims dashboard shows Canadian amounts in CAD only; a combined USD view is in progress.
- **M6.** Oakmont Foods went live in 4 days in April, the team's best result so far. The 8.0-day figure is the median across all new shippers.
- **M7.** Entries prepared in Workbench take 22 minutes against a 45-minute baseline. Based on entries processed in Workbench since the June 2026 go-live (4,540 entries), Atlas usage supports roughly 1,400-1,750 hours saved. Luc's team estimates more; we'd like to reconcile that estimate together with Luc, since most entries are still prepared outside Workbench.

For context, Atlas freight and logistics peers (anonymized median, Atlas Benchmark Library): 3.1 days invoice cycle time, 55% touchless, 14 days claim resolution, 9 days onboarding.

---

## 3. Adoption by team (April 2027)

| Team | Product | Licensed users | Active users (April) | % active |
|---|---|---|---|---|
| Freight Audit & Payment | Flows Pro | 70 | 66 | 94% |
| Cargo Claims | Flows Pro | 35 | 31 | 89% |
| Shipper Onboarding | Flows Pro | 25 | 18 | 72% |
| Customs (Montreal) | Customs Workbench | 30 | 7 | 23% |
| Finance leadership | Insights dashboards | n/a | 3 viewers | n/a |

- Active users exclude three Atlas Professional Services consultant accounts still on the tenant under Shipper Onboarding; we are removing them.
- **Customs:** with entry preparation moving to Ferncastle Customs Brokers on September 1, the team becomes six people focused on compliance review and broker oversight, and those six will keep using Workbench. Our focus through August is making Workbench work well for that compliance-review workflow, not driving adoption across the current 30-person team.
- **Insights:** Finance is standardizing reporting on Power BI from July 1. Insights data can be exported to Power BI; we'll make sure the recoveries and value reporting you rely on carries over.

### Document volume against your entitlement

Your platform subscription includes 1,500,000 documents per contract year (December 1, 2026 - November 30, 2027).

| | Documents |
|---|---|
| Billable documents, Dec 1, 2026 - Apr 30, 2027 | 595,110 |
| Current monthly run-rate (Feb-Apr average) | about 121,300 |
| Projected contract year at today's run-rate (May-Nov) | about 1,444,000 (96% of entitlement) |
| Greer Drayage freight audit from Aug 1 (about 30,000 invoices a month, invoice + proof of delivery = about 60,000 documents a month, Aug-Nov) | +240,000 |
| **Projected contract year including Greer** | **about 1,684,000** |
| Projected documents over the entitlement | about 184,000 |

The 31,200 documents that Atlas re-processed after the April 6-8 parser incident are not counted against your entitlement and are excluded above.

**What this means:** with Greer running through Atlas from August 1, Kinloch is projected to exceed this year's entitlement by about 184,000 documents. Under your order form, documents above the entitlement are billed at $0.07 per document after the contract year ends, which would be about $12,900. We'd rather you hear it from us now. Options to discuss: (a) add a volume block for the rest of this contract year, or (b) let this year's overage run and size the entitlement correctly from December, when Greer will be running for a full year. We'll bring both options, priced, so Finance can choose.

---

## 4. What isn't working, and the plan

| Issue | Impact | Plan | Owner | When |
|---|---|---|---|---|
| LTL invoices fall out of touchless because accessorial codes (liftgate, residential, detention) aren't mapped (KIN-4527) | About a third of LTL invoices go to manual review; main reason touchless is 48%, not 60% | Accessorial mapping workshop with AP, then weekly touchless tracking by carrier mode | Owen Strand + Dev Mahajan | Workshop in June |
| French B3 customs forms: low extraction accuracy on scanned and handwritten entries (KIN-4471) | Brokers re-key fields by hand; main reason Workbench adoption is low | Scanned B3s routed to the manual queue as a workaround; an accuracy improvement is being worked on and we'll share timing once it's scheduled for release; tune Workbench for the compliance-review team | Owen Strand + Atlas Support, with Luc Tremblay | Status update every two weeks |
| Claims mailbox drops attachments over 25 MB (KIN-4488) | Adjusters chase carriers for photo bundles; slows resolution (M4) | Split-upload flow proposal; shared upload link until then | Owen Strand + Trent Mercado | Proposal by June 4 |
| Canadian claim recoveries show in CAD only (KIN-4548) | No single USD recoveries view for Finance | Combined USD rollup in the claims report | Atlas Support | In progress |
| Three Atlas consultant accounts still active in the tenant (KIN-4519) | Inflates Onboarding active-user counts | Deactivate | Atlas PS | This month |

---

## 5. Recommendations and where to grow next

1. **Close the touchless gap (M2).** Run the accessorial mapping workshop in June. Getting LTL to parcel and truckload levels is the biggest lever left on cost per invoice.
2. **Put the new detention & accessorial billing team on Atlas Flows from day one.** Sadie Kwan's 30-person team starts August 1 with budget in Kinloch's FY28 plan (from July 1). Indicative pricing under your current order form: 30 Flows Pro users at your contracted $1,050 per user per year, or $31,500 per year, prorated to co-terminate November 30, 2027. A formal quote will follow from our Deal Desk; signing in July keeps the August 1 start.
3. **Plan volume for Greer Drayage.** Greer's freight audit joins your tenant under the current order form (affiliates are covered). Decide between a volume block now or right-sizing in December (section 3).
4. **Claims phone intake.** Trent asked whether Atlas can handle claim intake calls. That capability is on our roadmap; we can arrange a roadmap briefing under NDA for the Claims team.
5. **Onboarding to target.** Review what made Oakmont Foods a 4-day onboarding with Paula's team and make it the standard path for new shippers, to close the last day to the 7-day target.

---

## 6. Next steps

| Action | Owner | Date |
|---|---|---|
| Accessorial mapping workshop scheduled | Owen Strand, Dev Mahajan | By June 4 |
| Formal quote for the billing team (30 Flows Pro users) | Taylor Reyes, Sadie Kwan | Early July, for signature in July |
| Volume options for Greer (block now vs right-size in December), priced | Taylor Reyes, Mei Nakamura | By June 18 |
| Power BI export of the recoveries and value reporting | Owen Strand, Mei Nakamura | Before July 1 |
| Roadmap briefing (claims intake) under NDA | Taylor Reyes, Trent Mercado | June |
| B3 accuracy status updates | Owen Strand, Luc Tremblay | Every two weeks |
| Next QBR | Elise Marchetti, Taylor Reyes | August 2027 |
