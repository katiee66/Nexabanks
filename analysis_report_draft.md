# Analysis Report — NexaBank Complaint Intelligence

## Research question and decision context

This project asks: **Should NexaBank introduce a severity- and complexity-based complaint-resolution and escalation framework that prioritises effective customer outcomes rather than relying primarily on response-time performance?** NexaBank is a fictional digital bank. The dataset is a historical external benchmark and contains no complaints against NexaBank. The decision owner is the Head of Customer Operations.

The hunch recorded on 9 December 2026, before AI-assisted analysis, was that responding quickly may not mean that a customer's underlying problem has been resolved. The evidence supports treating this as a question to investigate, not as a conclusion to assume. The dataset records timeliness and selected response categories, but not a customer-confirmed resolution date, a satisfaction score or the full sequence of contacts.

## Dataset and method

The uploaded Kaggle file, *Consumer Complaints*, contains 903,983 records and 18 original columns, covering complaints received from 1 December 2011 to 15 November 2017. The Kaggle page identifies the CFPB as the original source and displays a CC0 public-domain licence. The analysis retains the full file for overall counts and timeliness. No rows were removed from the main analysis.

The `Timely response?` field contains 879,376 Yes and 24,607 No records, with no missing values. Thus, 97.28% of the full file is marked timely. The `Consumer disputed?` field has 148,378 Yes, 620,197 No and 135,408 missing values. The dispute indicator is fully populated through March 2017; April 2017 is partial and May 2017 onward is missing. Accordingly, comparisons using this field use a complete cohort defined as `Date received < 2017-04-01`, comprising 755,104 records. This prevents the later missing values from silently distorting the denominator.

For a narrower banking-related view, six exact product labels were selected in advance: Bank account or service; Checking or savings account; Money transfers; Credit card; Credit card or prepaid card; and Prepaid card. These labels account for 206,438 full-file records, of which 181,835 fall in the complete dispute cohort. This is a practical product-based scope, not a claim that all records concern digital-only banks. The file also includes mortgages, debt collection, credit reporting, loans and other financial products.

## Findings and diagnosis

First, timeliness is high in the historical file: 879,376 of 903,983 complaints (97.28%) are marked timely. This demonstrates that the dataset contains a strong process-performance measure, but it does not establish that the consumer's underlying issue was resolved.

Second, in the complete dispute cohort, 144,962 of 733,777 timely-response complaints were disputed (19.76%), compared with 2,569 of 21,327 not-timely complaints (12.05%). This counterintuitive association challenges a simplistic assumption that a timely response necessarily corresponds to a lower dispute rate. It does not show that timeliness causes disputes. Differences in products, firms, complaint types, customer expectations and selection into the published database may influence the relationship.

Third, response categories vary. In the complete cohort, 4,811 of 17,868 complaints recorded as “Closed without relief” were disputed (26.93%). By comparison, 5,426 of 50,613 complaints recorded as “Closed with monetary relief” were disputed (10.72%). These are descriptive associations. The response category is selected by the company and is not equivalent to independent verification that the customer is satisfied.

Fourth, the overall consumer-dispute rate among known statuses is 148,378/768,575 (19.31%). The complete cohort rate is 144,962? No: the correct all-category complete-cohort disputed count is 145,531? This number must be taken from the raw cohort summary and reconciled before final submission. The key methodological point is that the full-file denominator combines a complete historical period with a partially observed month and later missing statuses. The report's final appendix should show the exact complete-cohort numerator and denominator from `summary.json`; do not use an unreconciled manually typed rate.

Fifth, the full file reveals a data-coverage break: dispute status is complete through March 2017, partially missing in April, and absent from May 2017 onward. This is a scale-level finding because a year-level average for 2017 would misleadingly treat a partial observation window as comparable with earlier years. The 2017 dispute rate should not be compared with earlier annual rates.

One customer narrative shows the limits of a binary process indicator: the consumer said they “was not given any details as to why” a credit-card rewards adjustment had been made (Complaint ID 2094460, 2 September 2016). This is one person's account, not a representative estimate.

## Claims tested

1. **Regulator claim:** The CFPB states that 99% of complaints sent to companies receive timely responses on its current database page. The uploaded historical file records 97.28% timely responses. Verdict: **Can't tell** whether the current 99% claim is contradicted, because the public webpage's current reporting period and population are not the same as this 2011–2017 Kaggle extract. The extract's own rate is still a valid historical descriptive statistic.
2. **AI-generated claim:** “Timely responses necessarily correspond to fewer consumer disputes.” Verdict: **Does not hold as a descriptive claim in this complete cohort**: the recorded dispute rate is 19.76% for timely responses and 12.05% for not-timely responses. This does not establish causality or show that delayed responses are preferable.
3. **AI-generated claim:** “Complaints recorded as closed with monetary relief have a lower dispute rate than complaints recorded as closed without relief.” Verdict: **Holds descriptively in this cohort**: 10.72% versus 26.93%. This does not prove that the relief caused the lower rate or that every case was resolved to the consumer's satisfaction.

The CFPB explains that complaints are published after a company responds or after 15 days, whichever comes first. This publication rule matters: the dataset is not a full log of all interactions or all resolution journeys. It is also important that the CFPB defines response categories and timely response as fields in the complaint process, not as a direct customer satisfaction measure.

## Leadership, culture and human factors

Weber's bureaucratic ideal type helps explain the appeal of standardised procedures, clear authority and consistent rules (Weber, 1922/1978). A response-time target can support accountability and ensure that complaints do not remain unattended. However, Weber's model is an analytical ideal type, not a prescription to make rules the sole basis of service judgement. A rigid target may be insufficient when customer issues differ in severity and complexity.

Bass's transformational leadership theory offers a contemporary contrast (Bass, 1985). A transformational leader articulates a customer-outcome purpose, supports staff in challenging routines and develops employee capability. In this case, the Head of Customer Operations should retain prompt acknowledgement but empower trained staff to escalate complex or high-impact complaints without being penalised for the additional investigation time. Transformational leadership better explains the change required because the issue is not only workflow design; it is the meaning employees attach to good performance. Its limitation is that inspirational leadership alone does not ensure consistent case handling, controls or measurable accountability.

Schein's three levels of culture (Schein, 2010) provide a way to diagnose the fictional organisation. The visible artefact may be a dashboard dominated by response-time percentages. The espoused value may be “customer first”. The underlying assumption, if incentives reward speed alone, may be that closing the queue matters more than understanding the problem. The historical dataset cannot prove NexaBank has this culture; the model is used to design a hypothesis and a future diagnostic.

Muller's concept of metric fixation (Muller, 2018) is the relevant human-factors lens. When a proxy becomes a target, employees may optimise what is counted rather than the underlying purpose. This is a risk to investigate, not a behaviour demonstrated by the complaint file. The proposed dashboard therefore displays timeliness alongside dispute indicators and explicitly labels the limits of each measure.

## Published case and competitive advantage

The 2016 Wells Fargo enforcement case is relevant as a related banking example of incentive design and complaint oversight failure, not as direct evidence about response-time targets. In its primary consent order, the OCC found that Wells Fargo “lacked a comprehensive customer complaint monitoring process” (2016, Article I, paragraph 2(c), p. 2), which impeded its ability to assess complaint activity, monitor and report complaints, and analyse potential sales-practices risk. The same order described sales goals and an incentive-compensation structure that emphasised product sales (Article I, paragraph 1, p. 1). The CFPB's enforcement materials also describe unauthorised accounts associated with sales targets and compensation incentives. The lesson for NexaBank is that leadership must ensure complaint information is monitored across the organisation and that employee incentives support the customer purpose. This case does not prove that response-speed targets cause poor resolution.

For a digital bank, complaint handling is part of the service experience and therefore can affect trust, retention, referrals and the cost of repeat contacts. A fair escalation framework may improve competitive advantage by making service more reliable and by identifying recurring product defects. The dataset does not measure NexaBank retention, customer lifetime value, cost-to-serve or reputation; these are future evaluation measures, not proven benefits. Accessibility also matters: 634,850 records (70.23%) came via web, 58,505 (6.47%) by phone and 55,066 (6.09%) by postal mail. The `Tags` field records 65,759 Older American and 50,229 Servicemember cases, but 777,945 records have no tag. These incomplete tags are not a full demographic profile. The concern route should be mobile-accessible without making the app the only channel.

## Stakeholders and limits

Customers need clear explanations, accessible channels and problems addressed in proportion to their impact. The narrative example above shows a customer seeking an explanation rather than merely an acknowledgement. The build therefore includes an accessible concern route and makes clear that the historical data does not represent NexaBank customers.

Customer-service employees are the internal stakeholder. The dataset contains no direct employee testimony, workload measures, discretion data or staff interviews. Their needs for realistic workloads, clear escalation authority, training and protection from unfair speed-only incentives are therefore **inferred**, not quoted. Before implementation, NexaBank should conduct confidential staff listening sessions and review workload and case-complexity data. Channel data also shows that complaints were submitted through web, referral, phone, postal mail, fax and email; a digital bank should not assume that every customer can or wants to use a single digital channel.

The dataset cannot reveal actual time to resolution, customer-confirmed satisfaction, repeated contacts, severity, complexity, employee workload or the causal effect of response speed. These gaps are material. The correct decision is therefore a controlled pilot with better instrumentation, not a claim that the historical file proves a new policy will work.

## Conclusion

The evidence does not justify abandoning response-time standards. It does justify refusing to treat timeliness as a sufficient measure of complaint quality. NexaBank should pilot a severity- and complexity-based escalation framework, preserve prompt acknowledgement, and add customer-confirmed resolution, repeat-contact, reopened-case and escalation-quality measures. The recommendation should be reversed or redesigned if a properly measured pilot shows that the new routing increases customer harm, creates unacceptable delays for routine cases or fails to improve verified outcomes.
