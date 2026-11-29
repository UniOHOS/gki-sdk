#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: MIT
"""Console script entry points wrapping the single-source tools in gki_porting_sdk/tools."""

from __future__ import annotations

import os
import runpy
import sys


def _exec_tool(script_name: str) -> None:
    tools_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools")
    if tools_dir not in sys.path:
        sys.path.insert(0, tools_dir)
    target = os.path.join(tools_dir, script_name)
    runpy.run_path(target, run_name="__main__")


def run_abi_gate() -> None:
    _exec_tool("abi-gate.py")


def run_fdtdiff() -> None:
    _exec_tool("fdtdiff.py")


def run_kmi_check() -> None:
    _exec_tool("kmi-check.py")


def run_btf_diff() -> None:
    _exec_tool("btf-diff.py")


def run_module_inventory() -> None:
    _exec_tool("module-inventory.py")


def run_export_mod_symvers() -> None:
    _exec_tool("export-mod-symvers.py")


def run_mkdtboimg() -> None:
    _exec_tool("mkdtboimg.py")


def run_dtbo_extract() -> None:
    _exec_tool("dtbo-extract.py")


def run_kcfi_ko_gate() -> None:
    _exec_tool("kcfi-ko-gate.py")
