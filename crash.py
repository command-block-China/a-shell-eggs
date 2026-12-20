#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""crash —— 假内核崩溃（别担心）

a-shell 彩蛋包里的一个独立命令（单文件，不依赖别的脚本）。
直接跑：python3 ~/Documents/eggs/crash.py
"""

import random
import sys
import time

E = "\033"
RESET = E + "[0m"
DIM = E + "[2m"
BOLD = E + "[1m"
RED = E + "[31m"
GREEN = E + "[32m"
YELLOW = E + "[33m"
BLUE = E + "[34m"
MAGENTA = E + "[35m"
CYAN = E + "[36m"
GRAY = E + "[90m"


def w(s):
    sys.stdout.write(s)


def flush():
    sys.stdout.flush()


def ms(v):
    time.sleep(v / 1000.0)


def line():
    w(DIM + "──────────────────────────────────" + RESET + "\n")


# ========================================
def egg_crash():
    w("\n" + E + "[41m" + E + "[97m" + BOLD + "  KERNEL  PANIC  " + RESET + "\n\n")
    w("  a-shell has encountered an unexpected amount of whimsy.\n")
    w("  Error code: 0xDEADBEEF (but not really)\n")
    w("  Dumping fake memory... ")
    flush()
    for i in range(48):
        w("%02x" % ((i * 37 + 11) & 0xFF))
        if i % 8 == 7:
            w(" ")
        flush()
        ms(15)
    w("\n\n")
    ms(600)
    w(DIM + "  just kidding. nothing is broken." + RESET + "\n")
    w("  输入 " + BOLD + "candybag list" + RESET + " 看看其他彩蛋。\n")
    line()


if __name__ == "__main__":
    random.seed()
    try:
        egg_crash()
    except KeyboardInterrupt:
        pass
    finally:
        w(E + "[?25h" + RESET)
        flush()
