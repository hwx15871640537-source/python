# Copilot / AI agent instructions for this repository ✅

## 项目概览 (Big picture)
- 这是一个非常小的 Python 仓库：单个文件 `01.py`，目的看起来是实现一个“人力系统”（员工类型与薪资计算）的示例/原型。
- 当前仓库没有测试、依赖声明或 CI 配置；代码风格与实现不完全符合常见的 Python 约定（例如 `person` 类未正确实现 `__init__`）。

## 关键文件
- `01.py` — 主实现文件。发现示例：
  - 使用中文注释（保留即可），但类名和方法应遵循 PEP8（类名 `Person`，构造函数应为 `__init__`）。
  - 当前 `get_person_info` 未实现返回值。

## 可被 AI 代理立刻着手的具体任务 🔧
- 最小修复（high priority, low risk）:
  1. 将类名改为 `Person`（首字母大写）。
  2. 修复构造函数签名为 `def __init__(self, name: str, person_id: str):` 并保存属性。
  3. 实现 `get_person_info(self) -> dict` 返回可序列化的信息（例如 `{"name": self.name, "person_id": self.person_id}`）。
  4. 增加简单的示例或 `if __name__ == "__main__":` 演示用法。
- 新增测试（recommended）：
  - 在 `tests/test_person.py` 中添加对 `Person` 构造与 `get_person_info` 的单元测试，使用 `pytest`。
- 代码质量：
  - 使用 `black` 格式化，使用 `flake8` 做基本 lint 检查。

## 可执行命令（建议，仓库中无现成脚本）
- 创建虚拟环境（Windows PowerShell）:
  - `python -m venv .venv`
  - `.\.venv\Scripts\Activate.ps1`
- 安装开发依赖（示例）:
  - `pip install pytest black flake8`
- 运行测试:
  - `pytest -q`
- 格式化代码:
  - `black .`
- 静态检查:
  - `flake8 .`

## 代码风格与约定（在本 repo 中应采用）
- 文档/注释: 可以保留中文注释，但类/函数应有简短 docstring（中文或英文均可）。
- 类型提示: 新增 public API 时请添加类型注解（便于自动化推理与测试）。
- 命名: 遵循 PEP8；类名首字母大写（例如 `Person`），方法/变量使用 snake_case。

## 提交与 PR 指导（agent 应遵守）
- 每次改动应包含至少一个关联测试（若修改逻辑）；确保 `pytest` 通过。
- 运行 `black` 后再提交，确保格式一致。
- PR 描述需包含简短的“为什么”说明和变更要点。
- 示例 commit message: `fix(person): implement Person.__init__ and add tests`

## 不要做的事（明确限制）
- 不要在没有测试或示例的情况下大范围重构（因为没有 CI/coverage 掩护）。
- 不要假设存在额外模块或服务（仓库当前为单文件原型）。

---

如果你希望，我可以：
- 提交上面提到的最小修复并添加一个 `tests/test_person.py`；或
- 仅创建测试并把实现留给你复核。

请告诉我你偏好的下一步。