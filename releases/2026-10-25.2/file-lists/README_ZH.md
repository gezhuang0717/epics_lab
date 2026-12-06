# 项目文件地图

本次快照列出 `/Volumes/PSSD/codex/epics` 下 11,649 个文件、符号链接及其他非目录条目，包括隐藏文件、AppleDouble 元数据、运行环境依赖、历史版本、实验输出与证据。不跟随符号链接，不列目录本身，也不读取文件内容。仅排除本 `file-lists/` 输出子树，避免清单递归包含自身变化的输出。扫描错误及 UTC 扫描起止时间见 `INVENTORY_RECEIPT.json`；这是文件系统快照，不是原子备份。

| 文件 | 用途 |
| --- | --- |
| `ALL_PROJECT_FILES.csv` | 可筛选完整清单：项目相对路径、类型、字节数、UTC 修改时间、分组 |
| `ALL_PROJECT_FILES.txt` | 相同完整清单，使用制表符分隔的可读文本 |
| `CASE_SOURCE_DEVICE_PV_TEST_MANUAL.csv` | 全部 41 个标准案例：原笔记本、设备/接口、923 个 SIM PV、代码、继承的原生测试收据及独立中英文课程 |
| `INVENTORY_RECEIPT.json` | 范围、计数、自检、来源/输出哈希、扫描错误与空间余量 |

先读 .25.2 从零到一指南，再运行保留的 .23.3 `Start_First_Lesson.command`。`.23.3/epics_lab/` 是程序代码；`examples/` 是配置；`tests/` 与 `evidence/` 记录不同范围检查；`outputs/` 是保存结果；`docs/lessons/` 是各案例独立中英文课程；`runtime/` 是所有者 Mac 的环境。规划与旧发布版保留历史。未完成的 .25.1 手册库保留其独立范围。

案例矩阵重新核对已有 .23.3 收据绑定的代码哈希，不重新运行案例，也不重新计算原厂笔记本哈希。笔记本路径与已记录哈希来自来源清单。GPIO 数值仅作源码参考，不是已批准的实物接线。实物验收及其他电脑的全新安装仍未验证。

| 项目分组 | 条目数 |
| --- | ---: |
| `00_START_HERE.app` | 2 |
| `beginner-supplements` | 101 |
| `planning` | 30 |
| `project-root` | 8 |
| `releases` | 6,353 |
| `runtime` | 5,155 |

在项目根目录重新生成：

```sh
runtime/py312/bin/python -B releases/2026-10-25.2/tools/build_file_lists.py
```
