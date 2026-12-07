# pairwise-auth-refresh-singleflight

## 领域

应用开发

## 主题

登录态刷新与并发请求重放

## 说明

刷新按单飞、重放按队列、失败按统一登出。

## 目录

- `desktop/__init__.py`
- `desktop/authrefresh.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_authrefresh.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
