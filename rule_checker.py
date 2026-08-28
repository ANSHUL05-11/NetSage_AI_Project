import re
import pandas as pd

def run_checks(show_output: str):
    text = (show_output or "").lower()
    findings = []

    if "administratively down" in text:
        findings.append(("ERROR","Interface","Interface is administratively down."))
    if "not allowed" in text and "trunk" in text:
        findings.append(("ERROR","VLAN Trunk","Required VLAN may not be allowed on the trunk."))
    if "native vlan" in text and "mismatch" in text:
        findings.append(("ERROR","Native VLAN","Native VLAN mismatch detected."))
    if "duplicate" in text or "dupaddr" in text:
        findings.append(("ERROR","Addressing","Duplicate IP address indicated by evidence."))
    if "empty" in text and "ospf neighbor" in text:
        findings.append(("WARNING","OSPF","No OSPF neighbor is shown. Verify OSPF configuration on both peers."))
    if "no route" in text or "absent from routing table" in text:
        findings.append(("WARNING","Routing","Expected route is not present in the supplied evidence."))
    if "deny" in text and "access-list" in text:
        findings.append(("WARNING","ACL","An ACL deny may be blocking the traffic."))
    if "missing" in text and "helper" in text:
        findings.append(("WARNING","DHCP Relay","DHCP helper configuration may be missing."))
    return findings

if __name__ == "__main__":
    df = pd.read_csv("cases.csv")
    for _, row in df.head(5).iterrows():
        print(row["case_id"], run_checks(row["show_output"]))
