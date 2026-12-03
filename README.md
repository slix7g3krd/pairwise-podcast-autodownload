# pairwise-podcast-autodownload

## 领域

应用开发

## 主题

播客订阅与自动下载

## 说明

去重按稳定标识、续传按已落盘字节、清理按占用保护。

## 目录

- `mobile/__init__.py`
- `mobile/podcastdl.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_podcastdl.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
