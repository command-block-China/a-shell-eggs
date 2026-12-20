#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""secret —— 藏着一只猫

a-shell 彩蛋包里的一个独立命令（单文件，不依赖别的脚本）。
直接跑：python3 ~/Documents/eggs/secret.py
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
def egg_cat():
    w("\n" + MAGENTA)
    w("        /\\_/\\   \n")
    w("       ( o.o )  \n")
    w("        > ^ <   \n")
    w(RESET + "\n")
    w("   you found the cat.\n")
    w("   it was here the whole time.\n")
    line()


if __name__ == "__main__":
    random.seed()
    try:
        egg_cat()
    except KeyboardInterrupt:
        pass
    finally:
        w(E + "[?25h" + RESET)
        flush()
