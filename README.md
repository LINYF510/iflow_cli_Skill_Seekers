# Skill Seekers - iFlow 工作流

> 自动将文档网站、GitHub 仓库和 PDF 文件转换为 Claude AI 技能包

## 🎯 项目概述

Skill Seekers 是一个专业的 iFlow 工作流，采用 **NioPD 专业工具型架构**，提供完整的文档抓取、代码分析和技能生成能力。

### 核心特性

- ✅ **文档抓取**：支持任何文档网站，llms.txt 自动检测（10倍速度）
- ✅ **GitHub 分析**：深度 AST 代码分析，API 提取
- ✅ **PDF 处理**：文本、代码、表格提取，支持 OCR
- ✅ **统一多源**：文档+GitHub+PDF 智能合并，自动冲突检测
- ✅ **AI 增强**：本地 Claude Code 增强，无需 API key
- ✅ **MCP 集成**：9 个 MCP 工具，自然语言交互

## 📁 项目结构

```
Skill_Seekers/
├── core/                    # 🌟 统一开发源（单一源原则）
│   ├── agents/              # 智能代理定义
│   │   └── skill-seekers/   # 命名空间隔离
│   ├── commands/            # 斜杠命令定义
│   │   └── skill-seekers/
│   ├── scripts/             # 运行时脚本
│   │   └── skill-seekers/
│   └── templates/           # 文档模板
│
├── .iflow/                  # 🏠 运行时配置（构建时生成）
│   ├── workflow.md          # 主工作流配置
│   ├── config.yml           # 可配置参数
│   └── settings.json        # MCP 工具配置
│
├── src/                     # 💻 原始源代码（来自 clone/）
│   └── skill_seekers/
│
├── lib/                     # 📦 构建和安装工具
│   ├── build.js             # 构建脚本（core → .iflow）
│   ├── package.js           # 打包脚本
│   └── install.js           # 安装脚本
│
├── utils/                   # 🛠️ 工具函数
├── scripts/                 # 🔨 开发脚本
├── examples/                # 📚 使用示例
├── workspace/               # 📂 开发测试数据
│
├── clone/                   # 📦 原始项目（参考）
│   └── Skill_Seekers-development/
│
├── package.json             # Node.js 项目配置
├── IFLOW.md                 # iFlow 工作流说明
└── README.md                # 本文件
```

## 🚀 快速开始

### 1. 环境准备

```bash
# 安装 Node.js 依赖
npm install

# 安装 Python 依赖（如果需要直接运行原始工具）
cd clone/Skill_Seekers-development
pip install -r requirements.txt
```

### 2. 构建工作流

```bash
# 构建 iFlow 工作流（core/ → .iflow/）
npm run build
```

### 3. 测试工作流

```bash
# 运行测试
npm test
```

### 4. 打包分发

```bash
# 打包为可分发的 .zip 文件
npm run package
```

## 📖 开发指南

### 目录说明

#### `core/` - 统一开发源

这是工作流的核心开发目录，遵循**单一源原则**：

- **`agents/skill-seekers/`**：智能代理定义（5个）
  - `doc-scraper.md` - 文档抓取代理
  - `github-analyzer.md` - GitHub 分析代理
  - `pdf-extractor.md` - PDF 提取代理
  - `unified-builder.md` - 统一构建代理
  - `skill-enhancer.md` - 技能增强代理

- **`commands/skill-seekers/`**：斜杠命令定义（6个）
  - `/scrape-docs` - 文档抓取命令
  - `/analyze-github` - GitHub 分析命令
  - `/extract-pdf` - PDF 提取命令
  - `/build-unified` - 统一构建命令
  - `/enhance-skill` - 技能增强命令
  - `/package-skill` - 技能打包命令

- **`scripts/skill-seekers/`**：运行时脚本（5个）
  - `run_scraper.py` - 抓取器执行脚本
  - `run_github.py` - GitHub 分析脚本
  - `run_pdf.py` - PDF 提取脚本
  - `run_unified.py` - 统一构建脚本
  - `run_enhance.py` - 增强脚本

- **`templates/`**：文档模板（3个）
  - `SKILL_template.md` - 技能模板
  - `config_template.json` - 配置模板
  - `unified_template.json` - 统一配置模板

#### `.iflow/` - 运行时配置

构建时自动生成，包含运行时所需的所有配置：

- `workflow.md` - 工作流主配置
- `config.yml` - 可配置参数
- `settings.json` - MCP 工具配置
- `agents/`, `commands/`, `scripts/`, `templates/` - 从 core/ 复制

#### `lib/` - 构建工具

- `build.js` - 构建脚本（将 core/ 复制到 .iflow/）
- `package.js` - 打包脚本（生成可分发的 .zip）
- `install.js` - 安装脚本（用户安装时执行）

### 开发工作流

1. **修改代理/命令**：编辑 `core/agents/` 或 `core/commands/` 中的文件
2. **构建**：运行 `npm run build` 将更改复制到 `.iflow/`
3. **测试**：运行 `npm test` 验证工作流
4. **打包**：运行 `npm run package` 生成分发包

### 命名空间隔离

所有组件都使用 `skill-seekers` 命名空间，避免与其他工作流冲突：

```
core/agents/skill-seekers/doc-scraper.md
core/commands/skill-seekers/scrape-docs.md
core/scripts/skill-seekers/run_scraper.py
```

## 🔄 构建流程

```
开发时修改
  core/agents/skill-seekers/doc-scraper.md
  core/commands/skill-seekers/scrape-docs.md
  core/scripts/skill-seekers/run_scraper.py
         ↓
    npm run build
         ↓
构建结果（复制到 .iflow/）
  .iflow/agents/skill-seekers/doc-scraper.md
  .iflow/commands/skill-seekers/scrape-docs.md
  .iflow/scripts/skill-seekers/run_scraper.py
         ↓
    npm run package
         ↓
  dist/skill-seekers.zip（可分发）
```

## 📦 用户安装后结构

用户安装后，工作流会部署到以下结构：

```
user-project/
├── .iflow/                  # 运行时配置
│   ├── agents/skill-seekers/
│   ├── commands/skill-seekers/
│   ├── scripts/skill-seekers/
│   └── templates/
│
└── skill-seekers-workspace/ # 用户数据目录
    ├── configs/             # 用户配置
    ├── output/              # 生成的技能包
    ├── cache/               # 缓存文件
    └── logs/                # 日志文件
```

## 🎯 下一步

1. ✅ 目录结构已创建
2. ⏳ 创建智能代理定义文件（5个）
3. ⏳ 创建斜杠命令定义文件（6个）
4. ⏳ 创建运行时脚本（5个）
5. ⏳ 创建模板文件（3个）
6. ⏳ 创建构建脚本（lib/build.js）
7. ⏳ 创建打包脚本（lib/package.js）
8. ⏳ 创建工作流配置（.iflow/workflow.md）

## 📚 相关文档

- [IFLOW.md](IFLOW.md) - iFlow 工作流完整说明
- [Skill_Seekers改造计划.md](Skill_Seekers改造计划.md) - 详细改造计划
- [clone/Skill_Seekers-development/README.md](clone/Skill_Seekers-development/README.md) - 原始项目文档

## 📄 许可证

MIT License - 继承自原始 Skill Seekers 项目

---

**项目状态**：🚧 开发中  
**最后更新**：2025-12-18  
**版本**：2.1.1
