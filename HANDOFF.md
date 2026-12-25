# SciKit-Agent 会话交接

2026-12-26 · main · W01-D2 已完成，当前 W01-D3。详见[开发进度](PROGRESS.md)。

## 换设备后

按[协作约定](AGENTS.md)同步并激活本机虚拟环境，在根目录运行 `python -m pytest -q`。macOS 已通过两项测试，Windows 尚待复现。测试自行生成样本，无需真实论文。

## D3 已观察到的行为

用临时合成样本直接调用 `read_pages()`，未改动核心代码。

- 不存在的路径触发 `pymupdf.FileNotFoundError`，本机内置同名异常无法捕获它。
- 损坏文件触发 `pymupdf.FileDataError`。需要密码的 PDF 在遍历时触发 `ValueError`。
- 三页中第二页空白时，原文为空字符串，第三页 GAMMA 的物理页号仍为 3。

## 接下来只做 D3

本人主写，先在 `tests/test_pdf_reader.py` 用 `tmp_path` 和 `pytest.raises` 验证缺失路径，再由命令行入口给出易读提示和非零退出码。随后覆盖加密、损坏和空白页。以上诊断与回归测试尚未实现。
