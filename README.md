# AI_Agent | AI 复合型学习与智能体工程仓库

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.13%2B-blue.svg?logo=python&logoColor=white)](https://www.python.org/)
[![uv](https://img.shields.io/badge/Package_Manager-uv-blueviolet.svg)](https://github.com/astral-sh/uv)
[![Ruff](https://img.shields.io/badge/Linter-Ruff-261230.svg?logo=ruff)](https://docs.astral.sh/ruff/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.x-EE4C2C.svg?logo=pytorch&logoColor=white)](https://pytorch.org/)
[![Datawhale](https://img.shields.io/badge/Ecosystem-Datawhale-orange.svg)](https://github.com/datawhalechina)

**面向深造科研与前沿 AI 工程（机器学习 / 深度学习 / 大模型 / Agent）的自学总控仓库**

[学习路线图](docs/Learning_plan.md) • [阶段索引](#阶段进度与仓库索引) • [工程指南](docs/guides/) • [快速开始](#快速开始)

</div>

---

## 项目定位与仓库架构原则

本仓库围绕 **“数理算法上限 + 敏捷工程落地”** 的 T 型能力模型组织，并遵循**精简优先**的仓库划分原则：

1. **轻量阶段与通用资产收口本仓**：学习路线图、开发工具指南，以及轻量级阶段代码（如 Phase 0 工具箱、后续轻量 Demo）统一维护在 `AI_Agent` 内，避免大量零散小仓库和脆弱的 Git Submodule 关联。
2. **大型专题独立建库并统一索引**：体量较大、包含系统笔记与大量实验代码的阶段单独成库，例如 Phase 1 机器学习专题已独立维护在 [`Equinox-HHan/Machine_Learning`](https://github.com/Equinox-HHan/Machine_Learning)。
3. **聚焦 Python + AI 主线**：历史静态前端 `.html` / `.css` 文件及相关语法文档已全部清理，交互原型与服务化统一走 Python 技术栈（Streamlit + FastAPI）。

---

## 仓库目录结构

```text
AI_Agent/
├── README.md                                  # 仓库总览、阶段索引与快速上手
├── pyproject.toml                             # 项目元数据、依赖管理与 Ruff 规则
├── uv.lock                                    # uv 依赖锁定文件
├── .python-version                            # Python 3.13 版本锁定
├── .gitignore                                 # Python / PyTorch / AI 工程忽略规则
├── docs/
│   ├── Learning_plan.md                       # 30 周 AI 复合型成长路线图
│   └── guides/                                # 工程化速查指南
│       ├── modern_python_and_uv_guide.md      # Python 3.12+ 与 uv 包管理指南
│       ├── python_oop_and_typing_guide.md     # 面向对象、魔术方法与类型系统
│       ├── python_decorators_and_functional_guide.md  # 闭包与生产级装饰器实战
│       ├── python_async_programming_guide.md  # asyncio 异步协程与 TaskGroup 并发
│       ├── phase0_week1_hands_on_project.md   # Phase 0 工具箱动手实战手册
│       ├── git_workflow_guide.md              # Git 与 GitHub 规范工作流
│       ├── shell_basics_guide.md              # Bash / PowerShell 与 GPU 常用命令
│       └── markdown_syntax_guide.md           # Markdown / Mermaid / LaTeX 排版规范
├── phases/
│   └── phase0_toolkit/                        # Phase 0 现代 Python 工具箱（原 phase0 合并迁入）
│       ├── __init__.py                        # 对外公共 API 导出
│       ├── decorators.py                      # 泛型高精度计时 @timer 与指数退避 @retry
│       ├── data_batch.py                      # 容器协议泛型样本批 Sample[T] / DataBatch[T]
│       ├── async_runner.py                    # 基于 asyncio.TaskGroup 的异步并发调度器
│       └── __main__.py                        # Rich 终端综合演示入口
└── tests/
    └── test_phase0_toolkit.py                 # Phase 0 核心模块单元测试
```

---

## 阶段进度与仓库索引

完整周度安排与参考资料见 [`docs/Learning_plan.md`](docs/Learning_plan.md)：

| 阶段 | 核心主题 | 状态 | 代码与资料位置 |
| :--- | :--- | :--- | :--- |
| **Phase 0** | 现代工程师工具箱（Python 3.13 / `uv` / Shell / Git） | 已完成 | 本仓库 [`phases/phase0_toolkit/`](phases/phase0_toolkit/) |
| **Phase 1** | 机器学习理论底座（周志华《西瓜书》+《南瓜书》+ 实验） | 已学完 / 复习中 | 独立仓库 [`Equinox-HHan/Machine_Learning`](https://github.com/Equinox-HHan/Machine_Learning) |
| **Phase 2** | 深度学习与 PyTorch 核心（`thorough-pytorch`） | 规划中 | 本仓库 `phases/` 或独立仓库 |
| **Phase 3** | Streamlit 极速原型与 FastAPI 服务化 | 规划中 | 本仓库 `phases/` |
| **Phase 4** | Transformer 统一架构与大模型底层（`base-llm` / `happy-llm` / CS336 讲义 & A1） | 规划中 | 视体量独立建库 |
| **Phase 5** | 智能体 Agent 与复合系统（`tiny-universe` / `hello-agents` / MCP） | 规划中 | 本仓库 `phases/` 或独立仓库 |
| **Phase 6** | 毕业级标杆作品集与开源交付 | 规划中 | 独立仓库 |

---

## 工程指南索引 (`docs/guides/`)

### Python 与 Phase 0 实战
| 文档 | 核心内容 |
| :--- | :--- |
| [`modern_python_and_uv_guide.md`](docs/guides/modern_python_and_uv_guide.md) | `uv` 虚拟环境与依赖管理、`pyproject.toml` 规范与开发配置 |
| [`python_oop_and_typing_guide.md`](docs/guides/python_oop_and_typing_guide.md) | 魔术方法（`__len__`/`__getitem__`/`__iter__`）、泛型与 Type Hints |
| [`python_decorators_and_functional_guide.md`](docs/guides/python_decorators_and_functional_guide.md) | LEGB 作用域、闭包机制、`@functools.wraps` 与 `@timer` / `@retry` 实战 |
| [`python_async_programming_guide.md`](docs/guides/python_async_programming_guide.md) | 事件循环、`async/await`、`asyncio.TaskGroup` 结构化并发与避坑 |
| [`phase0_week1_hands_on_project.md`](docs/guides/phase0_week1_hands_on_project.md) | Phase 0 工具箱从零搭建指导手册（对应 [`phases/phase0_toolkit/`](phases/phase0_toolkit/)） |

### 通用工程工具
| 文档 | 核心内容 |
| :--- | :--- |
| [`git_workflow_guide.md`](docs/guides/git_workflow_guide.md) | Git 工作区原理、Conventional Commits、分支协作与 CI/CD 规范 |
| [`shell_basics_guide.md`](docs/guides/shell_basics_guide.md) | Bash / PowerShell 双栈对比、管道重定向、`nvidia-smi` GPU 监控与 WSL2 |
| [`markdown_syntax_guide.md`](docs/guides/markdown_syntax_guide.md) | GFM 排版、Mermaid 架构图、GitHub Alerts 与机器学习 LaTeX 公式 |

---

## 快速开始

本项目使用 [`uv`](https://github.com/astral-sh/uv) 管理 Python 环境与依赖：

```bash
# 1. 克隆仓库
git clone https://github.com/Equinox-HHan/AI_Agent.git
cd AI_Agent

# 2. 创建虚拟环境并同步依赖（含 Ruff 开发工具）
uv sync

# 3. 运行 Phase 0 现代 Python 工具箱综合演示
uv run python -m phases.phase0_toolkit

# 4. 运行单元测试与代码规范检查
uv run python -m unittest discover -s tests -v
uv run ruff check .
```

---

## 致谢与参考生态

- **[Datawhale 开源社区](https://github.com/datawhalechina)**：`pumpkin-book`、`thorough-pytorch`、`base-llm`、`happy-llm`、`self-llm`、`tiny-universe`、`hello-agents`
- **[Stanford CS336](https://cs336.stanford.edu/)**：*Language Modeling from Scratch*（Phase 4 核心手搓实战与附录进阶路线参考）
- **[MIT The Missing Semester](https://missing.csail.mit.edu/)**：现代计算机工程工具链素养
- **License**：遵循 [MIT License](https://opensource.org/licenses/MIT) 开源协议。
