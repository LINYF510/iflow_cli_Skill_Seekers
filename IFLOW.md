# Skill Seekers - iFlow 项目上下文

## 📋 项目概述

**Skill Seekers** 是一个自动化 Python 工具，可以将文档网站、GitHub 仓库和 PDF 文件转换为 Claude AI 技能包。该项目提供统一的 CLI 接口和 MCP 服务器集成，能够在 20-40 分钟内生成生产就绪的 Claude 技能包。

### 核心功能

- **文档抓取**：从任何文档网站自动提取内容，支持 llms.txt 检测（10倍速度提升）
- **GitHub 仓库分析**：深度代码分析（AST 解析），提取 API、类、函数等
- **PDF 处理**：从 PDF 文件提取文本、代码、表格和图片，支持 OCR
- **统一多源抓取**（v2.0+）：合并文档、GitHub 和 PDF 多个来源，自动检测冲突
- **AI 增强**：使用 Claude Code 本地增强或 API 增强生成高质量 SKILL.md
- **MCP 集成**：与 Claude Code 自然语言交互，提供 9 个 MCP 工具

### 主要技术栈

- **语言**：Python 3.10+
- **核心库**：
  - `requests` + `beautifulsoup4`：网页抓取
  - `PyGithub`：GitHub API 交互
  - `PyMuPDF` + `Pillow` + `pytesseract`：PDF 处理
  - `mcp` + `httpx`：MCP 服务器
- **测试**：pytest（427 个测试全部通过）
- **打包**：setuptools，已发布到 PyPI

### 项目版本

当前版本：**2.1.1**

---

## 🏗️ 项目架构

### 目录结构

```
Skill_Seekers/
├── src/skill_seekers/
│   ├── cli/                      # CLI 工具模块
│   │   ├── main.py              # 统一 CLI 入口（skill-seekers 命令）
│   │   ├── doc_scraper.py       # 文档抓取器
│   │   ├── github_scraper.py    # GitHub 仓库抓取器
│   │   ├── pdf_scraper.py       # PDF 提取器
│   │   ├── unified_scraper.py   # 统一多源抓取器（v2.0+）
│   │   ├── enhance_skill_local.py  # 本地 AI 增强（无需 API key）
│   │   ├── package_skill.py     # 技能打包工具
│   │   ├── upload_skill.py      # 上传到 Claude
│   │   ├── estimate_pages.py    # 页面数量估算
│   │   ├── config_validator.py  # 配置验证
│   │   ├── code_analyzer.py     # 代码 AST 分析
│   │   ├── conflict_detector.py # 冲突检测（文档 vs 代码）
│   │   └── merge_sources.py     # 多源合并策略
│   └── mcp/                     # MCP 服务器
│       ├── server.py            # MCP 服务器实现（9 个工具）
│       └── tools/               # MCP 工具定义
├── configs/                     # 预设配置文件（24 个框架）
│   ├── react.json              # React 文档配置
│   ├── django.json             # Django 文档配置
│   ├── react_unified.json      # React 统一配置（文档+GitHub）
│   └── ...                     # 更多框架配置
├── tests/                       # 测试套件（427 个测试）
├── docs/                        # 详细文档
│   ├── MCP_SETUP.md            # MCP 设置指南
│   ├── UNIFIED_SCRAPING.md     # 统一抓取指南
│   ├── LARGE_DOCUMENTATION.md  # 大型文档处理
│   └── ...
├── pyproject.toml              # 项目配置和依赖
├── requirements.txt            # Python 依赖
└── output/                     # 生成的技能包（git 忽略）
```

### 数据流

```
配置文件 (configs/*.json)
    ↓
统一 CLI / MCP 服务器
    ↓
抓取器（文档/GitHub/PDF）
    ↓
原始数据 (output/{name}_data/)
    ↓
冲突检测（如果是统一模式）
    ↓
智能合并（rule-based 或 claude-enhanced）
    ↓
技能构建器
    ↓
技能目录 (output/{name}/)
    ├── SKILL.md              # 主技能文件
    └── references/           # 分类参考文档
    ↓
AI 增强（可选）
    ↓
打包器
    ↓
技能 .zip 文件 (output/{name}.zip)
    ↓
上传到 Claude
```

---

## 🚀 构建和运行

### 安装

#### 方法 1：从 PyPI 安装（推荐）

```bash
pip install skill-seekers
```

#### 方法 2：从源代码安装

```bash
git clone https://github.com/yusufkaraaslan/Skill_Seekers.git
cd Skill_Seekers
pip install -e .
```

#### 方法 3：开发模式

```bash
git clone https://github.com/yusufkaraaslan/Skill_Seekers.git
cd Skill_Seekers
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
pip install -e .
```

### 核心命令

#### 统一 CLI（推荐）

```bash
# 文档抓取
skill-seekers scrape --config configs/react.json

# GitHub 仓库抓取
skill-seekers github --repo facebook/react

# PDF 提取
skill-seekers pdf --pdf docs/manual.pdf --name myskill

# 统一多源抓取（文档+GitHub+PDF）
skill-seekers unified --config configs/react_unified.json

# AI 增强（本地，无需 API key）
skill-seekers enhance output/react/

# 打包技能
skill-seekers package output/react/

# 上传到 Claude
skill-seekers upload output/react.zip

# 页面估算
skill-seekers estimate configs/react.json
```

#### 快速命令示例

```bash
# 快速抓取（无需配置文件）
skill-seekers scrape --name react --url https://react.dev/

# 异步模式（2-3 倍速度）
skill-seekers scrape --config configs/godot.json --async --workers 8

# 跳过抓取，使用缓存数据
skill-seekers scrape --config configs/react.json --skip-scrape

# 抓取 + 本地增强
skill-seekers scrape --config configs/react.json --enhance-local
```

### 测试

```bash
# 运行所有测试
pytest tests/ -v

# 运行特定测试
pytest tests/test_mcp_server.py -v

# 测试覆盖率
pytest tests/ --cov=src/skill_seekers --cov-report=term
```

### MCP 服务器设置

```bash
# 一键设置（macOS/Linux）
./setup_mcp.sh

# 手动设置
# 1. 编辑 ~/.config/claude-code/mcp.json
# 2. 添加 skill-seeker 服务器配置
# 3. 重启 Claude Code

# 在 Claude Code 中使用：
"列出所有可用配置"
"使用 configs/react.json 抓取文档"
"打包 output/react/ 技能"
```

---

## 💻 开发约定

### 代码风格

- **PEP 8**：遵循 Python 标准（行长度 100 字符）
- **命名约定**：
  - 函数/变量：`snake_case`
  - 类：`PascalCase`
  - 常量：`UPPER_SNAKE_CASE`
- **类型提示**：所有公共函数使用类型提示
- **文档字符串**：所有函数必须有 docstring

### 分支工作流

```
main (生产分支)
  ↑
  │ (仅维护者合并)
  │
development (集成分支) ← 所有 PR 的目标分支
  ↑
  │ (贡献者 PR 到这里)
  │
feature branches (功能分支)
```

**重要**：所有 Pull Request 必须针对 `development` 分支，而不是 `main`。

### 测试要求

- 新功能必须包含测试
- 测试覆盖率 >80%
- 所有测试必须通过才能合并
- 使用 pytest 框架

### 提交规范

```bash
# 清晰的提交信息
git commit -m "Add GitHub issue extraction support"

# 功能分支命名
git checkout -b feature/add-github-scraping
git checkout -b fix/mcp-server-crash
```

---

## ⚙️ 配置文件格式

### 单源配置（传统）

```json
{
  "name": "react",
  "description": "React framework for building UIs",
  "base_url": "https://react.dev/",
  "selectors": {
    "main_content": "article",
    "title": "h1",
    "code_blocks": "pre code"
  },
  "url_patterns": {
    "include": ["/docs", "/learn"],
    "exclude": ["/blog"]
  },
  "categories": {
    "getting_started": ["intro", "tutorial"],
    "api": ["api", "reference"]
  },
  "rate_limit": 0.5,
  "max_pages": 200
}
```

### 统一配置（多源，v2.0+）

```json
{
  "name": "react",
  "description": "Complete React knowledge from docs + codebase",
  "merge_mode": "rule-based",
  "sources": [
    {
      "type": "documentation",
      "base_url": "https://react.dev/",
      "extract_api": true,
      "max_pages": 200
    },
    {
      "type": "github",
      "repo": "facebook/react",
      "include_code": true,
      "code_analysis_depth": "surface",
      "max_issues": 100
    }
  ]
}
```

### 可用预设配置（24 个）

- `react.json`, `react_unified.json`, `react_github.json`
- `django.json`, `django_unified.json`
- `fastapi.json`, `fastapi_unified.json`
- `godot.json`, `godot_unified.json`, `godot_github.json`
- `vue.json`, `kubernetes.json`, `laravel.json`
- `tailwind.json`, `hono.json`, `astro.json`
- 等等...

---

## ✨ 关键特性

### 1. llms.txt 支持（10 倍速度提升）

自动检测并使用 llms-full.txt、llms.txt、llms-small.txt 文件。

### 2. 异步抓取（2-3 倍速度）

```bash
skill-seekers scrape --config configs/react.json --async --workers 8
```

### 3. 冲突检测（统一模式）

自动检测 4 种冲突类型：
- 🔴 **缺失于代码**（高严重性）：文档记录但未实现
- 🟡 **缺失于文档**（中等严重性）：已实现但未记录
- ⚠️ **签名不匹配**：参数/类型不同
- ℹ️ **描述不匹配**：说明不同

### 4. 智能合并策略

- **rule-based**（默认）：快速、确定性的合并（<1 秒）
- **claude-enhanced**：AI 辅助的冲突解决（需要人工审核）

### 5. 大型文档支持（10K-40K+ 页面）

```bash
# 1. 估算页面数
skill-seekers estimate configs/godot.json

# 2. 自动拆分为子技能
python3 -m skill_seekers.cli.split_config configs/godot.json --strategy router

# 3. 并行抓取所有子技能
for config in configs/godot-*.json; do
  skill-seekers scrape --config $config &
done
wait

# 4. 生成路由技能
python3 -m skill_seekers.cli.generate_router configs/godot-*.json
```

### 6. AI 增强

```bash
# 本地增强（推荐，无需 API key）
skill-seekers enhance output/react/

# API 增强（需要 ANTHROPIC_API_KEY）
export ANTHROPIC_API_KEY=sk-ant-...
skill-seekers scrape --config configs/react.json --enhance
```

### 7. MCP 工具（9 个）

1. `generate_config` - 生成配置文件
2. `estimate_pages` - 估算页面数
3. `scrape_docs` - 抓取文档
4. `package_skill` - 打包技能
5. `upload_skill` - 上传技能
6. `list_configs` - 列出配置
7. `validate_config` - 验证配置
8. `split_config` - 拆分大型配置
9. `generate_router` - 生成路由技能

---

## 📂 输出结构

```
output/
├── {name}_data/              # 原始抓取数据（可重用）
│   ├── pages/               # JSON 文件（每页一个）
│   └── summary.json         # 摘要
│
└── {name}/                   # 构建的技能
    ├── SKILL.md             # 主技能文件（AI 增强后质量高）
    ├── references/          # 分类参考文档
    │   ├── index.md
    │   ├── getting_started.md
    │   ├── api/
    │   │   └── merged_api.md  # 合并的 API（统一模式）
    │   ├── documentation/   # 文档来源
    │   ├── github/          # GitHub 来源
    │   └── conflicts.md     # 冲突报告（统一模式）
    ├── scripts/             # 空（供用户添加）
    └── assets/              # 空（供用户添加）
```

---

## 🎯 常见工作流

### 工作流 1：快速生成技能（使用预设）

```bash
# 1. 抓取 React 文档
skill-seekers scrape --config configs/react.json

# 2. 本地 AI 增强
skill-seekers enhance output/react/

# 3. 打包
skill-seekers package output/react/

# 4. 上传（手动或自动）
skill-seekers upload output/react.zip
```

**时间**：20-30 分钟（抓取）+ 60 秒（增强）+ 1 分钟（打包）

### 工作流 2：统一多源（文档 + GitHub）

```bash
# 1. 使用统一配置抓取
skill-seekers unified --config configs/react_unified.json

# 输出会显示：
# ✅ 阶段 1：抓取所有来源
# ✅ 阶段 2：检测冲突
# ✅ 阶段 3：智能合并
# ✅ 阶段 4：构建技能

# 2. 查看冲突报告
cat output/react/references/conflicts.md

# 3. 打包和上传
skill-seekers package output/react/
skill-seekers upload output/react.zip
```

**时间**：30-45 分钟

### 工作流 3：使用 MCP（Claude Code）

```
在 Claude Code 中：

用户："列出所有可用配置"
Claude：[显示 24 个配置]

用户："使用 configs/react.json 抓取文档"
Claude：✅ 技能已创建于 output/react/

用户："打包 output/react/ 技能"
Claude：✅ 已创建：output/react.zip
```

**时间**：自动化，无需手动命令

---

## 🐛 故障排除

### 问题：没有提取到内容

**解决方案**：
- 检查 `main_content` 选择器
- 尝试：`article`, `main`, `div[role="main"]`

### 问题：MCP 服务器未加载

**解决方案**：
```bash
# 1. 检查配置
cat ~/.config/claude-code/mcp.json

# 2. 验证 Python 路径
which python3

# 3. 手动测试服务器
python3 src/skill_seekers/mcp/server.py

# 4. 完全重启 Claude Code
```

### 问题：测试失败

**解决方案**：
```bash
# 重新安装依赖
pip install -r requirements.txt

# 运行特定测试
pytest tests/test_config_validation.py -v

# 检查 Python 版本（需要 3.10+）
python3 --version
```

---

## ⚡ 性能优化

### 同步 vs 异步模式

- **同步模式**（线程）：~18 页/秒，120 MB 内存
- **异步模式**：~55 页/秒，40 MB 内存
- **结果**：3 倍速度，66% 内存减少

### 推荐设置

```json
{
  "rate_limit": 0.5,        // 适中速度
  "max_pages": 200,         // 小型文档
  "checkpoint": {
    "enabled": true,
    "interval": 1000        // 每 1000 页保存检查点
  }
}
```

### 大型文档（10K+ 页面）

使用 `split_config` 和并行抓取：
```bash
python3 -m skill_seekers.cli.split_config configs/godot.json --strategy router
```

---

## 📚 重要文件说明

### 核心文件

- **`src/skill_seekers/cli/main.py`**：统一 CLI 入口点
- **`src/skill_seekers/cli/doc_scraper.py`**：主抓取逻辑
- **`src/skill_seekers/cli/unified_scraper.py`**：多源抓取编排
- **`src/skill_seekers/mcp/server.py`**：MCP 服务器实现

### 文档文件

- **`README.md`**：完整项目文档（1100 行）
- **`QUICKSTART.md`**：3 步快速入门
- **`docs/UNIFIED_SCRAPING.md`**：统一抓取完整指南
- **`docs/MCP_SETUP.md`**：MCP 设置详细指南

### 配置文件

- **`pyproject.toml`**：项目元数据和依赖
- **`requirements.txt`**：Python 依赖列表
- **`configs/*.json`**：24 个预设框架配置

---

## 🤝 贡献指南

### 提交 Pull Request

1. Fork 仓库
2. 从 `development` 创建功能分支
3. 添加测试
4. 确保所有测试通过
5. 提交 PR 到 `development` 分支

### 添加新框架配置

1. 创建 `configs/myframework.json`
2. 测试不同页面数
3. 提交 PR，包含：
   - 配置文件
   - 框架简介
   - 测试结果

### 运行测试

```bash
pytest tests/ -v
pytest tests/ --cov=src/skill_seekers --cov-report=html
```

---

## 🔗 资源链接

- **GitHub 仓库**：https://github.com/yusufkaraaslan/Skill_Seekers
- **PyPI 包**：https://pypi.org/project/skill-seekers/
- **项目看板**：https://github.com/users/yusufkaraaslan/projects/2
- **问题追踪**：https://github.com/yusufkaraaslan/Skill_Seekers/issues
- **文档**：https://github.com/yusufkaraaslan/Skill_Seekers#readme

---

## 📄 许可证

MIT License - 详见 LICENSE 文件

---

## 📋 快速参考卡

```
安装：
  pip install skill-seekers

基本用法：
  skill-seekers scrape --config configs/react.json
  skill-seekers enhance output/react/
  skill-seekers package output/react/

统一模式：
  skill-seekers unified --config configs/react_unified.json

MCP 设置：
  ./setup_mcp.sh
  重启 Claude Code

测试：
  pytest tests/ -v

帮助：
  skill-seekers --help
  skill-seekers scrape --help
```

---

**最后更新**：2025-12-18  
**版本**：2.1.1  
**Python 要求**：3.10+  
**项目类型**：代码项目（Python CLI 工具 + MCP 服务器）
