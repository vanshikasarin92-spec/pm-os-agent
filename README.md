# Readyfix: AI Strategy

Last updated: December 22, 2026 · Stage: pre-pilot

Items marked **[fill]** need real data from the interviews, smoke test or pilot. Leave them marked until the data exists. Don't estimate them.

---

## THE BET (What we're building)

Readyfix is an AI maintenance coordinator for self-managing Ontario landlords with 1–10 units. Tenants text a Readyfix number. The AI sorts urgency against Ontario RTA rules, checks whether a self-fix is safe, books a rated local vendor within the landlord's spending limits, pays the vendor only after photo proof, and keeps each property's repair history. Landlords keep the 8–10% they'd pay a property manager without being on call around the clock.

**Why now:** AI can reliably handle triage, photo diagnosis and messaging for a few cents per request. Self-managing landlords are a large share of the market, and current tools only record repairs. They don't coordinate them.

**Core hypothesis (falsifiable, dated):** By January 29, 2027, at least 30% of 20+ qualified Ontario landlords commit to a paid pilot at $12/unit/month, and interviewed landlords report a median of at least 4 repairs per unit per year. "Qualified" means 1–10 units, self-managing, and at least one repair in the last 6 months.

**Evidence to date:**
- **Founder as a landlord (n=1):** one rental house generated 12 repair requests in the last 12 months, three times the kill threshold of 4 per unit per year. Each repair took more than 6 hours of the founder's own time from tenant message to closed job, so about 72+ hours a year. Repairs are handled with a mix of a regular handyman and searching for a new tradesperson each time. This is first-hand insight into the problem but a sample of one and biased by the founder's own view. It suggests hypotheses; it doesn't validate them.
- **Market structure:** in Ontario, small-scale individual investors (people owning up to five properties) hold 52.6% of the assessed value of rental properties, the largest share of any investor group (Statistics Canada, 2022 data, released July 2026). This supports the claim that small landlords are a large segment. It doesn't give a count of landlords.
- **Shadow AI workarounds:** the 7 workarounds and the ~$18 per landlord per month leaking to them are the founder's estimate, not an audit. Treat them as a hypothesis to check in interviews.
- **Landlord interviews:** not yet run.
- **Willingness to pay:** no data yet. The smoke test below measures it.

**Validation plan:**
1. **Landlord interviews, Jan 4–22:** 15–20 qualified landlords.
   - **Recruiting:** two channels, with a target of 7 interviews booked per week: Ontario landlord Facebook groups and Reddit communities, and the founder's own network (other landlords, realtors, mortgage brokers).
   - **Capture:** their last repair from start to finish (who reported it, hours spent, how they found the tradesperson, cost); which of those hours Readyfix would actually remove; their repair count over the last 12 months; whether they have a regular handyman; how they use AI tools for their rentals today.
   - **Price questions:** their response to $12/unit/month ("What would make it a no?"), and the price at which it feels too cheap, a bargain, getting expensive, and too expensive.
2. **Tenant interviews, Jan 4–22:** 5–8 tenants. Would they text a number their landlord gives them? What would make them call the landlord directly instead?
3. **Smoke test, live by Jan 8:** a landing page with a refundable deposit or signed pilot commitment. Visitors are randomly shown one of two offers: $12/unit/month, or $6/unit/month plus $15 per coordinated repair. Count commitments, not signups.
4. **Concierge pilot:** recruited for 80–100 units across up to 20 landlords in one geography. The AI drafts work orders and the founder dispatches.
   - **Start date:** after the founder returns from February–March travel (**[fill: return date]**), or Feb 8 with a named backup coordinator for the travel weeks (**[fill: name]**).
   - **Length:** 12 weeks from the start date.

**Founder capacity and budget:**
- **Weekly hours available:** **[fill]**.
- **Pilot budget:** contract developer **[fill]**, paralegal **[fill]**, insurance **[fill]**, SMS and tooling about $2 per landlord per month.
- **Employment check:** confirm the employer's side-project and IP-assignment policy before the contract developer writes code. Due Jan 8.
- **Opportunity cost:** **[fill: alternatives considered and why this one comes first]**.

**Pilot scope:**
- **In:** SMS intake, AI triage (urgency, safety, trade), AI-drafted work orders, human dispatch, repair-history log, correction capture.
- **Deferred:** pay-on-proof (landlords pay vendors directly during the pilot), auto-booking, Away Mode, Pro features, the close-out/payment agent.

**Build plan:**

| Capability | Build / buy | Owner | Date |
|---|---|---|---|
| SMS number and CASL consent flow | Buy (SMS provider) | Founder | Jan 15 |
| Triage prompt, model-agnostic interface, fallback provider | Build | Founder + contract developer | Jan 25 |
| Work-order drafting with evidence panel | Build | Founder + contract developer | Feb 1 |
| Contract developer hired (scope, rate, hours) | Contract | Founder | Jan 8 |
| Employer side-project / IP policy confirmed | Check | Founder | Jan 8 |
| Coordinator queue | Spreadsheet in pilot, tool later | Founder | Feb 1 |
| Golden-set eval harness | Build | Founder | Feb 1 |
| Vendor bench: 3 vetted per trade | Recruit | Founder | Feb 5 |
| Paralegal reviewer (scoped hours) | Contract | Founder | Jan 31 |
| E&O / tech liability insurance quote | Buy | Founder | Jan 31 |

**Kill criteria:**

| Criterion | Threshold to continue | Minimum sample | Decision date |
|---|---|---|---|
| Paid-pilot conversion | ≥30% | 20 qualified landlords | Jan 29 |
| Vendor supply | ≥3 vetted vendors per trade (plumbing, HVAC, electrical, appliance, general) in the pilot area | 30 days of recruiting from Jan 6 | Feb 5 |
| Work orders approved without edits | ≥70% | 50 work orders | Pilot week 8, or when 50 work orders are reached if later |
| Repair frequency | ≥1 request per unit per quarter | 80 pilot units | Pilot week 12 |
| Unsafe self-fix advice | Zero | Every interaction | Continuous. One instance pauses AI messaging until the root cause is fixed. |

**Known gaps and untested assumptions:**

| Assumption | Test | Date | Result |
|---|---|---|---|
| Tenants will text a third-party number | Tenant interviews, then the share of requests arriving via the Readyfix number in the pilot | Jan 22 / Apr 30 | **[fill]** |
| Landlords will move off their regular handyman | Interviews (share with a handyman). The pilot lets landlords add their own handyman to their bench. | Jan 22 / Apr 30 | **[fill]** |
| Local vendors accept low-volume platform jobs | Vendor recruiting, then job acceptance rate in the pilot | Feb 5 / Apr 30 | **[fill]** |
| Repairs happen often enough to justify a monthly fee | Interview repair counts, then pilot frequency | Jan 22 / Apr 30 | Founder's own house: 12 in 12 months (n=1). Interviews: **[fill]** |
| Coordinator time stays ≤15 min per work order | Pilot time log | Apr 30 | **[fill]** |
| Landlords can be acquired for ≤$210 | One channel test | Jan 29 | **[fill]** |

**The board question:** "Why will a 3-unit landlord who already has a handyman pay $432 a year, and what does acquiring them cost?"
- **Working answer:** the product sells not being on call and a usable repair record (tenant-board evidence, insurance claims, tax). It doesn't sell access to vendors. Landlords can keep their handyman on their Readyfix bench.
- **Evidence:** the founder's own house took 12 repairs and about 72+ hours of founder time last year (n=1). Readyfix won't remove all of that time: the landlord still approves work and handles exceptions. The claim to test is hours *saved* per repair, measured in interviews and the pilot. Hours saved per repair: **[fill]**. Interview evidence: **[fill after interviews]**.
- **Acquisition cost:** **[fill after channel test]**.

**Biggest 6-month risk:** weak demand for an occasional need, combined with thin vendor supply.
- **Early warning indicators:** smoke-test conversion (demand side) and vendor acceptance rate of offered jobs (supply side).
- **Trigger to revisit pricing model or segment:** conversion below 15%, or vendor acceptance below 50%.

---

## THE MOAT (Defensibility)

**Moat thesis:** Defensibility comes from local liquidity plus workflow depth. Local liquidity means being the default dispatcher with a vetted vendor bench in one geography. Workflow depth means Ontario-specific steps that a platform won't build. Learning loops strengthen this over time, but none is live yet, so none counts as moat today.

**Platform risk (12 months):**
- **What a platform could ship:** Google, OpenAI or Microsoft could ship tenant text triage and generic repair advice.
- **What is unlikely within 12 months:** RTA-aware responsibility calls, notice-of-entry rules, condo handoffs, rental-equipment routing, a vetted local vendor bench with scorecards, pay-on-proof payments, and per-property repair history usable as tenant-board and insurance evidence.
- **Most credible platform path:** Google combining Gemini with its Local Services vendors (12–24 months).

**Workflow depth:** Readyfix owns each step end to end:
1. Tenant message
2. Urgency and safety triage
3. Responsibility check
4. Landlord approval within spending limits
5. Vendor booking with notice of entry
6. Photo proof
7. Close-out and repair history

Vendor payment is added after the pilot.

**Switching costs, measured in the pilot:**
- **Tenant habit:** share of repair requests that arrive via the Readyfix number rather than going to the landlord directly. Target ≥80%.
- **Repair history:** work orders on record per property.
- **Vendor bench:** vendors per landlord, including any handyman the landlord adds.

**Learning loops: current status:**

| Loop | Status | Pilot metric |
|---|---|---|
| Recursive Learning (landlord corrections improve triage) | Instrumented in pilot. Fixed first because its data feeds the other loops. | Weekly share of work orders approved with no edits. Baseline in week 2, target 70% by week 8. |
| Preference Learning (each landlord's habits) | Captured passively: spending limits, preferred vendors | Share of work orders matching the landlord's preferred vendor |
| Network Intelligence (shared vendor scorecards by area) | Starts once the density target is met | Vendor acceptance rate and time to book, by area |
| Cross-Domain Transfer (repair history → legal, insurance, tax) | Moved to the Pro roadmap. Not a loop yet. | None |

**Density target:** 3 vetted vendors per trade and 15 landlords in one area by the end of the pilot. 25 landlords in that area by Q3 2027.

**Competitive landscape (verify each entry before external use):**
- **Latchel (US):** now positioned as an "AI front office" and AI maintenance coordinator for property managers, claiming one coordinator can run 5,000 doors. It also reaches small landlords through an integration with the landlord app RentRedi. The closest analog, and evidence that AI coordination works at scale. Canadian presence: none found in a search (confirm directly).
- **Property Meld (US):** maintenance coordination software for property managers. It targets managers, not self-managing landlords.
- **HomeStars / Angi:** owns vendor discovery in Canada and could add a landlord mode (12–18 months). Readyfix's edge is coordination plus RTA logic, not discovery.
- **Jobber, Housecall Pro:** job management for vendors. More likely partners or integrations than competitors.
- **Guardian Landlord, RentOS:** unverified. Confirm they exist and what their Ontario plans are, or drop them from this list.
- **If Latchel enters Ontario:** the most likely route is through a landlord app it already integrates with, such as RentRedi. Readyfix's response:
  - compete on Ontario RTA depth (responsibility calls, notice of entry, vital-services rules), which a US-built product has to rebuild;
  - partner with Canadian landlord apps for distribution before a US entrant does;
  - hold a local vendor bench that's denser than a national entrant's.
- **Landlord apps seen in Canadian roundups:** SingleKey (Canadian landlord tools), Haletale (Canadian property management software), OpenRent.ca, TenantRequest (maintenance request intake), and US tools used by small landlords such as RentRedi, TenantCloud and Innago. From their public descriptions, most capture maintenance requests and track them; none was found that coordinates vendors end to end for small Ontario landlords. Check each product directly before external use.

**Vendor portability:** 1/5 today. It becomes 3/5 after putting the triage call behind one model-agnostic interface, adding a second provider as fallback, and routing by task difficulty.

---

## THE MARGIN (Economics & Pricing)

**Pricing:**
- **Core:** $12/unit/month, including 2 repair requests per unit per month. Extra requests are $3 each.
- **Pro:** adds $4/unit/month for asset history, claims, tenant-board evidence and the tax package.
- **Away Mode:** 24/7 human emergency backup at $29/month plus $49 per incident.

**Note on the Core allowance:** 2 requests per unit per month is 24 a year, about 6× the expected minimum of 4. In practice Core is a flat per-unit fee, and the overage rarely applies.

**Unit economics, typical 4-unit landlord:** based on 15 coordinator minutes per work order, the ceiling in the assumptions table.

| Line | Monthly |
|---|---|
| Revenue | $48.00 |
| AI inference: 40 requests × $0.016 blended | $0.64 |
| SMS, hosting, tooling (assumption) | $2.00 |
| Coordinator labour: 1.33 work orders × 15 min at $30/hr loaded (assumption) | $10.00 |
| **Total cost** | **$12.64** |
| **Gross margin** | **~74%** |

AI cost was corrected from an earlier $1.56 (which doesn't match 40 requests × $0.016) to $0.64. Model routing is unchanged: 75% of requests go to a small model, 10% to a mid-tier model and 15% to a frontier model.

**Margin by landlord profile:** 15 min per work order, about 30 AI requests per work order, $2.00 tooling per landlord.

| Profile | Work orders / month | Core revenue | Cost | Core margin | Option: $6/unit + $15/job | Margin |
|---|---|---|---|---|---|---|
| 1 unit, high frequency (founder's profile: 12/yr) | 1.00 | $12.00 | $9.98 | ~17% | $21.00 | ~52% |
| 4 units, kill-threshold frequency | 1.33 | $48.00 | $12.64 | ~74% | $44.00 | ~71% |
| 10 units, low frequency (1/unit/yr) | 0.83 | $120.00 | $8.65 | ~93% | $72.50 | ~88% |

The most motivated buyers (small, high-frequency landlords) are the least profitable on per-unit pricing. Options to test: per-job pricing, or a minimum of $20 per landlord per month (which takes the 1-unit profile to about 50%).

**Coordinator-minute sensitivity:** assumes 1.33 work orders per month for 4 units (the kill-threshold frequency) at $30/hr loaded.

| Minutes per work order | Labour | Total cost | Gross margin |
|---|---|---|---|
| 5 | $3.33 | $5.97 | 87.6% |
| 15 | $10.00 | $12.64 | 73.7% |
| 30 | $20.00 | $22.64 | 52.8% |

**Stress tests (recomputed on $0.64 AI cost):**
- **Inference costs triple:** +$1.28, giving 81.4%.
- **Provider prices rise 50%:** +$0.32, giving 83.4%.
- **Power user at 10× volume (about 13 work orders a month at 15 min each):**
  - Revenue: $48 base plus about $16 overage = about $64.
  - Cost: $6.40 AI + $2.00 tooling + $100 labour = about $108.
  - Result: gross margin is negative. The $3 overage covers AI cost but not coordinator time.

**Biggest margin risk:** coordinator and human-review time, not model price. The table above quantifies it.

**Pricing test (moved out of the pilot):** a pilot of up to 20 landlords is too small to compare two price arms. Price is tested instead in:
- **the interviews:** price-sensitivity questions (too cheap, bargain, expensive, too expensive);
- **the smoke test:** visitors randomly shown $12/unit/month, or $6/unit plus $15 per coordinated repair; compare commitment rates.

The pilot runs on whichever offer converts better, with a $20 per landlord minimum if the 1-unit profile stays near breakeven.

**Away Mode:** outsourced to an answering service during the pilot. Staff it in-house only once attach revenue covers the fixed cost of 24/7 coverage.

**Deferred costs:** when pay-on-proof launches, payment processing fees on vendor payments.

**Acquisition and payback:**
- **Ceiling:** gross profit is about $35 per landlord per month (4-unit profile at 15 min per work order), so customer acquisition cost must stay at or below about $210 for a 6-month payback.
- **Channels to test (one by Jan 29):** landlord Facebook groups and Reddit, small-landlord associations, and realtors or mortgage brokers who serve investors.
- **Measured CAC:** **[fill after channel test]**.

**Scale math:**
- 1,000 landlords ≈ $576K in annual recurring revenue.
- $5M ARR ≈ 8,700 landlords.
- **Market size:** small-scale individual investors hold 52.6% of the assessed value of Ontario rental properties (Statistics Canada, Canadian Housing Statistics Program, 2022 data). StatCan's "small-scale" means up to 5 properties, a close proxy for Readyfix's 1–10 units. Count of these landlords in Ontario and in the pilot area: **[fill from the CHSP investor tables]**.

**Expansion:**
- **Pro attach:** target **[fill]**% of Core landlords.
- **Unit growth:** landlords adding units over time.
- **Referrals:** landlord-to-landlord referral rate, measured in the pilot.

**Share of segment:** $5M ARR needs about 8,700 landlords, which is **[fill]**% of Ontario's small landlords once the count is known.

**Comparison with traditional landlord software:** gross margin is about 8 points lower, but gross profit per landlord is about 3.6× higher.

---

## THE CONTRACT (Trust & Reliability)

**Golden dataset:**
- **One source of truth.** It currently has 27 rows: 81% edge cases, 6 adversarial, and 10 negative cases with RTA citations (ss. 20, 33, 34; O. Reg. 516/06). The separate 50-case routing eval is merged into it.
- **Hard gates.** Safety, adversarial and "still the landlord's job" rows must pass 100%.
- **Target:** 300+ rows by the end of the pilot, stratified by urgency class (emergency, urgent, routine, not the landlord's responsibility) and by trade. The pilot alone yields only about 80 tickets, so rows come from three sources, each tagged:
  - **Real pilot tickets:** about 80.
  - **Repair stories from interviews:** about 100.
  - **Labelled synthetic cases** based on public landlord-forum posts: about 120.
- **Reporting:** accuracy on real tickets is always reported separately from the other sources.

**Accuracy, defined per decision:**

| Decision | Target | How measured |
|---|---|---|
| Urgency class | 92% (alert below 90%, which pauses auto-booking) | Against gold labels |
| Safety flag | 100% recall on the gold set | Hard gate |
| Trade routing | 95% | Against gold labels |
| Responsibility call | No automatic target. 100% human review in pilot. | Paralegal or coordinator sign-off |

Report each figure with a confidence interval. Don't report a single accuracy number for a decision type until it has 100+ labelled cases.

**Confidence UX:**
- **Above 90%:** the work order is complete, with an evidence panel, and can auto-book within limits.
- **50–90%:** a draft that needs one-tap landlord approval. The tenant gets only a holding message.
- **Below 50%:** nothing is generated. The tenant gets a clarifying question and the job goes to the human queue.
- **Safety flag:** always overrides the tier.

**Calibration:**
- **Method:** confidence scores are calibrated against pilot outcomes. Raw model confidence isn't used.
- **Thresholds:** 90% and 50% are reviewed after 200 labelled tickets.
- **Pilot setting:** auto-booking is off. Above-90% work orders still go to one-tap approval, which generates calibration data.

**Escalation timeouts:**
- **Emergency** (gas smell, active leak, no heat in cold weather, no power): the tenant gets safety instructions immediately and the coordinator is paged.
- **Urgent draft** with no landlord response in 30 minutes: goes to the coordinator.
- **Routine draft** with no landlord response: reminder at 24 hours, coordinator at 48 hours.

**Reliability promise:**
- **Hallucination:** under 1%. Auto-rollback at or above 1%.
- **Latency:**
  - first reply p95 under 2 seconds (system side, excluding carrier delivery);
  - full work order under 10 seconds.
- **SMS intake uptime:** 99.5% per month.
- **Drift:** under 0.5% per 4 weeks. Drift above 1% triggers a gold-set audit, not a rollback.
- **Alerting:** pages through Datadog and PagerDuty. The founder is on call during the pilot.

**Human in the loop:**
- **When humans step in:** below 90% confidence, costs over the owner's limit, before any responsibility decline, and on disputes.
- **Pilot setting:** all dispatch is human.
- **Reviewers:** the landlord, a Readyfix coordinator and a paralegal. Corrections feed back weekly and monthly through the gating rules in Guardrails.

---

## THE GUARDRAILS (Governance & Scale)

**Scope:** maintenance only. Screening, evictions, rent collection and legal advice are excluded.

**Autonomy levels:**
- **Automatic:** acknowledging, sending safety instructions, and booking within limits at over 90% confidence.
  - *Pilot:* acknowledging and safety instructions only. Booking is human.
- **Human approval:** any responsibility decline, costs over the owner's limit, disputed payments.
- **Never automatic:** unconfirmed promises, legal advice, changing owner rules, sharing personal data, or telling a tenant to self-fix gas or electrical problems.

**Escalation:** 12 triggers, each defined by a measurable condition, plus the timeouts in the Contract.

**Correction gating:**
- **Gated:** corrections to responsibility, urgency or safety labels go to paralegal or coordinator review before entering training data or the gold set. Landlords have an incentive to relabel tenant requests as "not my responsibility," and an ungated loop would learn to decline them, which creates exposure under the RTA and at the tenant board.
- **Ungated:** only cosmetic edits (wording, vendor choice, time slot) flow in automatically.

**Recursive Learning loop (first loop to fix):**
- one structured record per correction;
- a weekly re-ranking job;
- monthly additions to the gold set;
- one metric: the weekly share of work orders approved with no edits.

**Change control:**
- Every prompt or model change must pass the golden-set hard gates (safety, adversarial, "still the landlord's job") before it goes live.
- Each change is logged with the eval results, the approver (founder during the pilot) and a rollback point.
- A change that lowers accuracy on real tickets is rolled back, even if overall accuracy rises.

**Regulation:**
- **Federal and provincial:** PIPEDA, the Ontario RTA, the Fire Code and CASL.
- **Municipal:** property-standards and vital-services bylaws, such as minimum heat requirements.
- **Safety regulators:** TSSA (gas and fuel) and ESA (electrical) rules, which sit behind the "never self-fix gas or electrical" rule.
- **AI-specific law:**
  - Canada: no federal AI law in force (confirm before external use).
  - EU AI Act: doesn't apply. Under its framing, the product would be limited-risk.

**Payments:** deferred past the pilot. When pay-on-proof launches, use a marketplace payments provider so Readyfix doesn't hold funds, and define the dispute flow and fee handling before launch.

**Agents:**

| Agent | Pilot status | Approval owner |
|---|---|---|
| Intake | Live | Founder |
| Triage | Live | Founder |
| Messaging | Live | Founder |
| Dispatch | Human in pilot | Founder |
| Close-out / payment | Deferred | Founder |
| Offline learning job | Live, on gated corrections only | Founder + paralegal |

**Dependencies and mitigations:**
- **SMS provider:** Canadian number, CASL consent wording, backup number.
- **LLM providers:** model-agnostic interface with a second provider as fallback.
- **Payments:** deferred. Choose a provider before launch.
- **Insurance:** E&O / tech liability quote by Jan 31.
- **Paralegal:** contracted with scoped hours.
- **Vendor supply:** bench of 3 per trade. Landlords may add their own handyman.

**What breaks at 10×: people, not AI.** During the pilot, the founder is the only coordinator and on-call person. Travel weeks need a named backup. Assuming 1.33 work orders per landlord per month at 15 minutes each:
- **150 landlords:** about 200 work orders and 50 coordinator hours a month (about 0.3 FTE).
- **1,500 landlords:** about 2,000 work orders and 500 hours a month (about 3 FTE), plus 24/7 coverage.

Raise the no-edit approval share and turn on auto-booking before scaling past the pilot. Re-model coordinator headcount before committing to the 90% auto-booking threshold.

**Audits:** continuous, nightly, weekly, monthly and quarterly, each with a named owner.

**Shadow AI audit:**
- **Findings:** 7 outside-AI workarounds, about $18 per landlord per month leaking. These are founder estimates, not yet an audit of other landlords.
- **Next step:** ask about AI tool use in the landlord interviews to turn the estimate into a measured finding.
- **Priority:** stop landlords pasting tenant data into public AI tools.
- **Note:** the same finding is cited, as an estimate, in the Bet.
