# EPICS 安装首次实验与套件接线手册

本手册从尚未打开项目文件夹开始，带你完成一次 LED 与按钮模拟实验、保存结果，再准备实物套件和线缆。先做软件实验；在这台 Mac 上只需挂载 PSSD。本版 2026-10-25.2 是文档补充，不替换应用程序发布版。

## 1 先得到第一个保存结果

这台 Mac 的项目已有 Python 和模拟器依赖。先试此路径，无需重新安装。在 Finder 按 **Command Shift G**，粘贴以下文件夹并回车：

```text
/Volumes/PSSD/codex/epics/releases/2026-10-23.2
```

双击 **Start_First_Lesson.command**，保留伴随出现的 Terminal 窗口。桌面应显示 LED 与按钮课程 **L001**。这里使用保留的入门版本及其已记录的原生软件检查。完成第一个结果后再学习扩展套件和 Studio。

1. 保持 **L001**，点击一次 **Start simulation / 启动模拟**。等待 **SIM**、连接正常、数据新鲜；新运行的 LED 关闭，按钮计数为零。
2. 点击 **Enable outputs / 使能输出**。输出变为使能，但设置仍为零，直到明确请求。
3. 点击 **Red 25%**，等待确认，再点击 **Green 75%**。应看到红色 **ACK 25%**、绿色 **ACK 75%**。只有请求值不能证明已经接受。
4. 点击一次 **Press + release once**，等待计数从 **0 变为 1**，或从刚才记下的 N 变为 N 加一。
5. ACK 仍为 **25% / 75%** 时点击 **Save my first run**。复制界面显示的完整保存路径。点击 **Open my result**，在报告中核对两个 LED 值与按钮计数。
6. 点击 **STOP**，等待两个 ACK 回到 **0%**、输出禁用，再点击 **Stop simulation / 停止模拟**。重新打开保存的报告；历史数值保持不变。

第一个成功结果应是新生成的文件夹，而不只是截图或运行中的窗口：

```text
releases/2026-10-23.2/outputs/
  first-lesson-<实际时间戳>/
    report.html
    ...记录文件与完整性清单...
```

保留整个文件夹。准确时间戳和其他文件名以实际运行结果为准。`report.html` 只读，打开时不发送命令。**Reopen / 重开**可载入历史文件夹，不重放命令。不要修改记录文件来改变结果。CSV 与 SVG 属于派生产物，仍需保留原始记录与清单。

如果双击无窗口，在 Terminal 粘贴：

```sh
cd '/Volumes/PSSD/codex/epics/releases/2026-10-23.2'
../../runtime/py312/bin/python -B -m epics_lab run --config examples/first_lesson.json --desktop
```

**这证明什么：** IOC 提供虚拟设备，桌面通过本机 Channel Access 通信，你保存收到的模拟数值。ACK 是模拟器确认，不是实测 LED 电流或物理按钮边沿。此实验不使用板卡、GPIO 线或网线。

## 2 核对文件夹与环境

应用发布目录包含 `requirements.lock`、`epics_lab/`、`examples/` 与启动器。本补充目录没有复制应用程序。不要在文档补充目录执行应用命令，也不要只复制一个 Python 文件到别处运行。

```sh
cd '/Volumes/PSSD/codex/epics/releases/2026-10-23.2'
pwd
df -h /Volumes/PSSD
ls requirements.lock examples/first_lesson.json epics_lab/ui.py
../../runtime/py312/bin/python --version
../../runtime/py312/bin/python -B -m epics_lab doctor
../../runtime/py312/bin/python -B -m epics_lab validate-config examples/first_lesson.json
```

预期 Python **3.12**、doctor 中无 `MISSING` 依赖、模式 **SIM**、实物状态 **unverified**、至少 **4 GiB** 可用空间、配置状态 **valid**。doctor 只检查环境，实际实验才建立 IOC/客户端行为证据。以上两个检查命令不启动 IOC。安装、复制、测试和渲染前都要留足空间。

锁定依赖为 **caproto 1.2.0**、**NumPy 2.2.6**、**PySide6 Essentials 6.8.3** 与 **shiboken6 6.8.3**。运行该 Python 模拟器不需要完整编译 EPICS Base，也不需要 TeX 编译器或 Word；TeX 与 Word 是编写和导出格式。

## 3 在另一台 Mac 从零安装

以下是安装步骤，不代表本次已测试过全新安装。复用作者现有环境与新电脑安装具有独立证据。Windows、Linux 和树莓派还需要各自的安装与首次运行检查。

**先准备：** 一份完整且可写的应用发布目录、下载 Python 和依赖所需的网络、保留量以上的空间，以及适合该电脑架构的 Python **3.12**。将 `epics_lab/`、`examples/`、`requirements.lock` 和启动器放在一起；保留文档便于离线阅读。不要把作者的 `runtime/`、`.venv`、`.runtime/` 进程状态或私人运行目录当成新安装内容。原始笔记本是阅读资料，不是启动程序。

1. 若缺少 Python 3.12，从 [Python 官方 macOS 下载页](https://www.python.org/downloads/macos/)选择合适的 Python 3.12 安装包。打开下载的 `.pkg` 并按安装器完成，重新打开 Terminal，运行 `python3.12 --version`。其他版本不能视为已锁定环境。安装过程参考 [Python 3.12 macOS 说明](https://docs.python.org/3.12/using/mac.html)。
2. 在复制的应用目录打开 Terminal。将下例 `/path/to/EPICS_Lab` 换成自己的完整目录，里面必须有锁文件与 `epics_lab`。

```sh
cd '/path/to/EPICS_Lab'
pwd
ls requirements.lock epics_lab/ui.py examples/first_lesson.json
python3.12 --version
df -h .
```

3. 只有 `.venv` 不存在时才新建；若已有，先检查解释器与包版本，不覆盖未知环境。

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install --no-cache-dir -r requirements.lock
.venv/bin/python -m pip check
.venv/bin/python -c 'import caproto, numpy, PySide6; print("Runtime imports OK")'
.venv/bin/python -B -m epics_lab doctor
.venv/bin/python -B -m epics_lab validate-config examples/first_lesson.json
```

4. 用同一个解释器启动：

```sh
.venv/bin/python -B -m epics_lab run --config examples/first_lesson.json --desktop
```

5. 按第 1 节做到保存、STOP 与重新打开报告。记录系统、CPU 架构、Python 版本、doctor 输出、依赖检查、准确结果路径及错误。仅导入成功不能完成安装验收。

macOS 启动器可明确指定该环境：

```sh
EPICS_LAB_PYTHON="$PWD/.venv/bin/python" ./Start_First_Lesson.command
```

环境创建方法见 [Python 3.12 venv 文档](https://docs.python.org/3.12/library/venv.html)，`-r requirements.lock` 见 [pip requirements 文件说明](https://pip.pypa.io/en/stable/reference/requirements-file-format/)。若系统阻止下载的启动器，可用明确 Python 命令并检查文件来源，不要全局关闭系统保护。

## 4 下一步读什么和运行什么

保存第一次运行后，再使用保留扩展版中的套件工作台：

```sh
cd '/Volumes/PSSD/codex/epics/releases/2026-10-23.3'
../../runtime/py312/bin/python -B -m epics_lab.workbench
```

也可双击该目录的 **Start_Kit_Examples.command**。一次选一个案例，按[中文套件扩展示例](../../../2026-10-23.3/site/more-examples_zh.html)中的控件和预期观察操作。建议接着学 **15** 电位器、**25** 温湿度、**12** ADC。启动另一训练模拟前，先停止已有实例。

较大的实验使用该版本 **Start_Lab_Studio.command** 与 [Studio 搭建操作手册](../../../2026-10-23.3/docs/content/STUDIO_SETUP_ZH.md)，其中介绍电源扫描、真空、温控、快速或完整保持时间及阶段记录。套件使用本机 CA 端口 **6064/6065**，实验室/Studio 使用 **6074/6075**；仍需遵守所有权与证据范围。根记录和一些新手册库文件尚有未完成状态，本补充不会将它们变成已通过检查。

[案例覆盖 CSV](../../file-lists/CASE_SOURCE_DEVICE_PV_TEST_MANUAL.csv)列出全部 41 个独立案例。原始案例 **3** 缺失，**9-1** 与 **9-2** 分开；11 份重复笔记本是别名，不额外算课程。CSV 关联来源文件、源码观察、设备案例、PV 命名空间、测试位置与已有手册。准确实物型号确认并测量前，物理线表仍是草案。

## 5 查找全部文件

先打开[文件清单说明](../../file-lists/README_ZH.md)，再搜索以下本地清单：

- [完整项目 CSV](../../file-lists/ALL_PROJECT_FILES.csv)：相对路径、类型、大小、修改时间与分类，可在表格软件筛选。
- [完整项目文本清单](../../file-lists/ALL_PROJECT_FILES.txt)：包含运行时、隐藏元数据和历史版本的可搜索文件名。
- [案例来源与手册覆盖](../../file-lists/CASE_SOURCE_DEVICE_PV_TEST_MANUAL.csv)：全部 41 个独立案例。

这些是带日期的文件系统快照，不是必读目录，也不是可直接公开分发的软件包。为避免边写边列出自身，排除清单输出目录；符号链接只列出，不递归跟随。后来新增的文件需要重新生成。本地来源路径不代表获得再分发许可。

| 文件夹或文件 | 用途 |
| --- | --- |
| 项目 `README.md`、`OUTPUT_INDEX.md`、`HANDOFF.md` | 入口、输出、当前限制与后续交接 |
| `planning/` | 保留的计划与来源清点记录 |
| `releases/2026-10-23.2/` | 已检查的 LED/按钮入门路径 |
| `releases/2026-10-23.3/` | 扩展套件和实验室应用；按各项记录判断状态 |
| `releases/2026-10-25.1/` | 未完成的扩展手册库，仅作参考 |
| `releases/2026-10-25.2/` | 本次新手册补充与文件清单 |
| `runtime/py312/` | 这台 Mac 已有解释器和依赖；不能搬走当安装器 |
| 应用 `examples/` | JSON 配置；使用前阅读 |
| 应用 `epics_lab/` | 已维护的模拟器、客户端、界面与记录源码 |
| 应用 `tests/` 与 `evidence/` | 回归与记录；失败或待完成状态仍保留 |
| 应用 `outputs/` | 自己保存的运行；完整保留原件 |
| Downloads 厂商资料 | 只读套件参考；不能为了检查而执行 |

## 6 某一步失败时如何恢复

**没有窗口或导入失败：** 核对准确当前目录和解释器，用同一个解释器运行 doctor，保留 Terminal 完整错误。不要把包装进另一个 Python 后就认为启动器会使用它。

**端口占用或找不到 PV：** 在所属窗口停止自己启动的训练模拟，核对配置和端口。不要杀死不相关 IOC，也不要搜索设施网络；本模拟器应保持 localhost。

**STALE、失联或无 ACK：** 保留错误和部分结果。点击 STOP，停止再启动自己拥有的模拟，等待数据连接且新鲜，明确使能后只重复一个动作。保留数值不等于新观察，请求回显不等于读回。

**没有结果目录：** 核对完整显示路径、磁盘挂载、空间与权限，保存到新目录。失败保存不是完整记录。拷贝前保留整个目录。

**板卡没有跟随桌面变化：** 提供的应用是模拟器。`TRAIN:HW:KIT:` 为保留命名；本指南不提供已核实的 GPIO、Arduino、BBB 或 WAGO 实物后端。先完成后面的接线与调试章节，再做独立硬件驱动工作。

## 7 证据与本补充的重建

入门课继承记录为 [BEGINNER_DELIVERY.json](../../../2026-10-23.2/evidence/BEGINNER_DELIVERY.json)。本补充新增检查包括文档生成、本地链接、文件清单、当前环境/配置检查与最终 PDF/Word 页面检查；不重跑全部案例原生测试，不建立全新安装、新用户计时、实物或其他系统验收。

在项目根目录只重建本补充：

```sh
runtime/py312/bin/python -B releases/2026-10-25.2/tools/build_file_lists.py
/Users/zhuang/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3 -B releases/2026-10-25.2/tools/build_manuals.py
```

第二条命令复用已有文档导出器和已安装编写环境。阅读手册与运行模拟器不需要该编写工具链。重新渲染后须检查新页面，才能复用视觉验收记录。生成器、来源与证据需一起保存。准备确认套件时，继续阅读后面的实物准备章节。
