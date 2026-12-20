#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""coffee —— 画一杯会冒热气的咖啡

a-shell 彩蛋包里的一个独立命令（单文件，不依赖别的脚本）。
直接跑：python3 ~/Documents/eggs/coffee.py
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
def egg_coffee():
    steam = [
        ["   ( (   ", "    ) )  ", "   ( (   "],
        ["   ) )   ", "  ( (    ", "   ) )   "],
        ["  ( (    ", "   ) )   ", "  ( (    "],
    ]
    w("\n")
    for f in range(6):
        if f:
            w(E + "[4A")
        for s in steam[f % 3]:
            w(YELLOW + s + RESET + "\n")
        w("\n")
        flush()
        ms(260)
    w(GRAY + "    ........\n")
    w("    |      |]\n")
    w("    \\      /\n")
    w("     `----'\n" + RESET)
    w("\n你的咖啡好了。可惜它是画出来的。\n")
    line()


if __name__ == "__main__":
    random.seed()
    try:
        egg_coffee()
    except KeyboardInterrupt:
        pass
    finally:
        w(E + "[?25h" + RESET)
        flush()
