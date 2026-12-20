#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""weather —— 终端市天气预报

a-shell 彩蛋包里的一个独立命令（单文件，不依赖别的脚本）。
直接跑：python3 ~/Documents/eggs/weather.py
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
def egg_weather():
    sky = ["   \\ . /      ", "  - ( ) -     ", "   / ' \\      "]
    report = [
        "晴，气温 22°C，体感像周五下午。",
        "多云，局部地区会有 bug 落下。",
        "小雨，建议带伞，也建议带备份。",
        "大风，注意你的窗口别被吹跑。",
        "雾，能见度低，看不清前路很正常。",
    ]
    city = ["终端市", "壳区", "光标县", "缓冲镇", "沙箱港"]
    w("\n")
    for s in sky:
        w(CYAN + s + RESET + "\n")
    w("\n  " + BOLD + random.choice(city) + RESET + " 今日天气\n")
    w("  " + random.choice(report) + "\n\n")
    w(DIM + "  数据来源：一台不太可靠的想象力。\n" + RESET)
    line()


if __name__ == "__main__":
    random.seed()
    try:
        egg_weather()
    except KeyboardInterrupt:
        pass
    finally:
        w(E + "[?25h" + RESET)
        flush()
