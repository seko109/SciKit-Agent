# SciKit-Agent 开发进度

2026-12-25 · **W01-D1 已在 macOS 验收，W01-D2 尚未开始。**

## 已实现

- `researchpilot/pdf_reader.py` 中的 `read_pages(path)` 逐页返回记录，保留原始文字。物理页码从 1 开始，`paper_id` 暂用 `demo`，印刷页码暂为 `None`。
- `researchpilot/__main__.py` 从命令行接收 PDF 路径，仅在显示时去除首尾空白。
- `scripts/generate_demo.py` 生成三页演示样本。自动化测试独立生成两页临时样本，`pytest.ini` 指定测试目录和导入路径。

## 已验证

macOS 项目解释器 `./.venv/bin/python`，Python 3.11.18、PyMuPDF 2.3、pytest 9.2.0。

- `python -m pytest -q` 通过 1 项测试，出现 5 条弃用警告。断言覆盖记录数、物理页号、文字顺序和无串页。
- 在临时目录生成并读取三页合成 PDF，输出依次为 `Page1: ALPHA`、`Page2: BETA`、`Page3: GAMMA`。新增第三页无需修改读取函数。
- 易错点：`sys.argv[0]` 是程序入口，用户提供的路径在 `sys.argv[1]`。列表索引 0 对应物理页 1。

## 待验证与计划

- Windows 此前仅核实 Python 3.11.3 和 Node.js 24.18.0，尚未验证本次拉取、虚拟环境及测试。扫描件、复杂排版未验证。
- 下一项为 W01-D2，计划按页写入 UTF-8 的 `pages.jsonl`，读回核对页数和原文。详见[交接记录](HANDOFF.md)。
