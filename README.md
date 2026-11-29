**English** | [简体中文](README.zh-CN.md)

# UniOHOS/gki-sdk

**Pure-Python Cross-Silicon GKI 6.x Kernel ABI, KMI, KCFI, BTF & DeviceTree Verification Toolkit**

> **Early Development & Compliance Sanitization Notice**
>
> UniOHOS is currently under **active early development**. Documentation, interfaces, and repository layouts may undergo major breaking changes and are **not yet considered stable**; please understand the risks before testing or relying on any component.
>
> For open-source license, trademark, and compliance reasons, parts of the code, configurations, and paths in these public repositories have been **sanitized, parameterized, or omitted**, and no proprietary firmware or non-public workarounds are included. Developers building on their own hardware will need to review the source and locally configure, revise, or supplement relevant sections to use them properly. Developers and device porters are warmly welcome to join via Issues, Discussions, and Pull Requests to improve the ecosystem together.

> **Legal & Trademark Notice**
>
> **UniOHOS** is an independent, non-profit open-source community dedicated to OpenHarmony ecosystem porting and multi-platform hardware adaptation.
> 1. **Non-Affiliation**: UniOHOS is **NOT** affiliated with, endorsed by, sponsored by, or authorized by Huawei Technologies Co., Ltd., the OpenAtom Foundation, Xiaomi Corporation, Qualcomm Incorporated, MediaTek Inc., Arm Limited, or any device manufacturer. Product and technology names such as `OpenHarmony`, `HarmonyOS`, `Xiaomi`, `HyperOS`, `XRING`, `Snapdragon`, `Dimensity`, and `Arm` are trademarks of their respective owners and are referenced strictly under **Nominative Fair Use** to describe hardware compatibility and interface specifications.
> 2. **Zero Proprietary Binary Hosting**: UniOHOS and UniOHOS-Devices Git repositories host **ONLY** original open-source source code, build recipes, and documentation. **Zero bytes** of proprietary system images, closed-source shared libraries, closed-source kernel modules, trusted applications, proprietary firmware, or commercial packages are stored, hosted, or redistributed.

---

## Overview

Porting OpenHarmony or custom Linux 6.6 / 6.18 kernels onto modern GKI devices can fail on boot when stock vendor or custom `.ko` modules hit `EXTENDED_MODVERSIONS` CRC drift, ARM64 GOT (`311/312`) relocation rejections, `.gnu.linkonce.this_module` size mismatches, or DeviceTree overlay regressions. `UniOHOS/gki-sdk` verifies these invariants offline on the host using only the Python standard library (`>= 3.9`, zero third-party dependencies, single-source under `gki_porting_sdk/tools/`).

---

## Included Tools (`gki_porting_sdk/tools/`)

| Module | Installed CLI | Function |
| :--- | :--- | :--- |
| `_elfmod.py` | Library (`KoElf`) | Pure-Python ELF64 `.ko` parser supporting both classic `__versions` and Linux 6.18+ `EXTENDED_MODVERSIONS` (`__version_ext_crcs`). |
| `abi-gate.py` | `gki-abi-gate` | Verifies zero symbol CRC drift between stock vendor `.ko` modules and custom `vmlinux` / `Module.symvers`. |
| `kcfi-ko-gate.py` | `gki-kcfi-ko-gate` | Enforces ARM64 `.ko` structural invariants: zero GOT relocations (`311/312`), `.this_module` size, and KCFI sanity. |
| `kmi-check.py` | `gki-kmi-check` | Audits GKI KMI symbol list coverage (`abi_gki_aarch64*`) against custom kernel exports. |
| `btf-diff.py` | `gki-btf-diff` | Compares `.BTF` struct layouts and function prototypes between stock `Image` and custom `vmlinux`. |
| `module-inventory.py` | `gki-module-inventory` | Computes vendor `.ko` dependency DAGs, topological load groups, and missing symbol closures. |
| `export-mod-symvers.py` | `gki-export-mod-symvers` | Extracts standard `Module.symvers` tables from a directory of `.ko` modules without `modpost`. |
| `fdtdiff.py` | `gki-fdtdiff` | Structural node & property diff engine for `.dtb` and `.dtbo` overlays. |
| `mkdtboimg.py` | `gki-mkdtboimg` | Bit-exact Android `dt_table_header` `dtbo.img` packer. |
| `dtbo-extract.py` | `gki-dtbo-extract` | Inspects and extracts individual `.dtbo` entries (`id`, `rev`, flags) from `dtbo.img`. |

---

## Installation & Quick Start

```bash
pip install -e .

# Verify zero vendor .ko CRC drift & zero ARM64 GOT relocations offline
gki-abi-gate --symvers vendor-modules.symvers --vmlinux-symvers vmlinux.symvers
gki-kcfi-ko-gate --ko-dir out/kmod

# Run unit tests & hygiene gate
python3 -m unittest discover -s tests -v
python3 scripts/check_hygiene.py
```

See the [Device Porting Guide](https://uniohos.github.io/docs/guide/porting-guide) for full Stage 1 workflow integration.

## License

Released under the [MIT License](LICENSE) (auxiliary compliance script `scripts/check_hygiene.py` is licensed under `Apache-2.0`).
