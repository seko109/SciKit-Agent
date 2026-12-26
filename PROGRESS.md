# SciKit-Agent 开发进度

2026-12-26 · **W01-D1 至 D3 已在 macOS 验收。D4 正在学习字符串查找，尚未实现检索函数。**

## 已实现

- `researchpilot/pdf_reader.py` 中的 `read_pages(path)` 逐页返回记录，保留原始文字。物理页码从 1 开始，`paper_id` 暂用 `demo`，印刷页码暂为 `None`。
- `researchpilot/__main__.py` 从命令行接收 PDF 路径，仅在显示时去除首尾空白。
- `scripts/generate_demo.py` 生成三页演示样本。自动化测试独立生成两页临时样本，`pytest.ini` 指定测试目录和导入路径。
- `researchpilot/jsonl_io.py` 的 `write_pages()` 将每页字典写为一行 UTF-8 JSON，`load_pages()` 逐行还原列表。
- D3 读取前检查 `doc.needs_pass`，需要密码时抛出 `PermissionError`。命令行分类提示缺失、损坏和访问受限。合成脚本支持自定义页面和密码，拒绝空列表与空字符串密码。

## 已验证

macOS 项目解释器 `./.venv/bin/python`，Python 3.11.18、PyMuPDF 2.3、pytest 9.2.0。
- `python -m pytest -q` 通过 7 项测试，出现 5 条弃用警告。断言覆盖记录数、物理页号、文字顺序和无串页。
- 在临时目录生成并读取三页合成 PDF，输出依次为 `Page1: ALPHA`、`Page2: BETA`、`Page3: GAMMA`。新增第三页无需修改读取函数。
- 易错点：`sys.argv[0]` 是程序入口，用户提供的路径在 `sys.argv[1]`。列表索引 0 对应物理页 1。
- D2 的 `tests/test_jsonl_io.py` 检查行数、逐行解析为字典和往返相等，覆盖中文、λ 和原文换行。另在临时目录将三页合成 PDF 提取、写入并读回，逐行独立解析结果及完整列表均与原记录一致。
- D3 回归测试覆盖缺失、损坏、需要密码、保留空白页号和空列表校验。另用临时样本验证两个空密码参数均单独报错，正常命令退出码为 0，三类错误均仅向 stderr 输出一条提示并以 1 退出。

## 待验证与计划

- Windows 此前仅核实 Python 3.11.3 和 Node.js 24.18.0，尚未验证本次拉取、虚拟环境及测试。扫描件、复杂排版未验证。
- D4 计划按关键词返回物理页码和上下文。BETA 只命中第 2 页，缺失词返回空列表。详见[交接记录](HANDOFF.md)。
