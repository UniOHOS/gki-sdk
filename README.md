**English** | [简体中文](README.zh-CN.md)

# UniOHOS/gki-sdk

**Pure-Python Cross-Silicon GKI 6.x Kernel ABI, KMI, KCFI, BTF & DeviceTree Verification Toolkit**

> **Early Development & Compliance**: UniOHOS is under active development and interfaces may change. Public repositories contain source code, recipes, and documentation only (no proprietary firmware or prebuilt commercial images); see [`LEGAL.md`](https://github.com/UniOHOS/.github/blob/main/LEGAL.md) for full compliance and non-affiliation terms.

---

## Overview

Porting OpenHarmony or custom Linux 6.6 / 6.18 kernels onto GKI devices can fail on boot when stock vendor or custom `.ko` modules hit `EXTENDED_MODVERSIONS` CRC drift, ARM64 GOT (`311/312`) relocation rejections, `.gnu.linkonce.this_module` size mismatches, or DeviceTree overlay regressions. `UniOHOS/gki-sdk` verifies these invariants offline on the host using only the Python standard library (`>= 3.9`, zero third-party dependencies, single-source under `gki_porting_sdk/tools/`).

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

## License & Compliance

- Released under the [MIT License](LICENSE) (`scripts/check_hygiene.py` is licensed under `Apache-2.0`).
- **Compliance & Contributing**: Source and configuration only (zero proprietary binaries); commits require DCO 1.1 sign-off (`git commit -s`). See [`LEGAL.md`](https://github.com/UniOHOS/.github/blob/main/LEGAL.md) and [`CONTRIBUTING.md`](https://github.com/UniOHOS/.github/blob/main/CONTRIBUTING.md).
- **Non-Affiliation**: Independent open-source community, not affiliated with any silicon or device vendor; brand names are used solely for hardware compatibility identification.
