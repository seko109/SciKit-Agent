# SciKit-Agent 会话交接

2026-12-25 · `main` · W01-D1 已在 macOS 通过，下一项 W01-D2 尚未开始。详见[开发进度](PROGRESS.md)。

## 换设备后先复现 D1

按[协作约定](AGENTS.md)核对分支和同步状态。在根目录选择本机项目虚拟环境，确认可导入 pymupdf 和 pytest。激活后运行以下命令。

```sh
python -m pytest -q
python scripts/generate_demo.py
python -m researchpilot data/demo.pdf
```

预期 1 项测试通过，命令行依次显示第 1 至 3 页的 ALPHA、BETA、GAMMA。生成脚本会写入 `data/demo.pdf`，先确认该路径未存放需保留的文件。样本和虚拟环境不随 Git 同步。Windows 复现结果待记录。

## 下一次开发

本人主写，助手提供提示和审查。确认继续 W01-D2 后，先讨论如何将 `read_pages()` 返回的每条字典写为一行 JSON。读回时核对页数和原始文字，保留换行符。暂不推进后续任务。
