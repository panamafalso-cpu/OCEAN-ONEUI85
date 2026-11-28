# Device tree and vendor compatibility audit

Date: 2026-11-28

## Sources inspected

### Device tree
- Repository: `YgorBRxx/android_device_xiaomi_sea`
- Branch: `kernel_6.6_A16`
- Commit: `b02c211474e77bd8f8707628e4092df562c465f9`
- Commit date: 2026-10-02
- Files reviewed: `BoardConfig.mk`, `device.mk`, `lineage_sea.mk`, `manifest.xml`, vendor/system properties, VINTF compatibility matrices, and vendor SELinux property contexts.

### Vendor tree
- Repository: `mt6781-sea/android_vendor_xiaomi_sea`
- Branch: `lineage-24.0`
- Commit: `e0079558e63ffb25aac678e5f006e12a43ca310a`
- Commit date: 2026-10-29
- Files reviewed: `BoardConfigVendor.mk`, selected vendor init scripts and VINTF declarations, and repository tree metadata.

## Positive findings

1. The device tree explicitly identifies `sea/ocean`, MediaTek `mt6781`, ARM64, A/B OTA, dynamic partitions, vendor_boot and split DLKM module partitions.
2. The device tree expects a sibling `device/xiaomi/sea-prebuilt` directory and forces a prebuilt kernel, DTB and DTBO. This matches the layout of the public `kernel_6.6` prebuilt branch already audited.
3. The device manifest declares MediaTek audio, camera, composer, NVRAM, radio and other vendor HALs. The vendor tree contains corresponding MediaTek init services and VINTF fragments.
4. The vendor tree includes the FM radio init rule that loads `${ro.vendor.fm.platform}`, consistent with the device's known MediaTek FM stack.
5. The device tree has VINTF framework/device compatibility matrices and vendor SELinux policy directories. These are useful integration inputs, not proof that the final merged policy or VINTF check passes.

## Blockers and risks

### A. Product identity is not Android 16-aligned
The device product makefile hardcodes an Android 15 / HyperOS OS2.0.212.0.VHZMIXM build description and fingerprint. This is not the user's reported HyperOS 3.0.4.0.WOGMIXM Android 16 baseline. These values must not simply be copied into an Android 16 or One UI build.

### B. Vendor provenance is not proven
The vendor branch contains extensive proprietary Xiaomi/MediaTek blobs and services, but the inspected metadata does not establish that these blobs were extracted from the exact `OS3.0.4.0.WOGMIXM` firmware currently on the user's device. Do not assume the `lineage-24.0` branch name proves Android 16 compatibility or exact firmware matching.

### C. Kernel packaging is only a candidate pairing
The device tree forces prebuilt kernel, DTB, DTBO and modules. The prior audit verified matching 6.6.58 release strings and module vermagic for selected modules. It did not prove that the complete ramdisk, DTB/DTBO, all module sets, boot header, AVB metadata and current vendor firmware form a bootable matched set.

### D. AVB configuration is a build placeholder
The device tree references the public AOSP test AVB key. This is not a production signing setup and must not be used as a device flashing recipe. The BoardConfig partition sizes are build metadata, not instructions to resize or flash the user's partitions.

### E. Security and policy validation remain open
The device tree includes vendor SELinux rules, but no full policy compilation, neverallow validation, enforcing-mode boot test, or VINTF compatibility-matrix test has been run. No permissive-mode image should be treated as an acceptable final result.

### F. Genuine One UI framework is still absent
Neither repository supplies Samsung One UI framework, proprietary Samsung applications, Samsung services or Samsung-specific framework integration. A Xiaomi device tree and vendor stack alone can only form a device platform base; they cannot produce genuine One UI 8.5.

## Decision

**The public device tree and vendor tree are useful engineering references, but they are not yet a verified build pair for the user's current OS3 Android 16 installation, and they are not a One UI port.**

Do not start producing flashable images. The next safe milestone is a provenance and compatibility inventory:
1. Identify the exact source firmware used to extract the vendor blobs.
2. Compare the vendor build/fingerprint and HAL declarations with the user's OS3.0.4.0.WOGMIXM baseline.
3. Verify the full prebuilt kernel package (kernel, DTB, DTBO, all modules and ramdisk modules) as one release-matched set.
4. Obtain a legally sourced Samsung Android 16 / One UI 8.5 firmware package for a compatible reference device, then assess framework portability.
5. Only after these checks, run a clean CI build and inspect images without flashing them.

## Safety
No phone was modified. No boot, vendor_boot, dtbo, vbmeta, super or userdata image was flashed or generated in this audit.
