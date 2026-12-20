# 11 C3：编译器驱动与 clang 后端集成

负责人：C；必须先完成阶段 10。

## 本包文件

- `minic/__main__.py`
- `minic/backend.py`
- `minic/diagnostics.py`
- `minic/frontend.py`
- `scripts/demo.sh`
- `tests/test_backend.py`
- `tests/test_irgen.py`
- `tests/test_semantic.py`
- `tests/test_minic_frontend.py`
- `examples/demo.mc`

## 本人验证

在目标仓库根目录执行：

```powershell
docker compose run --rm -T compiler stage 11
```

预期末尾为 `STAGE 11: PASS`。Docker 镜像初次由 A 构建；依赖未变无需每包重建。

本轮职责、接口、追踪样例和问答见 `doc/team/C.md`。

## 提交建议

先拉取上一位成员的提交，确认工作区干净；应用本包、理解并验证后再由 C 本人提交。
建议说明：`C3: 编译器驱动与 clang 后端集成（基于既有实现整合）`。不自动设置 Git 身份、不自动提交。

B3 后前端完整可用，C3 后编译器完整可用，D3 做全量测试；早期阶段只验证自己的能力。
