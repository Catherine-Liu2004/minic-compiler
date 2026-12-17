# 03 C1：变量作用域与语义检查

负责人：C；必须先完成阶段 02。

## 本包文件

- `minic/__init__.py`
- `minic/semantic.py`

## 本人验证

在目标仓库根目录执行：

```powershell
docker compose run --rm -T compiler stage 3
```

预期末尾为 `STAGE 03: PASS`。Docker 镜像初次由 A 构建；依赖未变无需每包重建。

本轮职责、接口、追踪样例和问答见 `doc/team/C.md`。
