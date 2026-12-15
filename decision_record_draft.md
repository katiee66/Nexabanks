# Decision Record — NexaBank Complaint Intelligence

## Decision 1 — Topic and leadership question
**Options:** (a) investigate complaint volume alone; (b) investigate response speed versus customer outcome indicators; (c) investigate fraud detection.  
**Criteria:** fit with the Head of Customer Operations role, availability of evidence, and whether a leader could approve or refuse a people/process change.  
**Decision:** choose response speed versus customer outcomes, framed as whether to introduce severity- and complexity-based escalation.  
**What would change my mind:** evidence that the dataset contains no meaningful response or outcome indicators. It does contain timeliness, company response categories and a historical consumer-dispute field, although none is a direct resolution measure.

## Decision 2 — Dataset
**Options:** (a) use a small survey; (b) use the uploaded Kaggle Consumer Complaints CSV; (c) use synthetic complaints.  
**Criteria:** at least 50,000 rows, public access, relevance to financial services and ability to inspect the full file.  
**Decision:** use the 903,983-row, 18-column uploaded CSV. The Kaggle page identifies the CFPB as the original source and displays CC0 public-domain licensing. Keep all rows in the main analysis; define any subset transparently.  
**What would change my mind:** a reproducibility failure, a licence restriction inconsistent with use, or a mismatch between the uploaded file and the public download.

## Decision 3 — Analytical cohort
**Options:** (a) use all records for every measure; (b) use only the complete consumer-dispute period for dispute comparisons; (c) drop all records with missing values without explanation.  
**Criteria:** preserve full-file analysis while avoiding misleading denominators.  
**Decision:** use the full file for overall counts and timeliness, and a pre-1 April 2017 complete cohort (755,104 rows) for dispute-rate comparisons. April 2017 is partial and May 2017 onward has no dispute status.  
**What would change my mind:** a validated source version with complete dispute status after March 2017.

## Decision 4 — Dashboard design
**Options:** (a) show a single timeliness KPI; (b) show timeliness and the dispute indicator together with source, filter and caveats; (c) show only a narrative summary.  
**Criteria:** answer the decision, reveal a hidden pattern, remain honest about limitations, work on mobile and avoid loading raw complaint narratives publicly.  
**Decision:** choose option (b). The hidden figure compares dispute rates by timeliness in the complete cohort. The page labels it as an association, not causation.  
**What would change my mind:** evidence that the visual creates a misleading inference that slower responses are better; if so, redesign the presentation and add stronger context.

## Decision 5 — Theory lens
**Options:** (a) compare two similar contemporary theories; (b) compare Weber's classical bureaucratic ideal type with Bass's transformational leadership; (c) use theory only descriptively.  
**Criteria:** explain both the value and limits of standardised procedures and the leadership change needed.  
**Decision:** compare Weber (1922/1978) and Bass (1985), apply Schein's three culture levels (2010), and use Muller's metric fixation (2018) as the human-factors lens.  
**What would change my mind:** if the evidence and proposed design did not involve rules, incentives, employee discretion or performance measures.

## Decision 6 — Stakeholder request changed
**Options:** (a) promise unrestricted disclosure of every internal decision detail; (b) provide no explanation beyond a generic closure message; (c) provide a tailored explanation, an appropriate review route and a named update owner while protecting legitimate confidential controls.  
**Criteria:** customer understanding, accuracy, privacy, security and the ability to review a decision.  
**Decision:** choose option (c). The customer narrative for Complaint ID 2094460 (2 September 2016, Credit card / Rewards) says the customer “was not given any details as to why” a rewards adjustment had been made. The request for an explanation is changed into a commitment to provide a meaningful explanation and next step, not unrestricted internal disclosure.  
**What would change my mind:** evidence that the explanation standard routinely withholds material information the customer needs to challenge an incorrect decision.

## Decision 7 — AI suggestion rejected
**Options:** accept an AI suggestion to interpret a higher dispute rate among timely responses as proof that fast replies cause dissatisfaction; or reject the causal claim and report a descriptive association only.  
**Criteria:** whether the claim is supported by the design and variables in the source dataset.  
**Decision:** reject the causal interpretation. The file is observational and lacks severity, complexity, customer satisfaction, repeat-contact and confirmed-resolution variables.  
**What would change my mind:** a suitable causal design with validated outcome measures and controls for case mix—not another AI response agreeing with the claim.

## Closing reflection on decision method

My process combines data, independent checks, theory and stakeholder evidence. AI can assist with analysis and drafting, but cannot supply missing employee voices. I must guard against confirmation bias: when timely-response complaints showed a higher dispute rate, I could have treated this as proof of my hunch. Missing severity, complexity and case-mix variables required a qualified interpretation. I retain timely acknowledgement and define reversal evidence.
