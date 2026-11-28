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

### 2. Prebuilt kernel repository: YgorBRxx/android_device_xiaomi_sea-prebuilt

The repository's default branch is `kernel_4.19`. Its tree contains a 13,434,788-byte kernel image, DTB, DTBO and kernel modules. This does not establish compatibility with the user's reported 6.6.58 kernel. The prebuilt artifacts must not be adopted for this project unless their exact kernel release, build configuration, module ABI and device firmware pairing are independently proven.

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
