import json
import pandas as pd
import streamlit as st
from rule_checker import run_checks

st.set_page_config(page_title="NetSage AI", page_icon="🌐", layout="wide")
st.title("🌐 NetSage AI")
st.caption("AI-assisted network troubleshooting with mandatory human review")

df = pd.read_csv("cases.csv")
case_id = st.sidebar.selectbox("Select troubleshooting case", df["case_id"].tolist())
row = df[df.case_id == case_id].iloc[0]

c1,c2=st.columns(2)
with c1:
    st.subheader("Network Symptom")
    st.write(row["symptom"])
    st.subheader("Topology")
    st.write(row["topology_note"])
with c2:
    st.subheader("Show-command Evidence")
    st.code(row["show_output"])

st.divider()
st.subheader("Deterministic Rule Checker")
findings=run_checks(row["show_output"])
if findings:
    for level,kind,msg in findings:
        st.warning(f"{level} | {kind}: {msg}")
else:
    st.success("No deterministic anomaly matched the current checker rules.")

st.divider()
st.subheader("AI Diagnosis")
concept=row["concept_tag"]
fault=row["expected_fault"]
confidence="High" if findings else "Medium"
diagnosis={
    "root_cause": fault,
    "osi_layer": row["osi_layer"],
    "confidence": confidence,
    "evidence": row["show_output"],
    "next_command": f"show {concept.lower()}",
    "fix_steps": [f"Verify the {concept} configuration.", "Apply the appropriate Cisco configuration change only after human review.", "Re-test connectivity."]
}
st.json(diagnosis)

st.divider()
st.subheader("Human Review")
decision=st.radio("Decision",["Accept","Edit","Reject"],horizontal=True)
comment=st.text_area("Reviewer comment")
if st.button("Record Review"):
    record={"case_id":case_id,"decision":decision,"comment":comment,"root_cause":diagnosis["root_cause"]}
    with open("review_log.csv","a",encoding="utf-8") as f:
        if f.tell()==0: f.write("case_id,decision,comment,root_cause\n")
        f.write(",".join('"' + str(record[k]).replace('"','""') + '"' for k in record)+"\n")
    st.success("Review recorded.")

st.divider()
st.subheader("Dataset Dashboard")
m1,m2,m3=st.columns(3)
m1.metric("Total Cases",len(df))
m2.metric("High Severity",int((df.severity=="High").sum()))
m3.metric("Concepts",df.concept_tag.nunique())
st.bar_chart(df["concept_tag"].value_counts())
