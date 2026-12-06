# 复现与继续工作指南

在发布目录运行。`../../runtime/py312/bin/python -B` 是已验证的所有者解释器。朋友使用已安装Python 3.12环境和 `requirements.lock`；模拟器不依赖作者Downloads路径。

1. 运行 `python -m epics_lab doctor` 和 `python -m epics_lab validate-config examples/sim.json`。
2. 运行 `python -m unittest discover -s tests -v`，检查模型、运行包、生命周期和离线适配器。
3. 关闭已有训练实例。运行 `python tools/validate_integration.py`，验证本实例拥有的本机IOC/客户端。程序创建新的日期证据目录，并关闭自己启动的IOC和repeater。
4. 在图形macOS会话运行 `python tools/validate_desktop.py`。这属于程序化原生Qt流程证据，不能视为无指导的新用户证据。
5. 使用Pandoc、XeLaTeX及文档创作运行时执行 `python tools/build_docs.py --formats md,html,tex,docx,pdf`。只重建一种导出语言时添加 `--export-languages en` 或 `zh`；两种语言的可编辑内容仍生成。新字节渲染检查后才能复用视觉审查结论。
6. 运行 `python tools/validate_docs.py`，检查全案例覆盖、链接、语言切换目标、隐私及输出哈希；该程序不能证明浏览器外观。
7. 保留绑定最终文件哈希的视觉记录。项目内DOCX渲染器和Fontconfig方法见 `evidence/tools/`；完整渲染前先用小型中文样稿检查字形。全页联系表检查与抽取代表页原始分辨率检查属于不同范围。
8. 最终证据就绪后，在所有者完整包运行 `python tools/compile_release_status.py`、`python tools/package_release.py`、`python tools/validate_portable.py`。解压检查复用已验证运行时；全新安装依赖必须另行记录。

本机网站预览应提供整个发布根目录：`python -m http.server 8768 --bind 127.0.0.1 --directory .`，然后打开 `http://127.0.0.1:8768/site/index.html`。只提供 `site/` 会使旁边手册目录的下载URL失效。网站仅使用本地资源，没有实物写控制。保留4GiB存储余量及旧证据。朋友压缩包不包含环境、厂商原始资料和渲染QA图片。

后续按明确缺口继续：逐案例帧、时序、校准等穷尽情景，新用户计时，另一台电脑和其他平台安装，然后核实首块板、一个输入和一个低能量输出。B9真实协议驱动及扫描/studio适配器按精确型号和能力契约推进，离线模型通过不能完成这些接口的调试验收。
