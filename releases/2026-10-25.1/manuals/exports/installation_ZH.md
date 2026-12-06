# 安装与环境搭建

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

## 已准备Mac的最快开始方式

双击 **Start_Lab_Studio.command**，优先使用本版本已检查的`.venv`。选择 **Voltage current sweep → Quick preview → Start simulation → Enable outputs → Run experiment**。等待 **COMPLETED**，向下滚动中间面板，找到 **Open report**、**Save experiment**和**Reopen**。保留整个带时间戳结果目录。锁定控制依赖不包含文档工具链或旧设备驱动。实物系统继续阅读[系统搭建](<system-build_ZH.md>)和[原生EPICS安装](<future-installation_ZH.md>)。

## 需要保留的文件与软件

保持完整发布目录，不要只复制单个 Python 文件运行。保留早期 .1、.2 版本、原始笔记本和已有结果目录。

| 位置 | 用途 |
| --- | --- |
| `Start_Lab_Studio.command` | 使用所选 Python 运行时打开新 Studio |
| `epics_lab/studio.py` | 复用实验室窗口与 CA 客户端的 Studio 界面 |
| `epics_lab/projects.py` | 三个项目的定义、阶段、运行档、执行器与项目结果逻辑 |
| `epics_lab/lab_models.py` | 有界真空、电源和温控模型、PV 元数据与方程 |
| `epics_lab/lab_ioc.py` 和 `lab_client.py` | 本机 CA 服务与客户端 |
| `examples/lab_sim.json` | 仅本机使用的实验室模拟配置 |
| `requirements.lock` | 固定的运行依赖版本 |
| `outputs/` | 新实验目录与报告，以程序显示的准确路径为准 |
| `manuals/exports/<ID>_ZH.*` | 新中文 MD、HTML、TeX、PDF 与 Word 版本 |
| `evidence/manual-library/editions/` | 文档构建日志、哈希与页面渲染审查材料 |

运行锁文件包含 caproto 1.2.0、NumPy 2.2.6、PySide6 Essentials 6.8.3 与 shiboken6 6.8.3。它不会安装实物驱动、WAGO 寄存器映射、编译器或文档渲染工具链。

## 使用这台 Mac 已安装的环境

所有者已有运行时位于本项目内部。从发布目录执行：

```sh
cd '/Volumes/PSSD/codex/epics/releases/2026-10-25.1'
../../runtime/py312/bin/python --version
../../runtime/py312/bin/python -B -m epics_lab doctor
../../runtime/py312/bin/python -B -m epics_lab.studio
```

检查 Python 3.12 与 Studio 窗口。doctor 检查已安装软件环境；后续实际实验独立建立 IOC、客户端和界面证据。安装依赖、测试、复制和渲染前，PSSD 至少保留 4 GiB 可用空间：

```sh
df -h /Volumes/PSSD
```

程序初始输出禁用。STOP、故障、切换设备族或新模拟之后，在界面允许时重新明确使能。Studio 已占用端口时不要再启动另一个实验室 IOC。

## 安装独立的 Python 环境

本机macOS15.3.2/arm64使用已有Python3.12.14建立了新的独立环境并安装四项锁定wheel依赖，124项软件测试、导入及pip依赖检查通过，见[安装收据](<../../evidence/CLEAN_INSTALLATION.json>)。这验证已有Python基础上的环境建立，不代表空电脑安装macOS/Python或新用户计时。将完整发布版放在可写目录，并在 4 GiB 保留空间之外为环境预留容量。使用与电脑架构对应的 Python 3.12。若没有 `python3.12`，先通过 Python 官方发行版或认可的本地安装流程安装，再继续。

1. 在所选发布目录打开终端，先确认文件及解释器：

```sh
pwd
ls requirements.lock epics_lab/studio.py examples/lab_sim.json
python3.12 --version
```

2. 如果已有 `.venv`，先检查再复用，保持其他项目环境独立。创建本发布版环境并安装锁文件：

```sh
python3.12 -m venv .venv
mkdir -p .runtime/pip-cache .runtime/install-tmp
PIP_CACHE_DIR="$PWD/.runtime/pip-cache" TMPDIR="$PWD/.runtime/install-tmp" .venv/bin/python -m pip install --only-binary=:all: -r requirements.lock
.venv/bin/python -m pip check
```

3. 检查导入，再使用这个准确解释器打开程序：

```sh
.venv/bin/python -c 'import caproto, numpy, PySide6; print("Runtime imports OK")'
.venv/bin/python -B -m epics_lab doctor
.venv/bin/python -B -m epics_lab.studio
```

4. 需要让 shell 启动器使用同一环境时，从发布目录执行：

```sh
EPICS_LAB_PYTHON="$PWD/.venv/bin/python" ./Start_Lab_Studio.command
```

不要从其他电脑复制虚拟环境，在新位置按照锁文件重新创建。命令方式依据 [Python 3.12 venv 文档](https://docs.python.org/3.12/library/venv.html) 与 [pip requirements 文档](https://pip.pypa.io/en/stable/reference/requirements-file-format/)。

本机的新独立环境已有检查；Windows、Linux、Raspberry Pi和新用户验收仍需各自记录。文档导出依赖额外写作工具链，运行Studio不需要它们。

## 2 安装与环境排错

新的 Python 3.12 环境应与现有 PyQt 应用分开。本版本依赖锁定文件是测试版本的依据。计算机已安装 Python 3.12 时，可按以下方式建立环境：

```sh
python3.12 -m venv .venv
source .venv/bin/activate
PIP_CACHE_DIR="$PWD/.runtime/pip-cache" TMPDIR="$PWD/.runtime/install-tmp" python -m pip install -r requirements.lock
python -m epics_lab doctor
```

安装依赖可能需要网络。复制虚拟环境不等于可移植安装器，应使用软件包和依赖记录在接收方计算机建立环境。本地启动助手可选择已安装的兼容环境，但不能把作者环境当作可移植发行包的一部分。

若无法导入 caproto，用启动程序的同一个 Python 检查导入。若桌面依赖缺失，终端 IOC 与记录器仍可分别测试。若找不到 PV，确认 IOC 已运行、模式为 SIM、回环地址和端口一致，并关闭自动外部发现。进程在运行不能证明 PV 通信成功，应读取已知 PV。

出现陈旧或失联状态时，检查 `QUALITY`、`CONNECTED`、`AGE`、`TIMESTAMP`、`ERROR:CODE`、`ERROR:TEXT`，先确认模拟故障选择，再检查网络配置。无法记录时，选择已存在且可写的项目目录、检查空间并保存错误信息，不能静默丢弃失败记录。

macOS 是首个验证目标。实际测试的系统与运行时以当前验证记录为准。Linux、Pi、Windows 应有独立安装与流程记录，才能声明已测试。

## 来源与更新记录

手册 ID：`installation`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/content/HANDBOOK_EN.md`
- `docs/content/HANDBOOK_ZH.md`
- `docs/content/STUDIO_SETUP_EN.md`
- `docs/content/STUDIO_SETUP_ZH.md`
- `manuals/overrides/installation_EN.md`
- `manuals/overrides/installation_ZH.md`
- `tools/manual_content.py`
- `tools/merge_manual_catalogues.py`
