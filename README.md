# OCEAN-ONEUI85

Research and compatibility project for the Xiaomi Redmi Note 12S (codename `ocean`, MT6781), targeting an experimental One UI 8.5 port investigation on an Android 16 base.

## Device baseline (reported)
- Device: Redmi Note 12S / ocean
- SoC: MediaTek MT6781 (Helio G96)
- Stock reference: HyperOS 3.0.4.0.WOGMIXM
- Android: 16
- Reported kernel: 6.6.58-android15-8-g19e0e8cef6b-4k
- Intended installer: Fastboot (not implemented)

## Status
**Research only. No flashable ROM exists yet.** This repository audits public source repositories and records compatibility evidence. It does not modify a phone or download proprietary firmware.

Latest technical findings:\n- [Initial technical source audit](reports/initial-technical-audit.md)\n- [Device and vendor compatibility audit](reports/device-vendor-compatibility-audit.md)
- [Samsung One UI 8.5 donor assessment (Galaxy A07 SM-A075M)](reports/samsung-oneui85-donor-assessment.md)\n- [Kernel prebuilt audit workflow](.github/workflows/kernel-prebuilt-audit.yml).

A genuine One UI port requires Samsung proprietary framework, applications and services from a legally obtained compatible Samsung firmware, plus substantial adaptation to the Xiaomi vendor stack. Xiaomi firmware alone does not contain One UI. A themed/AOSP build must not be represented as a genuine One UI port.

## Safety
- Never flash generated images until partition layout, AVB, dynamic partitions, boot/vendor_boot/init_boot and rollback behavior have been independently verified.
- Do not overwrite `super`, boot, vbmeta or userdata during research.
- Public kernel/device/vendor repositories are not automatically compatible just because they mention MT6781 or sea/ocean.
- Do not commit proprietary firmware blobs, account data, serial numbers, IMEI, keys or personal dumps.

## Automation
GitHub Actions -> **Actions** -> **Ocean source audit** -> **Run workflow**.

The workflow checks metadata for selected public source repositories and uploads a JSON report. It does not compile Android or produce a ROM.

## Candidate upstream repositories
- `mt6781-sea/android_device_xiaomi_sea`
- `mt6781-sea/android_vendor_xiaomi_sea`
- `mt6781-sea/android_kernel_xiaomi_mt6781`
- `YgorBRxx/android_device_xiaomi_sea` (alternative device tree; inspect branch before use)
