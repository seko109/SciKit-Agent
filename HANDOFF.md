# SciKit-Agent 会话交接

2026-12-26 · main · W01-D3 已在 macOS 验收，当前 W01-D4。详见[开发进度](PROGRESS.md)。

## 换设备后

按[协作约定](AGENTS.md)同步并激活本机虚拟环境，在根目录运行 `python -m pytest -q`。macOS 已通过 7 项测试，Windows 待复现。仅使用合成数据。

## D4 第一步

本人主写，助手提供小提示并验证。按[手册第 03 节](ResearchPilot.md)用页面记录中的 `raw_text` 做字符串查找，命中时保留原记录的 `pdf_page` 并返回上下文。

已在临时三页样本中验证 `str.find()` 对 BETA 返回 -1、0、-1，对 DELTA 全部返回 -1。注意 0 是命中字符串开头，-1 才是未找到。下一步由本人在 `researchpilot/search.py` 编写查找函数，验证 BETA 只命中第 2 页，DELTA 返回空列表。检索代码尚未实现。
