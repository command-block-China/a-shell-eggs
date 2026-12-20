# a-shell 彩蛋包（单文件版）

给 [a-Shell](https://github.com/holzschu/a-shell)（iOS/iPadOS 终端）准备的一小包好玩但没什么用的命令，外加 Bad Apple 字符动画。

**这一版没有 `candybag` 了。** 上一版把所有彩蛋塞进一个入口，靠 `candybag ghost` 这种子命令调用，链路上任何一环出问题整包就废。现在**每个彩蛋是一个独立文件、一条独立命令**：`ghost` 就是 `ghost`，`dice` 就是 `dice`，坏一个不影响别的。

---

## 装

### 路线 A：联网一条命令

```sh
curl -L https://raw.githubusercontent.com/command-block-China/a-shell-eggs/main/install.sh | sh
```

国内 raw 打不开就换这两条：

```sh
curl -L https://cdn.jsdelivr.net/gh/command-block-China/a-shell-eggs@main/install.sh | sh
curl -L https://gh-proxy.com/https://raw.githubusercontent.com/command-block-China/a-shell-eggs/main/install.sh | sh
```

### 路线 B：离线（不联网、不编译、不用登录）

1. 把压缩包下载到「文件」App，长按解压，得到一个文件夹；
2. 在 a-Shell 里 `cd` 进那个文件夹（一般在 `~/Documents/` 下）；
3. 跑：

```sh
sh install_local.sh
```

装完如果提示 `command not found`：

```sh
export PATH="$HOME/Documents/bin:$PATH"
```

想永久生效，把上面这行写进 `~/.profile`。

---

## 命令表

| 命令 | 干什么 |
| --- | --- |
| `menu` | 列出全部命令 |
| `random` | 随机触发一个 |
| `ghost` | 幽灵终端：假装有人路过 |
| `potato` | 把系统变成一颗土豆 |
| `crash` | 假内核崩溃（别担心） |
| `wisdom` | 终端贤者随机语录 |
| `secret` | 藏着一只猫 |
| `roulette` | 彩蛋轮盘 |
| `matrix` | 终端字符雨 |
| `hack` | 假入侵滚屏，最后会坦白 |
| `train` / `sl` | 一列火车横穿终端 |
| `coffee` | 画一杯会冒热气的咖啡 |
| `coin` | 抛硬币 |
| `dice` | 掷骰子 |
| `progress` | 假安装进度条 |
| `luck` | 今日运势（按日期固定，明天换） |
| `crt` | 关机特效 |
| `weather` | 终端市天气预报 |
| `yay` | 撒彩带 |
| `maze` | 极光迷宫小游戏 |
| `ba` / `badapple` | Bad Apple 字符动画 |
| `doctor` | 装坏了跑这个，打印全套自检 |

---

## 东西都装在哪

```
~/Documents/
├── eggs/              18 个 .py，一个彩蛋一个文件，互不依赖
│   ├── ghost.py
│   ├── dice.py
│   └── ...
├── bin/               每个命令一个 3 行启动器
│   ├── ghost          → exec python3 ~/Documents/eggs/ghost.py
│   └── ...
├── badapple.py        播放器
└── badapple.mp4       视频（13.8MB）
```

启动器就三行，长这样：

```sh
#!/bin/sh
exec python3 "$HOME/Documents/eggs/ghost.py" "$@"
```

想改某个彩蛋，直接编辑 `~/Documents/eggs/<名字>.py`，不用重装；想加一个，扔个 `foo.py` 进去，再手动建个 `bin/foo` 就行（或者重跑 `install.sh`）。

安装脚本会顺手删掉上一代的 `candybag`、`candybag.wasm`、`candybag.py`、`candybag.c`，避免旧文件挡路。

---

## Bad Apple

```sh
ba                # 正常播放
ba --fps 20       # 帧率低一点，老设备更顺
ba --width 60     # 指定宽度（默认自动按终端宽度算，上限 107）
ba --no-audio     # 不放声音
ba --sync         # 强制重新对齐音画（默认已经做了）
ba --rebuild      # 重新从 mp4 抽音轨
ba --test         # 只播一遍测试，最稳
```

- 第一次运行会用 ffmpeg 从 mp4 抽一条 m4a 音轨（约 3.4MB），之后直接复用；
- 需要 `ffmpeg`：`pkg install ffmpeg`；没有也能放，只是没声音；
- 渲染跟不上会自动跳帧对齐时间轴，不会越播越偏。

---

## 出问题

```sh
doctor
```

它会打印：HOME/PATH、python3 版本、`bin/` 和 `eggs/` 的完整列表、每个命令有没有对上、直接跑一个彩蛋的结果、走命令跑一个彩蛋的结果、旧 candybag 残留、Bad Apple 的几个文件在不在。**把整段输出发我**，基本能一眼看出问题。

常见三条：

| 现象 | 原因 | 处理 |
| --- | --- | --- |
| `command not found: ghost` | `~/Documents/bin` 不在 PATH | `export PATH="$HOME/Documents/bin:$PATH"` |
| `python3: not found` | 没装 python | `pkg install python3` |
| 跑起来乱码/花屏 | 终端太窄或字体问题 | 横屏、缩小字号，或用 `ba --width 60` |

---

## 说明

- 全部是纯文本文件，不需要 clang、不需要编译、不需要签名；只要 a-Shell 自带 `python3` 就能跑。
- 所有动画都是假的：不删文件、不改设置、不联网（只有 `install.sh` 下载时联网）。
