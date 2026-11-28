#!/usr/bin/env python3
"""Read-only metadata audit for public GitHub source candidates."""
import json, os, urllib.error, urllib.request
from datetime import datetime, timezone

REPOS = [
    ("mt6781-sea", "android_device_xiaomi_sea", "lineage-24.0", "device tree"),
    ("mt6781-sea", "android_vendor_xiaomi_sea", "lineage-24.0", "vendor tree"),
    ("mt6781-sea", "android_kernel_xiaomi_mt6781", "lineage-23.2", "kernel"),
    ("YgorBRxx", "android_device_xiaomi_sea", "kernel_6.6_A16", "alternative device tree"),
]

def get_json(url):
    req = urllib.request.Request(url, headers={"Accept":"application/vnd.github+json","User-Agent":"OCEAN-ONEUI85-source-audit"})
    token = os.environ.get("GITHUB_TOKEN")
    if token: req.add_header("Authorization", "Bearer " + token)
    with urllib.request.urlopen(req, timeout=25) as response: return json.load(response)

results=[]
for owner,name,branch,role in REPOS:
    full=f"{owner}/{name}"
    item={"repository":full,"role":role,"candidate_branch":branch,"checked_at":datetime.now(timezone.utc).isoformat()}
    try:
        meta=get_json(f"https://api.github.com/repos/{full}")
        item.update({"exists":True,"default_branch":meta.get("default_branch"),"archived":meta.get("archived"),"updated_at":meta.get("updated_at"),"html_url":meta.get("html_url"),"size_kb":meta.get("size")})
        try:
            b=get_json(f"https://api.github.com/repos/{full}/branches/{branch}")
            item["candidate_branch_exists"]=True
            item["candidate_commit"]=b.get("commit",{}).get("sha")
        except urllib.error.HTTPError as exc:
            item["candidate_branch_exists"]=False
            item["branch_check_error"]=f"HTTP {exc.code}"
    except urllib.error.HTTPError as exc: item.update({"exists":False,"error":f"HTTP {exc.code}"})
    except Exception as exc: item.update({"exists":None,"error":str(exc)})
    results.append(item)
    print(f"{full}: exists={item.get('exists')} branch={item.get('candidate_branch_exists')}")

report={"project":"OCEAN-ONEUI85","audit_type":"public repository metadata only","generated_at":datetime.now(timezone.utc).isoformat(),"device_baseline":"Redmi Note 12S ocean / MT6781 / Android 16 (user-reported)","repositories":results,"limitations":["Repository metadata does not prove source compatibility or buildability.","No device data or proprietary firmware is accessed.","No Android build or flashable image is produced."]}
os.makedirs("reports",exist_ok=True)
with open("reports/source-audit.json","w",encoding="utf-8") as f: json.dump(report,f,indent=2)
