[English](README.md) | **简体中文**

# UniOHOS/gki-sdk

**纯 Python 零外部依赖跨芯片 GKI 6.x 内核 ABI、KMI、KCFI、BTF 与设备树离线校验工具箱**

> **开发阶段、合规脱敏说明与共建邀请**
>
> 当前项目仍处于**早期积极完善阶段**，相关文档、接口与仓库结构后续可能会发生重大变更，暂不具备生产稳定性，使用前请充分知悉相关风险。
>
> 同时，出于开源许可证、第三方商标与合规性考虑，公开仓库中的部分代码、配置与路径已作**脱敏、参数化或裁剪处理**，不包含任何闭源固件或不适合公开托管的内容；开发者在自有设备上构建或适配时，需结合自身环境阅读相关代码并自行修订、配置或补充后方可正常使用。十分欢迎各位开发者通过 Issue、Discussions 与 Pull Request 积极加入 UniOHOS，一起完善各模块与更多机型支持。

> **法律与商标非官方免责声明**
>
> **UniOHOS** 是面向鸿蒙生态移植开发与多硬件平台适配的独立非营利开源技术社区。
> 1. **非官方声明**：本社区与华为技术有限公司（Huawei）、开放原子开源基金会（OpenAtom Foundation）、小米科技有限责任公司（Xiaomi）、高通（Qualcomm）、联发科（MediaTek）、Arm Limited 或任何终端制造商**均无隶属、合作、授权或官方背书关系**。文档中提及的 `OpenHarmony`、`HarmonyOS`、`鸿蒙`、`Xiaomi`、`HyperOS`、`XRING`、`玄戒`、`Snapdragon`、`Dimensity` 等名称均为各自权利人的商标，此处仅依据商标法「指示性合理使用（Nominative Fair Use）」原则客观描述兼容硬件与接口规格。
> 2. **零专有二进制托管原则**：`UniOHOS` 与 `UniOHOS-Devices` 旗下所有 Git 源码仓库仅存放原创开源代码、构建配方与文档；**绝不存储、托管或再分发任何提取自商业零售设备的专有系统镜像、闭源动态库、闭源内核模块、可信应用、闭源固件或商业应用包**。

---

## 简介

在现代 Android GKI 6.6 / 6.18 平台上编译自定义 Linux 内核或树外 `.ko` 扩展模块时，符号 CRC 漂移（`EXTENDED_MODVERSIONS`）、ARM64 `GOT (311/312)` 重定位、`.this_module` 尺寸不对齐或设备树叠加层异常，都会导致真机拒绝加载模块或启动失败。`UniOHOS/gki-sdk` 仅依赖 Python 标准库（`>= 3.9`，零第三方依赖，源码单一归口于 `gki_porting_sdk/tools/`），可在刷机前于电脑本地离线完成上述内核二进制兼容性与设备树校验。

---

## 内置工具列表（`gki_porting_sdk/tools/`）

| 源码文件 | 安装后 CLI 命令 | 功能说明 |
| :--- | :--- | :--- |
| `_elfmod.py` | Python 库 (`KoElf`) | 纯 Python ELF64 `.ko` 解析库，原生支持经典 `__versions` 与 Linux 6.18+ `EXTENDED_MODVERSIONS`。 |
| `abi-gate.py` | `gki-abi-gate` | 核验原厂 `.ko` 模块闭包与自编 `vmlinux` / `Module.symvers` 符号 CRC 零漂移。 |
| `kcfi-ko-gate.py` | `gki-kcfi-ko-gate` | 拦截导致 `-ENOEXEC` 的 ARM64 `GOT (311/312)` 重定位，并核验 `.this_module` 尺寸与 KCFI 契约。 |
| `kmi-check.py` | `gki-kmi-check` | 核对 GKI KMI 符号白名单（`abi_gki_aarch64*`）导出覆盖率。 |
| `btf-diff.py` | `gki-btf-diff` | 直接扫描对比原厂 `Image` 与自编 `vmlinux` 的 `.BTF` 结构体与原型差异。 |
| `module-inventory.py` | `gki-module-inventory` | 纯 Python 计算全量 `.ko` 拓扑加载顺序与缺失符号依赖闭包。 |
| `export-mod-symvers.py` | `gki-export-mod-symvers` | 无需 `modpost` 从 `.ko` 目录离线生成标准 `Module.symvers` 文本表。 |
| `fdtdiff.py` | `gki-fdtdiff` | FDT / DTBO 设备树节点与属性级精确结构对比器。 |
| `mkdtboimg.py` | `gki-mkdtboimg` | 字节级对齐 Android `dt_table_header` 布局的 `dtbo.img` 打包工具。 |
| `dtbo-extract.py` | `gki-dtbo-extract` | `dtbo.img` 条目头解析与无损拆包工具。 |

---

## 安装与快速上手

```bash
pip install -e .

# 离线核验原厂 .ko 零 CRC 漂移与自定义模块零 GOT 重定位
gki-abi-gate --symvers vendor-modules.symvers --vmlinux-symvers vmlinux.symvers
gki-kcfi-ko-gate --ko-dir out/kmod

# 运行单测与合规自检
python3 -m unittest discover -s tests -v
python3 scripts/check_hygiene.py
```

完整 Stage 1 验证流程详见 [设备移植指南](https://uniohos.github.io/docs/zh/guide/porting-guide)。

## 许可证

采用 [MIT License](LICENSE) 开源发布（辅助合规门禁脚本 `scripts/check_hygiene.py` 采用 `Apache-2.0`）。
