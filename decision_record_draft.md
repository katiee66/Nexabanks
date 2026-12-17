# Decision Record — NexaBank Complaint Intelligence
Decision 1 – Topic and leadership question
Options: Investigate complaint volume, response speed and customer outcomes, or fraud detection.
Criteria: Relevance to the Head of Customer Operations, available evidence and management usefulness.
Decision: I chose to examine response speed in relation to customer outcomes, focusing on whether NexaBank should introduce severity- and complexity-based complaint escalation.
What would change my mind: Evidence that the dataset lacked meaningful response or outcome indicators.

Decision 2 – Dataset selection
Options: Conduct a survey, use the Kaggle Consumer Complaints CSV, or create synthetic complaints.
Criteria: Dataset size, public accessibility, financial-services relevance and access.
Decision: I selected the CSV containing 903,983 records and 18 columns. Kaggle identifies the CFPB as the original source and displays a CC0 licence. I used all records for analysis and smaller cohorts.
What would change my mind: I would reconsider the dataset if figures could not be reproduced, variables proved unreliable, or the uploaded file did not reflect the original CFPB data. A newer source with evidence about digital banking and resolution may be preferable.

Decision 3 – Analytical cohort
Options: Use all records for every calculation, use a complete historical cohort for dispute comparisons, or remove incomplete records without explanation.
Criteria: Preserve data while keeping calculations and denominators accurate.
Decision: I used the full dataset for overall complaint counts and timeliness, but selected 755,104 records received before 1 April 2017 for dispute-rate comparisons. April 2017 was partial, and records from May 2017 onward had no dispute status.
What would change my mind: A validated dataset with complete dispute information for later periods would allow me to extend the comparison.

Decision 4 – Dashboard design
Options: Display only a timeliness KPI, combine timeliness with dispute indicators, or present a written summary.
Criteria: Clarity, managerial usefulness, transparency and accessibility.
Decision: I combined timeliness and dispute rates, with sources and limitations. The dashboard presents 19.76% versus 12.05% as an association, not proof of causation. I excluded raw customer complaint narratives.
What would change my mind: I would revise the design if user testing showed that people interpreted the comparison as proof that slower responses improve outcomes, could not understand the sources, or struggled to use it on mobile devices. I would improve its layout.

Decision 5 – Theory selection
Options: Compare Weber’s bureaucratic theory with Bass’s transformational leadership, or use theory descriptively.
Criteria: Explain standardised procedures and required leadership changes.
Decision: I selected Weber (1922/1978) and Bass (1985), supported by Schein’s organisational culture model (2010) and Muller’s concept of metric fixation (2018). They explain how procedures, culture and targets influence complaint handling.
What would change my mind: I would reconsider these theories if they did not explain proposed changes to procedures, employee discretion or performance measures, or if stronger evidence supported another framework.

Decision 6 – Stakeholder request changed
Options: Disclose unrestricted internal details, provide a generic closure message, or give an explanation and review route while protecting confidential information.
Criteria: Customer understanding, accuracy, privacy, security and the right to challenge decisions.
Decision: I chose the third option. Complaint ID 2094460 (2 September 2016, Credit card / Rewards) described a customer not given reasons for a rewards adjustment. I translated this need into a commitment to provide an explanation and next step and an update owner, without disclosing confidential internal controls.
What would change my mind: I would review the approach if feedback or regulatory requirements showed explanations were insufficient, or if they created privacy or security risks. I would improve explanations while protecting confidential information.




Decision 7 – AI suggestion rejected
Options: Accept AI’s suggestion that faster responses cause more disputes, or report only an association.
Criteria: Whether the claim was supported by the dataset and research design.
Decision: I rejected the causal interpretation. The observational data lacks severity, complexity, customer satisfaction, repeat-contact and confirmed-resolution measures. The difference between timely and non-timely response dispute rates therefore cannot prove that response speed caused disputes.
What would change my mind: A suitable causal study with validated customer outcomes and controls for case differences.

How I decide
I combine personal judgement, data and AI assistance. I rely on the dataset for numerical findings and independently verify key figures using Python’s csv.DictReader. AI helps me plan analysis and develop ideas, but I check its suggestions against evidence. I consider limitations and practicality.

A bias I caught in myself
I recognised confirmation bias. I assumed faster responses did not always mean better outcomes. When I found dispute rates of 19.76% for timely responses and 12.05% for non-timely responses, I first viewed this as support for my assumption. I then recognised the risk of selective interpretation, checked the figures, considered missing variables and avoided causal claims. This taught me to challenge my assumptions rather than search only for supporting evidence.
