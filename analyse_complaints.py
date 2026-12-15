#!/usr/bin/env python3
"""Reproduce the NexaBank website summary from the full source CSV.
Run from the project root: python analysis/analyse_complaints.py
"""
from pathlib import Path
import pandas as pd, json

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "source-data" / "Consumer_Complaints.csv"
OUT = ROOT / "summary.json"
df = pd.read_csv(DATA, low_memory=False)
df["Date received parsed"] = pd.to_datetime(df["Date received"], errors="coerce")
timely = df["Timely response?"].astype("string").str.strip()
disputed = df["Consumer disputed?"].astype("string").str.strip()
cutoff = pd.Timestamp("2017-04-01")
cohort = df[df["Date received parsed"] < cutoff].copy()
cd = cohort["Consumer disputed?"].astype("string").str.strip()
ct = cohort["Timely response?"].astype("string").str.strip()

def pct(a,b): return round(a/b*100,4) if b else None
def count_pct(series, value):
    c=int(series.eq(value).sum()); den=int(series.notna().sum())
    return {"count":c,"denominator_nonmissing":den,"percent_of_nonmissing":pct(c,den)}

rates={}
for status in ["Yes","No"]:
    m=ct.eq(status)&cd.isin(["Yes","No"])
    rates[status]={"disputed_yes":int((m&cd.eq("Yes")).sum()),
                   "denominator":int(m.sum()),
                   "rate_pct":pct(int((m&cd.eq("Yes")).sum()),int(m.sum()))}
response_categories=[]
for cat,g in cohort.groupby(cohort["Company response to consumer"].fillna("[Missing]")):
    s=g["Consumer disputed?"].astype("string").str.strip()
    k=s.isin(["Yes","No"]); den=int(k.sum()); yes=int(s.eq("Yes").sum())
    response_categories.append({"response_category":str(cat),"complaints":int(len(g)),
        "known_dispute_n":den,"disputed_n":yes,"dispute_rate_pct":pct(yes,den)})
response_categories=sorted(response_categories,key=lambda x:-(x["dispute_rate_pct"] or -1))
products=["Bank account or service","Checking or savings account","Money transfers",
          "Credit card","Credit card or prepaid card","Prepaid card"]
bank=df[df["Product"].isin(products)]
def rate_obj(g):
    s=g["Consumer disputed?"].astype("string").str.strip(); k=s.isin(["Yes","No"])
    return {"n":int(len(g)),"known":int(k.sum()),"yes":int(s.eq("Yes").sum()),
            "rate_pct":pct(int(s.eq("Yes").sum()),int(k.sum()))}
annual=[]
for year,g in df.groupby(df["Date received parsed"].dt.year):
    s=g["Consumer disputed?"].astype("string").str.strip(); k=s.isin(["Yes","No"])
    annual.append({"year":int(year),"complaints":int(len(g)),
        "timely_yes":int(g["Timely response?"].eq("Yes").sum()),
        "timely_known":int(g["Timely response?"].notna().sum()),
        "dispute_yes":int(s.eq("Yes").sum()),"dispute_known":int(k.sum()),
        "dispute_rate_pct":pct(int(s.eq("Yes").sum()),int(k.sum()))})
monthly=cohort.assign(month=cohort["Date received parsed"].dt.to_period("M").astype(str),
    disputed_yes=cd.eq("Yes").astype(int),timely_yes=ct.eq("Yes").astype(int)
).groupby("month").agg(complaints=("Complaint ID","size"),
    disputed=("disputed_yes","sum"),timely=("timely_yes","sum")).reset_index()
monthly["dispute_rate_pct"]=(monthly.disputed/monthly.complaints*100).round(3)
summary={
 "company":"NexaBank (fictional)","project_title":"NexaBank Complaint Intelligence",
 "source":{"dataset_name":"Consumer Complaints","publisher_on_kaggle":"Sebastien Verpile (Kaggle uploader)",
  "original_source":"Consumer Financial Protection Bureau (CFPB)",
  "kaggle_url":"https://www.kaggle.com/datasets/sebastienverpile/consumercomplaintsdata",
  "filename":"Consumer_Complaints.csv","rows":int(len(df)),"columns":18,
  "date_received_min":str(df["Date received parsed"].min().date()),
  "date_received_max":str(df["Date received parsed"].max().date()),
  "licence":"CC0: Public Domain (as displayed on Kaggle dataset page; verify at submission)."},
 "full_dataset":{"rows":int(len(df)),"timely_yes":int(timely.eq("Yes").sum()),
  "timely_no":int(timely.eq("No").sum()),"timely_yes_pct":pct(int(timely.eq("Yes").sum()),int(timely.isin(["Yes","No"]).sum())),
  "dispute_yes":int(disputed.eq("Yes").sum()),"dispute_no":int(disputed.eq("No").sum()),
  "dispute_missing":int(disputed.isna().sum()),"dispute_known":int(disputed.isin(["Yes","No"]).sum()),
  "dispute_rate_known_pct":pct(int(disputed.eq("Yes").sum()),int(disputed.isin(["Yes","No"]).sum())),
  "unique_complaint_ids":bool(df["Complaint ID"].is_unique)},
 "complete_dispute_cohort":{"definition":"Complaints received before 1 April 2017; December 2011 through March 2017.",
  "rows":int(len(cohort)),"dispute_yes":int(cd.eq("Yes").sum()),"dispute_no":int(cd.eq("No").sum()),
  "dispute_missing":int(cd.isna().sum()),"timely_dispute_rates":rates},
 "banking_scope":{"included_labels":products,"full":rate_obj(bank),
  "complete_cohort":rate_obj(bank[bank["Date received parsed"]<cutoff])},
 "response_categories_complete_cohort":response_categories,
 "annual":annual,"monthly":monthly.to_dict(orient="records"),
 "data_quality":{"first_month_with_any_dispute_missing":"2017-04",
  "first_month_entirely_missing":"2017-05","last_fully_complete_month":"2017-03",
  "timely_status_missing":int(timely.isna().sum()),
  "consumer_dispute_missing":int(disputed.isna().sum()),
  "duplicate_complaint_ids":int(df["Complaint ID"].duplicated().sum())},
 "limitations":["No customer-confirmed resolution date or direct satisfaction score.",
  "Consumer disputed? is a specific historical indicator, not a complete measure of dissatisfaction or unresolved complaints.",
  "The dataset is not a NexaBank dataset and is not representative exclusively of digital-only banks.",
  "The CFPB publishes complaint records after company response or after 15 days, whichever comes first.",
  "Consumer disputed? is complete through March 2017; April 2017 is partial and May 2017 onward is missing."],
 "interpretation_note":"Associations are descriptive, not causal. A higher dispute rate among timely responses does not establish that timeliness causes disputes."
}
OUT.write_text(json.dumps(summary,indent=2),encoding="utf-8")
print(f"Wrote {OUT}; analysed {len(df):,} rows and {len(df.columns)-1} source columns.")
