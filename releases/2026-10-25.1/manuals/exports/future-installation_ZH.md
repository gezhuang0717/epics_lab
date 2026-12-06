# 从零建立未来EPICS实验室

Manual edition 2026-10-25.1. 本版为源审查后的未来集成指南。实际隔离测试、导出页面审查和实物调试属于不同证据类别。

## 先在这台Mac得到第一个结果

维护中的Python模拟器和传统EPICS Base IOC属于两个独立环境。通过`Start_Lab_Studio.command`运行完整电源/真空/温度实验、保存并重开报告。下方原生从零检查使用已安装EPICS工具验证新编写的小型IOC，不启动任何导入服务器。

[第一次模拟实验](<start-here_ZH.md>) · [Python模拟器安装](<installation_ZH.md>)

## 运行有限的原生从零检查

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/validate_zero1.py
```

运行后阅读`integration/evidence/ZERO1_IOC_CHECK.json`。只有实际状态及列明观察才能证明通过。脚本须管理并关闭自己的本地IOC/客户端，使用替换命名空间和回环网络，实物设备保持断开。

当前保存凭据状态：`PASS`. 复用证据前检查测试范围；新编写演示不证明12个旧设备族已构建或可控制真实仪器。

[ZERO1_IOC_CHECK.json](<../../integration/evidence/ZERO1_IOC_CHECK.json>)

## 原生示例：操作及预期观察

以下为保存PASS凭据中的软件观察，不是实物电气输出测量。

[打开已保存原生示例报告](<../../integration/evidence/zero1-20261025-160045-196727/report.html>)

| 步骤 | 数值或文件 | 含义 |
|---|---|---|
| 命名空间 | TRAIN:SIM:ZERO1: | 仅新编写的本地教学记录 |
| 非活动启动 | ENABLE=0、REQUEST=0、ACK=0 | 没有使能输出 |
| 禁用时请求 | 禁用时请求5V -\> ACK 0 V | 请求与确认保持分开 |
| 显式使能 | ENABLE=1 -\> ACK 5 V | ACK是计算回显，不是电压测量 |
| 原生驱动限值 | 请求31V -\> REQUEST 10 V | 原生ao驱动限值钳制软件请求 |
| STOP | STOP请求 -\> ENABLE 0、ACK 0 | STOP撤销软件许可 |
| 重启 | REQUEST 0、ENABLE 0、ACK 0 | 不重放请求或使能 |
| 保存结果 | events.csv、report.html及receipt.json | 已检查CSV重开 |
| 所有权 | 端口6264/6265及所属子进程释放 | 已检查资源冲突及清理 |

## 软件版本及支持边界

已安装Mac EPICS工具链保留，并与未来Linux构建选择独立测试；其二进制架构和版本记录在凭据中。学习时不要覆盖。下列源码引用已按正式仓库核实，这证明身份，不证明相互构建兼容性或Linux已安装完成。

[SOFTWARE_LOCK.json](<../../integration/SOFTWARE_LOCK.json>)

已安装Mac工具：Base 7.0.5，架构darwin-x86。本地路径保留在安装记录，必要时把EPICS_BASE设为所选现有安装。

| 仓库 | 标签 | 提交前缀 | 参考 |
|---|---|---|---|
| epics-base/epics-base | R7.0.10 | bf11a0c31c919ba8 | [official source](https://github.com/epics-base/epics-base/tree/R7.0.10) |
| epics-modules/asyn | R4-46 | 76f6164757d54b0b | [official source](https://github.com/epics-modules/asyn/tree/R4-46) |
| epics-modules/modbus | R3-4 | 4a1276b0efa6f378 | [official source](https://github.com/epics-modules/modbus/tree/R3-4) |
| paulscherrerinstitute/StreamDevice | 2.8.26 | 668d1d525509604a | [official source](https://github.com/paulscherrerinstitute/StreamDevice/tree/2.8.26) |

下方命令在克隆后核实完整提交。标签是选定候选，组合驱动栈尚未经构建测试。

## 构建未来Linux IOC环境

准确下载/构建命令按已核实软件锁。本Linux路线是文档流程，不是本版本已执行的Linux构建。

```sh
set -euo pipefail
# Run in the project release directory on the chosen Linux host.
sudo apt-get update
sudo apt-get install build-essential perl git libreadline-dev
export EPICS_FUTURE_ROOT="$PWD/integration/native-build"
mkdir -p "$EPICS_FUTURE_ROOT/logs"
git clone --recursive --branch R7.0.10 https://github.com/epics-base/epics-base.git \
  "$EPICS_FUTURE_ROOT/base"
test "$(git -C "$EPICS_FUTURE_ROOT/base" rev-parse HEAD)" = \
  "bf11a0c31c919ba85ba2e23b72bcf0b5f9f62e77"
git -C "$EPICS_FUTURE_ROOT/base" submodule update --init --recursive
git clone --recursive --branch R4-46 https://github.com/epics-modules/asyn.git \
  "$EPICS_FUTURE_ROOT/asyn"
test "$(git -C "$EPICS_FUTURE_ROOT/asyn" rev-parse HEAD)" = \
  "76f6164757d54b0b7dae22a911fe78fd20a95525"
git -C "$EPICS_FUTURE_ROOT/asyn" submodule update --init --recursive
git clone --recursive --branch R3-4 https://github.com/epics-modules/modbus.git \
  "$EPICS_FUTURE_ROOT/modbus"
test "$(git -C "$EPICS_FUTURE_ROOT/modbus" rev-parse HEAD)" = \
  "4a1276b0efa6f378a6dcbe58a10a1d73a44c7ed3"
git -C "$EPICS_FUTURE_ROOT/modbus" submodule update --init --recursive
git clone --recursive --branch 2.8.26 https://github.com/paulscherrerinstitute/StreamDevice.git \
  "$EPICS_FUTURE_ROOT/stream"
test "$(git -C "$EPICS_FUTURE_ROOT/stream" rev-parse HEAD)" = \
  "668d1d525509604ab4ccd7382022dfb469c99841"
git -C "$EPICS_FUTURE_ROOT/stream" submodule update --init --recursive
make -C "$EPICS_FUTURE_ROOT/base" -j2 2>&1 | tee "$EPICS_FUTURE_ROOT/logs/base.log"
make -C "$EPICS_FUTURE_ROOT/base" runtests 2>&1 | tee "$EPICS_FUTURE_ROOT/logs/base-tests.log"
export EPICS_BASE="$EPICS_FUTURE_ROOT/base"
export EPICS_HOST_ARCH="$("$EPICS_BASE/startup/EpicsHostArch")"
export PATH="$EPICS_BASE/bin/$EPICS_HOST_ARCH:$PATH"
printf 'EPICS_BASE=%s\n' \
  "$EPICS_BASE" > "$EPICS_FUTURE_ROOT/asyn/configure/RELEASE.local"
make -C "$EPICS_FUTURE_ROOT/asyn" -j2 2>&1 | tee "$EPICS_FUTURE_ROOT/logs/asyn.log"
printf 'EPICS_BASE=%s\nASYN=%s\n' \
  "$EPICS_BASE" "$EPICS_FUTURE_ROOT/asyn" \
  > "$EPICS_FUTURE_ROOT/modbus/configure/RELEASE.local"
make -C "$EPICS_FUTURE_ROOT/modbus" -j2 2>&1 | tee "$EPICS_FUTURE_ROOT/logs/modbus.log"
printf 'EPICS_BASE=%s\nASYN=%s\nCALC=\nPCRE=\n' \
  "$EPICS_BASE" "$EPICS_FUTURE_ROOT/asyn" \
  > "$EPICS_FUTURE_ROOT/stream/configure/RELEASE.local"
make -C "$EPICS_FUTURE_ROOT/stream" -j2 2>&1 | tee "$EPICS_FUTURE_ROOT/logs/stream.log"
```

每次构建前检查configure/RELEASE.local或文档规定的覆盖文件，设置EPICS_BASE为所选Base目录，依赖模块ASYN为所选asyn构建顶层。仅当本族需要时安装calc、autosave、seq、PCRE或厂商SDK等可选支持。保留源包哈希、标签/提交、编译器/架构和构建日志。旧Modbus数值类型必须按版本解释后再用。

## 建立第一个隔离应用

使用所选Base的makeBaseApp.pl建立示例应用，再明确编辑configure/RELEASE.local及应用Makefile/DBD，保持单独构建asyn/modbus/StreamDevice的准确路径。先仅加载新编写只读夹具数据库；旧st.cmd、shell包含、数值恢复文件或网络端点都不是安装测试。

IOC二进制需要正确DBD注册及链接库，仅在RELEASE写ASYN或MODBUS不会注册命令。串口/TCP协议需设置STREAM_PROTOCOL_PATH并绑定已定义asyn总线；Modbus需配置传输、interpose层及选定功能/地址块。

```sh
mkdir -p integration/native-build/firstIOC
cd integration/native-build/firstIOC
"$EPICS_FUTURE_ROOT/base/bin/$EPICS_HOST_ARCH/makeBaseApp.pl" -t example firstIOC
"$EPICS_FUTURE_ROOT/base/bin/$EPICS_HOST_ARCH/makeBaseApp.pl" -i -t example firstIOC
```

以上命令依赖前文已建立的Base路径及EPICS_HOST_ARCH。生成示例I/O保持本地，与实物断开。

## 使用正确Modbus和StreamDevice约定

Modbus启动链为`drvAsynIPPortConfigure → modbusInterposeConfig → drvModbusAsynConfigure`。按准确设备核实功能码、PDU零基地址、数量、符号、字节/字序和比例；链接使用正式`@asyn`/`@asynMask`接口，不能以虚构READ/COIL_WRITE后缀替代。

StreamDevice以`out`发送、`in`解析；例如*OPC?必须发出后再解析正式回复。保留具体型号的ACK/ENQ或二进制报文。仅选协议而未绑定总线是不完整配置。请求、设备确认及独立测量必须区分。

## 有序引入全部十二个旧设备族

全部指定设备族均有独立安装、源、连接及验收指南：

- [mrtof_pressure](<server-mrtof_pressure_ZH.md>)
- [spigrf](<server-spigrf_ZH.md>)
- [traprf](<server-traprf_ZH.md>)
- [teslameter](<server-teslameter_ZH.md>)
- [wago_collinear](<server-wago_collinear_ZH.md>)
- [wago_collinear_hammer](<server-wago_collinear_hammer_ZH.md>)
- [wago_cooler](<server-wago_cooler_ZH.md>)
- [wago_frontend](<server-wago_frontend_ZH.md>)
- [wago_igisol_gas_recycling](<server-wago_igisol_gas_recycling_ZH.md>)
- [wago_mrtof](<server-wago_mrtof_ZH.md>)
- [wago_trap](<server-wago_trap_ZH.md>)
- [wago_vertical](<server-wago_vertical_ZH.md>)

先使用源目录及宏展开凭据。按记录哈希恢复19个全局模板候选及HPRF源码候选，不盲目替换整树。当前清单保留历史版本和阻塞依赖。只有本族本地IOC/客户端运行才能关闭其软件集成关卡，只有连接设备测量才能关闭实物验收。

## 连接一个实物设备

清点准确设备/控制器/端子版本及按顺序的过程映像。接线表填写供电、信号范围/方向、针脚标签、公共端/屏蔽、隔离、驱动/负载及独立反馈。以一个已知输入和一个低能模拟输出开始。默认仍为模拟，实物调试是显式禁用配置。

先读取身份/状态并比较已知参考点，测试无效/过期/断连，再显式使能一个有限输出。验证STOP、超时、重启和重开不重放，保存原始采样/命令、配置/源哈希、容差及操作观察。不得把未经核实40001映射、普通安全许可记录或初值为真的软件互锁直接用于实物。

[CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>) · [附条件BOM及官方链接](<purchasing_ZH.md>)

## 排障及尚未测试内容

未知IOC命令通常表示二进制缺少驱动注册/DBD/库，不是需要换IP。缺模板是依赖问题，按准确恢复候选检查宏。数值错误先查原始值/状态/单位，再改校准。重复PV或共享传输需唯一所有者。超时/过期禁止新的依赖请求，绝不自动重使能。

Mac原生演示成功不能认证新Linux构建、所有旧IOC、VISA后端、真实串口/RF/Modbus传输或实物安全。这些分别保留待定/阻塞状态，并保留旧正常版本。

## 来源与更新记录

Manual ID: `future-installation`. 完整输入和SHA-256见集成手册目录；源码、依赖或证据变化后重新生成。

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)
