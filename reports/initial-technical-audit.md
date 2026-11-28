# Initial technical audit — Redmi Note 12S / OCEAN-ONEUI85

Date: 2026-11-28

## Device target

- Device aliases: ocean / sea
- SoC: MediaTek MT6781 (Helio G96)
- Reported running platform: HyperOS 3.0.4.0.WOGMIXM, Android 16
- Reported running kernel: 6.6.58-android15-8-g19e0e8cef6b-4k
- This baseline is user-reported and has not been independently read from the device in this audit.

## Findings

### 1. Device tree candidate: YgorBRxx/android_device_xiaomi_sea

Branch: `kernel_6.6_A16`
Commit inspected: `b02c211474e77bd8f8707628e4092df562c465f9`

Positive:
- Explicitly targets Redmi Note 12S / sea and declares MT6781.
- Contains a VINTF device manifest with MediaTek audio, camera, radio, composer, NVRAM and other HAL declarations.
- Device identity is configured as sea/ocean.

Blockers / cautions:
- `BoardConfig.mk` sets `KERNEL_PATH := device/xiaomi/sea-prebuilt` and forces a prebuilt kernel, DTB and DTBO. This branch is not self-contained as a kernel source tree.
- `lineage_sea.mk` still sets a product build fingerprint based on Android 15 / OS2.0.212.0.VHZMIXM. This is not proof of a complete Android 16 / One UI 8.5 compatible vendor stack.
- The board config declares a 7,516,192,768-byte super partition and a 67,108,864-byte vendor_boot partition. These are build metadata only; do not use them as flash instructions.
- The device tree must be reviewed for SELinux policy and proprietary blob provenance before reuse.

### 2. Prebuilt kernel repository: mt6781-sea/android_device_xiaomi_sea-prebuilt

Branches: `kernel_4.19` and `kernel_6.6`
The `kernel_6.6` branch is present in both the mt6781-sea repository and the YgorBRxx fork, at commit `94cdd26216be3c34a643431e2fcb027efc5db091` (2026-06-21).

The `kernel_6.6` tree contains:
- `kernel` image: 14,688,226 bytes
- `dtb.img`: 173,302 bytes
- `dtbo.img`: 8,388,608 bytes
- `kernel-headers/`
- `vendor_ramdisk/`, `system_dlkm/` and `vendor_dlkm/` module sets, including MediaTek device modules.

This is a substantially better candidate than the default `kernel_4.19` branch. The device tree's `BoardConfig.mk` points to a sibling `device/xiaomi/sea-prebuilt` path and forces use of prebuilt kernel/DTB/DTBO, so the `kernel_6.6` prebuilt branch is structurally relevant.

Still unverified:
- The kernel binary's embedded release string and exact build fingerprint.
- Whether its module vermagic/symbol versions match the kernel binary.
- Whether this exact kernel+DTB+DTBO+modules set matches the user's reported `6.6.58-android15-8-g19e0e8cef6b-4k` and current HyperOS 3.0.4.0.WOGMIXM vendor firmware.

Do not flash or transplant these artifacts until those checks pass. The existence of a `kernel_6.6` branch does not itself prove exact compatibility.

### 3. Public kernel source: mt6781-sea/android_kernel_xiaomi_mt6781

Branch inspected: `lineage-23.2`
Commit: `ae44e42c393b44b1534a7fcd7065366abe6bfe65`

The top-level Makefile identifies this branch as Linux 4.19.325. It is therefore not the source corresponding to the reported 6.6.58 runtime kernel. Do not build or transplant this branch as the project's 6.6 kernel.

A public request to Xiaomi's kernel-source repository also reports that the published sea source was still 4.19 while the shipping Android 15 firmware used 6.6.58. This is supporting context, not proof of the exact source for the user's current build.

### 4. Vendor repository: mt6781-sea/android_vendor_xiaomi_sea

Branch: `lineage-24.0`
Commit inspected: `e0079558e63ffb25aac678e5f006e12a43ca310a`

The branch exists and contains vendor partition metadata, but branch existence alone does not prove that its proprietary blobs match HyperOS 3.0.4.0.WOGMIXM, Android 16, the user's region, or One UI framework requirements. Exact blob provenance and VINTF compatibility remain unverified.

## Current decision

**Do not start a ROM build or generate flashable images yet.**

The most promising device-tree lead is YgorBRxx's `kernel_6.6_A16` branch, but its referenced prebuilt kernel repository currently exposes a `kernel_4.19` default branch. The available `mt6781-sea` kernel source branch is also 4.19.325. Neither is a verified match for the user's 6.6.58 runtime.

The next technical gate is to locate and verify the exact 6.6.58 kernel/prebuilt set used by a known-working Android 16 build for sea/ocean, then establish matching vendor blobs and a Samsung firmware source set. One UI framework porting cannot be validated from device-tree metadata alone.

## Safety constraints

- Research and CI only at this stage.
- No flashing, partition writes, boot/vbmeta modification, or userdata changes.
- No proprietary Samsung firmware or Xiaomi blobs are copied into this repository.
- No installable ROM or boot image has been produced.


## 2026-11-28 kernel 6.6 prebuilt audit result

GitHub Actions run: [Ocean kernel prebuilt audit](https://github.com/panamafalso-cpu/OCEAN-ONEUI85/actions/runs/46202080214) — completed successfully.

The public `kernel_6.6` prebuilt contains the embedded kernel release:

```
6.6.58-android15-8-g19e0e8cef6b2-4k
```

The FM radio, Wi-Fi and Xiaomi touch modules all report the same module vermagic:

```
6.6.58-android15-8-g19e0e8cef6b2-4k SMP preempt mod_unload modversions aarch64
```

This is a strong version-level match to the user's reported 6.6.58 Android 15 kernel. However, the user history contains both `...g19e0e8cef6b-4k` and `...g19e0e8cef6b2-4k` spellings. The candidate matches the latter exactly; the former differs by the additional `2`. The CI check used a prefix substring and therefore did not resolve that ambiguity by itself.

The audit also calculated SHA-256 hashes for the kernel and selected modules. Matching release strings and vermagic do not prove identical kernel configuration, build fingerprint, DTB/DTBO compatibility, vendor firmware pairing, or runtime ABI. No binary was flashed or installed.

Artifact: `ocean-kernel-prebuilt-audit` (GitHub Actions run 46202080214; retained until 2026-12-12).
