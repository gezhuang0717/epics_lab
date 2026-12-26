# lab-epics

用一个文件描述整个实验室的 EPICS 控制系统，附带从空实验台到运行束线的完整手册。[English](README.md)

您只需编辑 `mylab.yaml`，EPICS 服务器（IOC）、联锁、操作界面、数据记录与日志、通知、只读网页、可打印接线表和模拟器都由它生成。

![Overview 页面](docs/screen.png)

2026 年 12 月 26 日公开版本：不含转换后的 IGISOL 配置、IGISOL 控制面板图片和项目报告。

## 两本书

| 书 | 文件夹 | 用途 |
|---|---|---|
| EPICS 手册 | `finished-books/EPICS_manual/` | 搭建和使用本系统 |
| 实验室从 0 到 1 | `finished-books/Basics_0_to_1/`，`Lab_basics_0_to_1_…` | 写给初学者的物理与设备基础 |

每本都有中英文，各五种格式。运行 `python3 manual/build.py` 可重新生成，输出到 `manual/out/` 和 `books/out/`。基础教程的所有曲线由 `books/plots.py` 计算。网上图片的许可列在各书末尾；基础教程不得出售（OpenStax，CC BY-NC-SA 4.0）。

## 手册

`finished-books/EPICS_manual/` 中有中英文手册，各五种格式：`EPICS_lab_manual_ZH` 和 `EPICS_lab_manual_EN`，格式为 `.pdf`、`.docx`、`.html`、`.md`、`.tex`。内容包括采购（附链接）、接线、网络、安装 EPICS、配置、第一次通电、操作、扩展和故障排除。`.html` 可单独使用；`.md` 和 `.tex` 需要同目录下的 `figures` 和 `screens` 文件夹。

修改手册：编辑 `manual/manual_zh.md` 或 `manual/manual_en.md`，然后运行 `python3 manual/build.py`。插图由 `manual/figures.py` 生成。

## 不接硬件先试用

Ubuntu 或 Debian：

```sh
sudo apt install git build-essential perl python3-venv libreadline-dev libtirpc-dev rpcsvc-proto libxcb-cursor0
./install.sh        # 约 6 到 10 分钟，所有内容都在本文件夹内
./lab demo          # 模拟器、IOC 和操作界面
```

手册第 2 章有第一个实验。关闭窗口，所有程序随之停止。

## 连接真实硬件之前

**本系统尚未在任何真实设备上试过。** 请按手册第 10 章逐台设备进行，并先断开高压。

**这些联锁是软件，保护的是设备，不是人。** 门开关、急停和接地必须不依赖本程序，直接用硬件切断高压（第 6.7 节）。

## 命令

| 命令 | 作用 |
|:--|:--|
| `./lab check` | 读取 `mylab.yaml` 并报告错误 |
| `./lab start`、`stop`、`restart`、`status` | 全部，或只操作一部分：`./lab restart hv` |
| `./lab gui` | 打开界面，可同时打开多个 |
| `./lab demo` | 模拟器和界面一起启动 |
| `./lab probe` | 测试与每台设备的连接 |
| `./lab history HV:Mirror1:VMon --hours 8 > data.csv` | 导出已记录的数据 |
| `./lab snapshot save 名称`、`list`、`compare 名称`、`load 名称` | 设定值快照 |
| `./lab scan ...` | 在终端中扫描 |
| `./lab simulate ...` | 在模拟器中制造故障 |
| `./lab tune ...`、`./lab map ...` | 在终端中调节和绘制二维图 |
| `./lab procedure "名称"` | 运行操作流程；不写名称则列出全部 |
| `./lab note "文字"`、`./lab logbook` | 写笔记，导出日志 |
| `./lab sheets` | 可打印的接线表和测试记录，中英文 |
| `./lab backup 文件夹` | 打包配置、数据和日志 |
| `./lab alert-test` | 发送一条测试通知 |
| `./lab import 文件夹 --out new.yaml` | 转换旧的 WAGO 文件（第 14 章） |
| `./lab services --hardware` | 生成开机启动文件 |
| `./lab-test` | 全部 71 项测试，约 10 分钟 |

## 文件位置

| 文件夹 | 内容 |
|---|---|
| `mylab.yaml` | 您的实验室；示例是一条 24 个通道的 MR-TOF 束线 |
| `ioc/labIocApp/Db/` | EPICS 记录和设备通信命令，带注释 |
| `labepics/` | Python 程序：配置、生成器、模拟器、日志、通知、操作流程、扫描、调节、导入、网页；`gui/` 是界面 |
| `tests/` | 71 项自动测试，用 `./lab-test` 运行（约 10 分钟） |
| `old-igisol-fixes/` | 旧 IGISOL 文件中的两个故障、修复版本和测试；见 `docs/OLD_FILES_REVIEW.md` |
| `extras/` | Arduino 温度计程序（未在开发板上试过） |
| `build/` | 自动生成，请勿编辑 |

## 哪些已测试，哪些没有

| | |
|---|---|
| 在 Ubuntu 24.04 上全新安装，PyQt6 | 已测试 |
| 71 项自动测试：真实 EPICS IOC 配合模拟设备，包括崩溃、卡死、断电和拔线 | 通过 |
| 任何真实的 WAGO、电源、信号发生器、真空规或阀门 | **未测试** |
| macOS、PyQt5、systemd 服务运行、Arduino 程序 | **未测试** |

版本：EPICS Base 7.0.10、asyn R4-46、modbus R3-5、StreamDevice 2.8.26、autosave R6-0。
