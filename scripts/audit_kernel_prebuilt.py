#!/usr/bin/env python3
"""Inspect public Redmi Note 12S kernel prebuilts without flashing or building."""
import hashlib
import json
import re
import urllib.request
from pathlib import Path

BASE = "https://raw.githubusercontent.com/mt6781-sea/android_device_xiaomi_sea-prebuilt/kernel_6.6/"
FILES = {
    "kernel": "kernel",
    "fmradio_module": "vendor_dlkm/fmradio_drv_mt6631_6635.ko",
    "wifi_module": "vendor_dlkm/wlan_drv_gen4m_6781.ko",
    "touch_module": "vendor_dlkm/xiaomi_touch.ko",
}
TARGET_RELEASE = "6.6.58"
TARGET_LOCALVERSION = "g19e0e8cef6b"

def fetch(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "OCEAN-ONEUI85-kernel-audit"})
    with urllib.request.urlopen(req, timeout=90) as response:
        return response.read()

def printable_strings(data):
    # Kernel images may be gzip-compressed; scan both original and decompressed bytes.
    chunks = [data]
    if data[:2] == b"\\x1f\\x8b":
        try:
            import gzip
            chunks.append(gzip.decompress(data))
        except Exception:
            pass
    found = []
    for chunk in chunks:
        found.extend(re.findall(rb"[\\x20-\\x7e]{6,}", chunk))
    return b"\\n".join(found).decode("ascii", errors="ignore")

def main():
    report = {
        "source": "mt6781-sea/android_device_xiaomi_sea-prebuilt",
        "branch": "kernel_6.6",
        "target_release": TARGET_RELEASE,
        "target_localversion_fragment": TARGET_LOCALVERSION,
        "files": {},
        "kernel_release_strings": [],
        "module_vermagic": {},
        "assessment": "unverified",
    }
    strings_by_name = {}
    for name, path in FILES.items():
        try:
            data = fetch(path)
            strings = printable_strings(data)
            strings_by_name[name] = strings
            report["files"][name] = {
                "path": path,
                "size_bytes": len(data),
                "sha256": hashlib.sha256(data).hexdigest(),
            }
        except Exception as exc:
            report["files"][name] = {"path": path, "error": str(exc)}

    kernel_strings = strings_by_name.get("kernel", "")
    releases = sorted(set(re.findall(r"Linux version ([^\\s\\x00]+)", kernel_strings)))
    report["kernel_release_strings"] = releases

    for name in ("fmradio_module", "wifi_module", "touch_module"):
        strings = strings_by_name.get(name, "")
        vermagic = sorted(set(re.findall(r"vermagic=([^\\x00\\n]+)", strings)))
        report["module_vermagic"][name] = vermagic

    release_match = any(TARGET_RELEASE in item and TARGET_LOCALVERSION in item for item in releases)
    module_matches = all(
        any(TARGET_RELEASE in item for item in report["module_vermagic"].get(name, []))
        for name in ("fmradio_module", "wifi_module", "touch_module")
    )
    if release_match and module_matches:
        report["assessment"] = "candidate_matches_reported_6.6.58_release"
    elif releases or any(report["module_vermagic"].values()):
        report["assessment"] = "version_detected_but_exact_match_not_proven"
    else:
        report["assessment"] = "could_not_extract_release_or_vermagic"

    Path("reports").mkdir(exist_ok=True)
    Path("reports/kernel-prebuilt-audit.json").write_text(
        json.dumps(report, indent=2) + "\\n", encoding="utf-8"
    )
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
