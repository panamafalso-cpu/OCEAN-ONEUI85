# Samsung One UI 8.5 donor assessment

Date: 2026-11-28

## Candidate donor: Samsung Galaxy A07 LTE (SM-A075M)

**Assessment: best currently identified low/mid-range Samsung reference for this port study. Not a drop-in hardware donor.**

### Evidence

- Samsung Colombia's official product page identifies the SM-A075M Galaxy A07 and lists its platform as MediaTek Helio G99 / MT6789.
- Samsung Colombia's official support page for SM-A075M provides an Android 16 user manual.
- Samsung community firmware reports identify One UI 8.5 / Android 16 builds for SM-A075M, including:
  - `A075MUBS6CZF6` (June 2026, Android 16 / One UI 8.5)
  - `A075MUBS7CZH1` (August 2026, Android 16 / One UI 8.5)
- The user's earlier reported A07 build is `A075MUBS7CZI1_OWB7CZI1`; this is a user-reported installed build, not independently verified by this audit as an extractable firmware package.

## Hardware comparison

| Device | SoC | Platform |
|---|---|---|
| Redmi Note 12S (ocean) | MediaTek Helio G96 / MT6781 | Xiaomi MTK vendor stack |
| Galaxy A07 LTE (SM-A075M) | MediaTek Helio G99 / MT6789 | Samsung MTK vendor stack |

The devices are in a related MediaTek Helio family, but MT6781 and MT6789 are different SoCs. Their kernels, DTBs/DTBOs, device-specific vendor libraries, camera, display, audio, radio, fingerprint and power HALs must not be interchanged.

## What the A07 firmware can potentially contribute

Subject to lawful access to the exact firmware package and extraction/compatibility review:
- Samsung framework and framework-res resources
- One UI system applications and their framework dependencies
- Samsung services and configuration overlays
- Samsung-specific permissions, feature declarations and system properties (reviewed individually)
- A reference for Android 16 / One UI 8.5 package versions and dependency relationships

## What must remain Xiaomi/ocean-specific

- Kernel, DTB and DTBO
- Xiaomi/MediaTek vendor and ODM HALs
- Radio/RIL, modem integration and telephony hardware services
- Camera, audio, display/composer, sensors, fingerprint and thermal stack
- Device fstab, init scripts, partition layout, AVB and SELinux device policy

Samsung services that call Samsung-only HALs or depend on Knox/TEE hardware may need to be excluded or adapted. Removing a dependency without understanding it can cause framework boot failures or broken core functions.

## Donor choice

The A07 is a better first reference than a flagship donor because it is a low/mid-range MediaTek Samsung model with One UI 8.5 on Android 16. However, the A07's MT6789 platform and HD+ 720x1600 display differ from the Redmi Note 12S MT6781 platform and FHD+ display. This donor is suitable for framework/application research only, not for copying its boot/vendor images.

## Required next evidence

1. Obtain an official or otherwise lawfully sourced full firmware package for the exact SM-A075M regional variant/build. Do not commit proprietary firmware to this public repository.
2. Inventory firmware partitions and extract metadata only in a private CI workspace: AP/PDA build, Android release, CSC, security patch, partition sizes, filesystem types, and hashes.
3. Inventory `system`, `system_ext`, `product`, `vendor`, `odm`, `vendor_boot` and `boot` contents separately.
4. Identify Samsung framework packages and services that can run with a non-Samsung vendor stack; flag Knox, TEE, biometrics, camera, telephony and display dependencies.
5. Compare the Samsung Android 16 framework level with the Xiaomi ocean vendor VINTF target and Android 16 API level before attempting any build.

## Decision

Proceed with the Galaxy A07 SM-A075M as the primary One UI 8.5 donor reference, while retaining the Xiaomi ocean kernel and hardware vendor stack as the target platform. This is a research direction, not evidence that a bootable One UI port already exists.

## Safety

No firmware was downloaded or committed. No image was built or flashed. No device or partition was modified.
