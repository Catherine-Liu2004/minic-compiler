# 08 D2：容器测试、编译和产物运行入口

负责人：D；前置阶段：07 (C2)。

## 本阶段文件

- `scripts/container.py`

## 验证方式

在仓库根目录执行：

```bash
docker compose run --rm -T compiler stage 8
# 或本机 Python：
python3 scripts/stage_check.py 8
```

预期末尾输出 `STAGE 08: PASS`。

本轮职责、接口与说明见 `doc/team/D.md`。
