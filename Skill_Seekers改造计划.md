# Skill Seekers 项目改造为 iFlow 工作流计划

## 📋 项目概述

### 原项目信息
- **项目名称**: Skill Seekers
- **版本**: v2.1.1
- **主要功能**: 自动将文档网站、GitHub 仓库和 PDF 文件转换为 Claude AI 技能包
- **技术栈**: Python 3.10+, BeautifulSoup4, PyGithub, MCP 服务器
- **项目类型**: CLI 工具 + MCP 服务器集成

### 改造目标
将 Skill Seekers 改造成符合 iFlow 工作流规范的专业工具型工作流，使其能够：
1. 在 iFlow CLI 中无缝运行
2. 通过智能代理和斜杠命令提供自然语言交互
3. 保持原有功能的同时增强可移植性
4. 支持社区分享和长期维护

---

## 🎯 改造方案选择

根据《从零开始搭建iflow工作流.md》的分析，Skill Seekers 项目适合采用：

**方案二：专业工具型（NioPD 模式）**

**选择理由**：
1. ✅ **功能完整**: 项目已有 427 个测试，功能成熟稳定
2. ✅ **专业分享需求**: 已发布到 PyPI，有社区分享基础
3. ✅ **中等复杂度**: 包含 CLI + MCP 服务器，需要专业分工
4. ✅ **长期维护计划**: 有清晰的路线图和版本规划
5. ✅ **命名空间需求**: 需要避免与其他工作流冲突

---

## 📁 目标目录结构

### 开发者目录结构（Development）

```
Skill_Seekers/
├── core/                           # 🌟 统一开发源（单一源原则）
│   ├── agents/                     # 智能代理定义
│   │   └── skill-seekers/          # 命名空间隔离
│   │       ├── doc-scraper.md      # 文档抓取代理
│   │       ├── github-analyzer.md  # GitHub 分析代理
│   │       ├── pdf-extractor.md    # PDF 提取代理
│   │       ├── unified-builder.md  # 统一构建代理
│   │       └── skill-enhancer.md   # 技能增强代理
│   ├── commands/                   # 斜杠命令定义
│   │   └── skill-seekers/          # 命名空间隔离
│   │       ├── scrape-docs.md      # /scrape-docs 命令
│   │       ├── analyze-github.md   # /analyze-github 命令
│   │       ├── extract-pdf.md      # /extract-pdf 命令
│   │       ├── build-unified.md    # /build-unified 命令
│   │       ├── enhance-skill.md    # /enhance-skill 命令
│   │       └── package-skill.md    # /package-skill 命令
│   ├── scripts/                    # 📦 运行时脚本
│   │   └── skill-seekers/
│   │       ├── run_scraper.py      # 抓取器执行脚本
│   │       ├── run_github.py       # GitHub 分析脚本
│   │       ├── run_pdf.py          # PDF 提取脚本
│   │       ├── run_unified.py      # 统一构建脚本
│   │       └── run_enhance.py      # 增强脚本
│   ├── templates/                  # 文档模板
│   │   ├── SKILL_template.md       # 技能模板
│   │   ├── config_template.json    # 配置模板
│   │   └── unified_template.json   # 统一配置模板
│   └── claude.md                   # Claude Code 集成
│
├── .iflow/                         # 🏠 运行时配置（构建时生成）
│   ├── workflow.md                 # 主工作流配置
│   ├── config.yml                  # 可配置参数
│   └── settings.json               # MCP 工具配置
│
├── src/                            # 💻 开发源代码（保持原有结构）
│   └── skill_seekers/
│       ├── cli/                    # CLI 工具
│       │   ├── main.py
│       │   ├── doc_scraper.py
│       │   ├── github_scraper.py
│       │   ├── pdf_scraper.py
│       │   ├── unified_scraper.py
│       │   ├── enhance_skill_local.py
│       │   ├── package_skill.py
│       │   └── upload_skill.py
│       └── mcp/                    # MCP 服务器
│           └── server.py
│
├── lib/                            # 📦 CLI 安装工具
│   ├── install.js                  # 安装脚本
│   ├── package.js                  # 打包脚本
│   ├── build.js                    # 构建脚本（core → .iflow）
│   └── utils.js                    # 工具函数
│
├── utils/                          # 🛠️ 工具函数
│   ├── config_validator.py         # 配置验证
│   ├── file_manager.py             # 文件管理
│   └── logger.py                   # 日志工具
│
├── scripts/                        # 🔨 开发脚本（构建工具）
│   ├── build_iflow.py              # 构建 iFlow 工作流
│   ├── test_workflow.py            # 测试工作流
│   └── deploy.py                   # 部署脚本
│
├── tests/                          # 🧪 测试文件（保持原有）
│   ├── unit/
│   ├── integration/
│   └── fixtures/
│
├── examples/                       # 📚 使用示例
│   ├── basic_usage.md
│   ├── advanced_usage.md
│   └── sample_configs/
│
├── docs/                           # 📖 详细文档
│   ├── README.md                   # 项目说明
│   ├── IFLOW_GUIDE.md              # iFlow 使用指南
│   └── API.md                      # API 文档
│
├── configs/                        # ⚙️ 预设配置（保持原有）
│   ├── react.json
│   ├── django.json
│   └── ...（24 个配置文件）
│
├── workspace/                      # 📂 开发测试数据
│   ├── test_output/
│   └── sample_data/
│
├── package.json                    # Node.js 项目配置
├── pyproject.toml                  # Python 项目配置（保持原有）
├── requirements.txt                # Python 依赖（保持原有）
├── IFLOW.md                        # iFlow 工作流说明
└── README.md                       # 使用指南
```

### 用户安装后目录结构

```
user-project/
├── .iflow/                         # 🏠 用户运行时目录
│   ├── workflow.md                 # 工作流配置
│   ├── config.yml                  # 可配置参数
│   ├── settings.json               # MCP 工具配置
│   ├── agents/                     # 🤖 从 core/ 复制
│   │   └── skill-seekers/
│   │       ├── doc-scraper.md
│   │       ├── github-analyzer.md
│   │       ├── pdf-extractor.md
│   │       ├── unified-builder.md
│   │       └── skill-enhancer.md
│   ├── commands/                   # ⚡ 从 core/ 复制
│   │   └── skill-seekers/
│   │       ├── scrape-docs.md
│   │       ├── analyze-github.md
│   │       ├── extract-pdf.md
│   │       ├── build-unified.md
│   │       ├── enhance-skill.md
│   │       └── package-skill.md
│   ├── scripts/                    # 📦 从 core/ 复制
│   │   └── skill-seekers/
│   │       ├── run_scraper.py
│   │       ├── run_github.py
│   │       ├── run_pdf.py
│   │       ├── run_unified.py
│   │       └── run_enhance.py
│   └── templates/                  # 📄 从 core/ 复制
│       ├── SKILL_template.md
│       ├── config_template.json
│       └── unified_template.json
│
├── skill-seekers-workspace/        # 📂 用户数据目录
│   ├── configs/                    # 用户配置
│   ├── output/                     # 生成的技能包
│   │   ├── {name}_data/            # 原始数据
│   │   ├── {name}/                 # 构建的技能
│   │   └── {name}.zip              # 打包的技能
│   ├── cache/                      # 缓存文件
│   └── logs/                       # 日志文件
│
└── 用户原有文件...                  # 用户自己的文件
```

---

## 🔄 改造实施步骤

### 阶段一：项目结构重组（1-2 天）

#### 任务 1.1：创建 core/ 目录结构
```bash
# 创建核心目录
mkdir -p core/agents/skill-seekers
mkdir -p core/commands/skill-seekers
mkdir -p core/scripts/skill-seekers
mkdir -p core/templates
```

**输出**：
- ✅ core/ 目录结构创建完成
- ✅ 命名空间 skill-seekers 建立

#### 任务 1.2：创建智能代理定义文件

**文件清单**：
1. `core/agents/skill-seekers/doc-scraper.md` - 文档抓取代理
2. `core/agents/skill-seekers/github-analyzer.md` - GitHub 分析代理
3. `core/agents/skill-seekers/pdf-extractor.md` - PDF 提取代理
4. `core/agents/skill-seekers/unified-builder.md` - 统一构建代理
5. `core/agents/skill-seekers/skill-enhancer.md` - 技能增强代理

**代理模板示例**（doc-scraper.md）：
```markdown
---
agent-type: specialist
name: doc-scraper
description: 专业的文档抓取代理，自动从任何文档网站提取内容
model: claude-sonnet-4-20250514
inherit-tools: true
inherit-mcps: true
color: blue
---

# 文档抓取代理

## 核心能力

### 专业领域
- 文档网站自动抓取
- 内容智能提取和分类
- llms.txt 自动检测
- 异步高速抓取（2-3倍速度）

### 关键技能
1. **智能选择器检测**：自动识别主内容区域
2. **URL 模式匹配**：精确控制抓取范围
3. **内容分类**：基于关键词的智能分类
4. **代码语言检测**：自动识别代码块语言

## 工具依赖

### MCP 工具
- `skill-seekers-scraper`：核心抓取引擎
- `file-system`：文件读写操作

### 运行时脚本
- `run_scraper.py`：抓取器执行脚本

## 输入格式

```json
{
  "config_path": "configs/react.json",
  "options": {
    "async": true,
    "workers": 8,
    "skip_scrape": false,
    "enhance": false
  }
}
```

## 输出格式

```json
{
  "status": "success",
  "output_dir": "output/react/",
  "pages_scraped": 180,
  "categories": ["getting_started", "api", "guides"],
  "duration": "15m 30s"
}
```

## 使用示例

### 基础抓取
```
使用 configs/react.json 配置抓取 React 文档
```

### 异步高速抓取
```
使用异步模式抓取 Godot 文档，使用 8 个工作线程
```

### 使用缓存数据
```
跳过抓取，使用已有的 React 数据重新构建技能
```

## 执行流程

1. 加载配置文件
2. 检测 llms.txt（如果存在）
3. 执行抓取（或跳过）
4. 智能分类内容
5. 生成参考文档
6. 创建 SKILL.md
7. 返回结果

## 错误处理

- 配置文件不存在 → 提示用户检查路径
- 网络错误 → 自动重试 3 次
- 选择器无效 → 提供调试建议
- 速率限制 → 自动调整请求间隔
```

**输出**：
- ✅ 5 个智能代理定义文件创建完成
- ✅ 每个代理都有清晰的能力描述和使用示例

#### 任务 1.3：创建斜杠命令定义文件

**文件清单**：
1. `core/commands/skill-seekers/scrape-docs.md` - /scrape-docs 命令
2. `core/commands/skill-seekers/analyze-github.md` - /analyze-github 命令
3. `core/commands/skill-seekers/extract-pdf.md` - /extract-pdf 命令
4. `core/commands/skill-seekers/build-unified.md` - /build-unified 命令
5. `core/commands/skill-seekers/enhance-skill.md` - /enhance-skill 命令
6. `core/commands/skill-seekers/package-skill.md` - /package-skill 命令

**命令模板示例**（scrape-docs.md）：
```markdown
---
name: /scrape-docs
aliases: ["/scrape", "/docs"]
description: 从文档网站抓取内容并构建 Claude 技能包
category: scraping
---

# 文档抓取命令

## 命令定义

**名称**: `/scrape-docs`  
**别名**: `/scrape`, `/docs`  
**类型**: 抓取工具

## 使用方法

```bash
/scrape-docs <config_path> [options]
```

## 参数说明

### 必需参数

- `config_path` (string)
  - 描述：配置文件路径
  - 示例：`configs/react.json`
  - 验证：文件必须存在且为有效 JSON

### 可选参数

- `--async` (boolean)
  - 描述：启用异步高速模式
  - 默认值：false
  - 说明：速度提升 2-3 倍

- `--workers` (number)
  - 描述：异步工作线程数
  - 默认值：4
  - 范围：1-16
  - 建议：小型文档 4，大型文档 8

- `--skip-scrape` (boolean)
  - 描述：跳过抓取，使用缓存数据
  - 默认值：false
  - 说明：快速重建（1-3 分钟）

- `--enhance` (boolean)
  - 描述：启用本地 AI 增强
  - 默认值：false
  - 说明：生成高质量 SKILL.md

- `--max-pages` (number)
  - 描述：最大抓取页面数
  - 默认值：从配置文件读取
  - 说明：可覆盖配置文件设置

## 执行流程

### 阶段 1：初始化
1. 加载配置文件
2. 验证参数
3. 检查缓存数据

### 阶段 2：抓取
1. 检测 llms.txt
2. 执行抓取（或跳过）
3. 保存原始数据

### 阶段 3：构建
1. 智能分类内容
2. 提取代码模式
3. 生成参考文档
4. 创建 SKILL.md

### 阶段 4：增强（可选）
1. 分析参考文档
2. 提取最佳示例
3. 生成综合指南

### 阶段 5：完成
1. 显示统计信息
2. 提供下一步建议

## 使用示例

### 示例 1：基础抓取
```
/scrape-docs configs/react.json
```

**输出**：
```
✅ 抓取完成
📊 统计：
  - 页面数：180
  - 分类：3 个（getting_started, api, guides）
  - 代码示例：245 个
  - 耗时：18m 30s

📁 输出目录：output/react/

💡 下一步：
  1. 查看技能：cat output/react/SKILL.md
  2. 增强技能：/enhance-skill output/react/
  3. 打包技能：/package-skill output/react/
```

### 示例 2：异步高速抓取
```
/scrape-docs configs/godot.json --async --workers 8
```

**输出**：
```
⚡ 异步模式已启用（8 个工作线程）
✅ 抓取完成
📊 统计：
  - 页面数：450
  - 速度：55 页/秒
  - 耗时：8m 12s（比同步快 3 倍）
```

### 示例 3：快速重建
```
/scrape-docs configs/react.json --skip-scrape --enhance
```

**输出**：
```
⏭️  跳过抓取，使用缓存数据（180 页）
🔨 构建技能...
✅ 构建完成（2m 15s）
🤖 启动 AI 增强...
✅ 增强完成（45s）

📁 输出：output/react/
📄 SKILL.md：从 75 行增强到 520 行
```

## 错误处理

### 配置文件不存在
```
❌ 错误：配置文件不存在
📁 路径：configs/nonexistent.json
💡 建议：
  - 检查文件路径
  - 查看可用配置：ls configs/
  - 创建新配置：/generate-config
```

### 网络错误
```
⚠️  警告：网络请求失败
🔄 自动重试（第 1/3 次）...
✅ 重试成功
```

### 选择器无效
```
❌ 错误：无法提取内容
🔍 问题：CSS 选择器无效
💡 调试建议：
  1. 检查 selectors.main_content 配置
  2. 尝试：article, main, div[role="main"]
  3. 使用浏览器开发工具验证选择器
```

## 性能优化建议

### 小型文档（<500 页）
```
/scrape-docs configs/react.json --async --workers 4
```

### 大型文档（>2000 页）
```
/scrape-docs configs/godot.json --async --workers 8
```

### 测试配置
```
# 先估算页面数
/estimate-pages configs/newdocs.json

# 限制页面数测试
/scrape-docs configs/newdocs.json --max-pages 20
```

## 相关命令

- `/estimate-pages` - 估算页面数
- `/enhance-skill` - AI 增强技能
- `/package-skill` - 打包技能
- `/analyze-github` - 分析 GitHub 仓库
- `/build-unified` - 构建统一技能
```

**输出**：
- ✅ 6 个斜杠命令定义文件创建完成
- ✅ 每个命令都有详细的参数说明和使用示例

#### 任务 1.4：创建运行时脚本

**文件清单**：
1. `core/scripts/skill-seekers/run_scraper.py` - 抓取器包装脚本
2. `core/scripts/skill-seekers/run_github.py` - GitHub 分析包装脚本
3. `core/scripts/skill-seekers/run_pdf.py` - PDF 提取包装脚本
4. `core/scripts/skill-seekers/run_unified.py` - 统一构建包装脚本
5. `core/scripts/skill-seekers/run_enhance.py` - 增强包装脚本

**脚本模板示例**（run_scraper.py）：
```python
#!/usr/bin/env python3
"""
运行时脚本：文档抓取器包装
用于 iFlow 工作流中调用 skill-seekers 的文档抓取功能
"""

import sys
import os
import json
import subprocess
from pathlib import Path

def main():
    """主函数：解析参数并调用 skill-seekers CLI"""
    
    # 解析命令行参数
    if len(sys.argv) < 2:
        print("❌ 错误：缺少配置文件路径", file=sys.stderr)
        print("用法：python run_scraper.py <config_path> [options]", file=sys.stderr)
        sys.exit(1)
    
    config_path = sys.argv[1]
    
    # 验证配置文件
    if not os.path.exists(config_path):
        print(f"❌ 错误：配置文件不存在: {config_path}", file=sys.stderr)
        sys.exit(1)
    
    # 构建 skill-seekers 命令
    cmd = ["skill-seekers", "scrape", "--config", config_path]
    
    # 添加可选参数
    for arg in sys.argv[2:]:
        cmd.append(arg)
    
    # 执行命令
    print(f"🚀 执行命令: {' '.join(cmd)}")
    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print(result.stdout)
        
        # 返回成功状态
        return 0
        
    except subprocess.CalledProcessError as e:
        print(f"❌ 错误：命令执行失败", file=sys.stderr)
        print(e.stderr, file=sys.stderr)
        return 1
    except Exception as e:
        print(f"❌ 错误：{str(e)}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())
```

**输出**：
- ✅ 5 个运行时脚本创建完成
- ✅ 所有脚本都有执行权限（chmod +x）

#### 任务 1.5：创建模板文件

**文件清单**：
1. `core/templates/SKILL_template.md` - 技能模板
2. `core/templates/config_template.json` - 配置模板
3. `core/templates/unified_template.json` - 统一配置模板

**输出**：
- ✅ 3 个模板文件创建完成

---

### 阶段二：iFlow 配置文件创建（1 天）

#### 任务 2.1：创建主工作流配置（.iflow/workflow.md）

```markdown
---
name: skill-seekers
version: 2.1.1
description: 自动将文档网站、GitHub 仓库和 PDF 文件转换为 Claude AI 技能包
author: Yusuf Karaaslan (改造为 iFlow 工作流)
license: MIT
---

# Skill Seekers 工作流

## 🎯 工作流概述

Skill Seekers 是一个强大的自动化工具，可以将任何文档网站、GitHub 仓库或 PDF 文件转换为 Claude AI 可用的技能包。

### 核心功能

1. **文档抓取**：从任何文档网站自动提取内容
   - 支持 llms.txt 自动检测（10 倍速度提升）
   - 智能内容分类和代码语言检测
   - 异步高速抓取（2-3 倍速度）

2. **GitHub 分析**：深度代码仓库分析
   - AST 解析提取 API 和函数签名
   - Issues、PRs、Releases 提取
   - 冲突检测（文档 vs 代码）

3. **PDF 提取**：从 PDF 文件提取内容
   - 文本、代码、表格提取
   - OCR 支持扫描文档
   - 并行处理（3 倍速度）

4. **统一构建**：多源合并（v2.0+）
   - 文档 + GitHub + PDF 统一
   - 自动冲突检测和智能合并
   - 单一真实来源

5. **AI 增强**：生成高质量 SKILL.md
   - 本地增强（无需 API key）
   - 提取最佳代码示例
   - 综合指南生成

## 🤖 智能代理

### 专业代理列表

1. **doc-scraper** - 文档抓取专家
   - 自动网站内容提取
   - 智能分类和语言检测

2. **github-analyzer** - GitHub 分析专家
   - 深度代码分析
   - API 提取和冲突检测

3. **pdf-extractor** - PDF 提取专家
   - 多格式 PDF 处理
   - OCR 和表格提取

4. **unified-builder** - 统一构建专家
   - 多源内容合并
   - 冲突解决

5. **skill-enhancer** - 技能增强专家
   - AI 驱动的内容优化
   - 示例提取和指南生成

## ⚡ 斜杠命令

### 核心命令

1. `/scrape-docs` - 抓取文档网站
2. `/analyze-github` - 分析 GitHub 仓库
3. `/extract-pdf` - 提取 PDF 内容
4. `/build-unified` - 构建统一技能
5. `/enhance-skill` - AI 增强技能
6. `/package-skill` - 打包技能为 .zip

### 辅助命令

7. `/estimate-pages` - 估算页面数
8. `/validate-config` - 验证配置文件
9. `/list-configs` - 列出可用配置

## 🔧 MCP 工具依赖

### 必需工具

- `file-system` - 文件读写操作
- `skill-seekers-scraper` - 核心抓取引擎
- `skill-seekers-github` - GitHub API 工具
- `skill-seekers-pdf` - PDF 处理工具

### 可选工具

- `claude-code-max` - 本地 AI 增强
- `anthropic-api` - API 增强（需要 API key）

## 📋 执行流程

### 标准工作流

```
1. 配置准备
   ↓
2. 内容抓取（文档/GitHub/PDF）
   ↓
3. 智能分类和提取
   ↓
4. 生成参考文档
   ↓
5. AI 增强（可选）
   ↓
6. 打包为 .zip
   ↓
7. 上传到 Claude
```

### 快速工作流（使用缓存）

```
1. 加载缓存数据
   ↓
2. 重新构建技能
   ↓
3. AI 增强
   ↓
4. 打包
```

## 🎯 使用场景

### 场景 1：为新框架创建技能

```
用户："我想为 React 创建一个 Claude 技能"

助手：
1. 使用 /scrape-docs configs/react.json
2. 等待抓取完成（~20 分钟）
3. 使用 /enhance-skill output/react/
4. 使用 /package-skill output/react/
5. 上传 output/react.zip 到 Claude

结果：完整的 React 技能包，包含文档、示例和最佳实践
```

### 场景 2：分析开源项目

```
用户："分析 facebook/react 仓库并创建技能"

助手：
1. 使用 /analyze-github facebook/react
2. 提取 API、Issues、PRs
3. 检测文档与代码的冲突
4. 生成综合技能包

结果：包含代码分析和文档的完整技能
```

### 场景 3：从 PDF 创建技能

```
用户："从这个 PDF 手册创建技能"

助手：
1. 使用 /extract-pdf docs/manual.pdf --name myskill
2. 提取文本、代码、表格
3. 智能分类内容
4. 生成技能包

结果：从 PDF 提取的结构化技能
```

### 场景 4：统一多源技能

```
用户："创建一个包含 Django 文档和 GitHub 代码的完整技能"

助手：
1. 使用 /build-unified configs/django_unified.json
2. 抓取文档 + 分析 GitHub
3. 检测冲突（文档 vs 代码）
4. 智能合并内容
5. 生成统一技能

结果：单一真实来源的综合技能，标注所有冲突
```

## 📊 性能指标

- **抓取速度**：
  - 同步模式：~18 页/秒
  - 异步模式：~55 页/秒（3 倍速度）

- **内存使用**：
  - 同步模式：~120 MB
  - 异步模式：~40 MB（减少 66%）

- **构建时间**：
  - 小型文档（<500 页）：15-25 分钟
  - 大型文档（>2000 页）：30-45 分钟
  - 使用缓存：1-3 分钟

- **增强时间**：
  - 本地增强：30-60 秒
  - API 增强：20-40 秒

## 🔒 安全性

- ✅ 所有网络请求使用 HTTPS
- ✅ 配置文件验证
- ✅ 路径遍历防护
- ✅ 速率限制保护
- ✅ 敏感信息过滤

## 📦 依赖项

### Python 依赖（requirements.txt）
- requests >= 2.32.5
- beautifulsoup4 >= 4.14.2
- PyGithub >= 2.5.0
- PyMuPDF >= 1.24.14
- mcp >= 1.18.0

### 系统要求
- Python 3.10+
- 15-30 分钟初次设置时间
- 网络连接

## 📚 相关文档

- [README.md](README.md) - 完整用户文档
- [IFLOW_GUIDE.md](docs/IFLOW_GUIDE.md) - iFlow 使用指南
- [API.md](docs/API.md) - API 文档
- [TROUBLESHOOTING.md](TROUBLESHOOTING.md) - 故障排除

## 🔄 版本历史

- **v2.1.1** (当前) - 质量保证和竞态条件修复
- **v2.0.0** - 统一多源抓取，PyPI 发布
- **v1.2.0** - PDF 支持
- **v1.0.0** - 初始版本

## 📞 支持

- GitHub Issues: https://github.com/yusufkaraaslan/Skill_Seekers/issues
- 文档: https://github.com/yusufkaraaslan/Skill_Seekers#readme
```

**输出**：
- ✅ .iflow/workflow.md 创建完成
- ✅ 包含完整的工作流描述和使用场景

#### 任务 2.2：创建配置文件（.iflow/config.yml）

```yaml
# Skill Seekers 工作流配置

# 工作流基本信息
workflow:
  name: skill-seekers
  version: 2.1.1
  namespace: skill-seekers

# 工作空间配置
workspace:
  root: ./skill-seekers-workspace
  configs: ./skill-seekers-workspace/configs
  output: ./skill-seekers-workspace/output
  cache: ./skill-seekers-workspace/cache
  logs: ./skill-seekers-workspace/logs

# 默认设置
defaults:
  scraping:
    rate_limit: 0.5
    max_pages: 500
    async: false
    workers: 4
    skip_llms_txt: false
  
  github:
    include_issues: true
    include_releases: true
    include_changelog: true
    max_issues: 100
    code_analysis_depth: surface
  
  pdf:
    extract_tables: false
    ocr: false
    parallel: false
    workers: 4
  
  unified:
    merge_mode: rule-based
    detect_conflicts: true
  
  enhancement:
    method: local
    backup_original: true

# 性能优化
performance:
  checkpoint:
    enabled: true
    interval: 1000
  
  cache:
    enabled: true
    ttl: 86400  # 24 hours

# 日志配置
logging:
  level: INFO
  file: ./skill-seekers-workspace/logs/workflow.log
  max_size: 10485760  # 10 MB
  backup_count: 5

# 安全配置
security:
  validate_urls: true
  rate_limit_protection: true
  max_retries: 3
  timeout: 30
```

**输出**：
- ✅ .iflow/config.yml 创建完成
- ✅ 包含所有可配置参数

#### 任务 2.3：创建 MCP 配置（.iflow/settings.json）

```json
{
  "mcpServers": {
    "skill-seekers-scraper": {
      "command": "python",
      "args": [
        "-m",
        "skill_seekers.cli.doc_scraper"
      ],
      "env": {
        "PYTHONPATH": "${workspaceFolder}/src"
      }
    },
    "skill-seekers-github": {
      "command": "python",
      "args": [
        "-m",
        "skill_seekers.cli.github_scraper"
      ],
      "env": {
        "PYTHONPATH": "${workspaceFolder}/src"
      }
    },
    "skill-seekers-pdf": {
      "command": "python",
      "args": [
        "-m",
        "skill_seekers.cli.pdf_scraper"
      ],
      "env": {
        "PYTHONPATH": "${workspaceFolder}/src"
      }
    },
    "skill-seekers-unified": {
      "command": "python",
      "args": [
        "-m",
        "skill_seekers.cli.unified_scraper"
      ],
      "env": {
        "PYTHONPATH": "${workspaceFolder}/src"
      }
    }
  }
}
```

**输出**：
- ✅ .iflow/settings.json 创建完成
- ✅ MCP 服务器配置完成

---

### 阶段三：构建和打包系统（1-2 天）

#### 任务 3.1：创建构建脚本（lib/build.js）

```javascript
// lib/build.js
const fs = require('fs-extra');
const path = require('path');

class IFlowBuilder {
  constructor() {
    this.coreDir = path.join(__dirname, '../core');
    this.iflowDir = path.join(__dirname, '../.iflow');
  }

  async build() {
    console.log('🔨 构建 iFlow 工作流...');
    
    // 1. 清理 .iflow 目录
    await this.clean();
    
    // 2. 复制 core/ 到 .iflow/
    await this.copyCoreFiles();
    
    // 3. 生成配置文件
    await this.generateConfigs();
    
    // 4. 设置脚本权限
    await this.setPermissions();
    
    console.log('✅ 构建完成！');
  }

  async clean() {
    console.log('🧹 清理 .iflow 目录...');
    await fs.emptyDir(this.iflowDir);
  }

  async copyCoreFiles() {
    console.log('📁 复制核心文件...');
    
    // 复制 agents
    await fs.copy(
      path.join(this.coreDir, 'agents'),
      path.join(this.iflowDir, 'agents')
    );
    
    // 复制 commands
    await fs.copy(
      path.join(this.coreDir, 'commands'),
      path.join(this.iflowDir, 'commands')
    );
    
    // 复制 scripts
    await fs.copy(
      path.join(this.coreDir, 'scripts'),
      path.join(this.iflowDir, 'scripts')
    );
    
    // 复制 templates
    await fs.copy(
      path.join(this.coreDir, 'templates'),
      path.join(this.iflowDir, 'templates')
    );
  }

  async generateConfigs() {
    console.log('⚙️  生成配置文件...');
    
    // 复制 workflow.md
    await fs.copy(
      path.join(this.coreDir, 'workflow.md'),
      path.join(this.iflowDir, 'workflow.md')
    );
    
    // 复制 config.yml
    await fs.copy(
      path.join(this.coreDir, 'config.yml'),
      path.join(this.iflowDir, 'config.yml')
    );
    
    // 复制 settings.json
    await fs.copy(
      path.join(this.coreDir, 'settings.json'),
      path.join(this.iflowDir, 'settings.json')
    );
  }

  async setPermissions() {
    console.log('🔐 设置脚本权限...');
    
    const scriptsDir = path.join(this.iflowDir, 'scripts', 'skill-seekers');
    const scripts = await fs.readdir(scriptsDir);
    
    for (const script of scripts) {
      if (script.endsWith('.py')) {
        await fs.chmod(path.join(scriptsDir, script), '755');
      }
    }
  }
}

// 执行构建
async function main() {
  const builder = new IFlowBuilder();
  await builder.build();
}

if (require.main === module) {
  main().catch(console.error);
}

module.exports = IFlowBuilder;
```

**输出**：
- ✅ lib/build.js 创建完成
- ✅ 自动化构建流程建立

#### 任务 3.2：创建打包脚本（lib/package.js）

```javascript
// lib/package.js
const fs = require('fs-extra');
const path = require('path');
const archiver = require('archiver');

class IFlowPackager {
  constructor(workflowName = 'skill-seekers') {
    this.workflowName = workflowName;
    this.buildDir = path.join(__dirname, '../dist');
    this.packageDir = path.join(this.buildDir, this.workflowName);
  }

  async package() {
    console.log(`📦 打包 iFlow 工作流: ${this.workflowName}`);
    
    // 1. 清理构建目录
    await this.clean();
    
    // 2. 复制运行时文件
    await this.copyRuntimeFiles();
    
    // 3. 复制文档
    await this.copyDocumentation();
    
    // 4. 生成安装配置
    await this.generateInstallConfig();
    
    // 5. 生成安装脚本
    await this.generateInstaller();
    
    // 6. 创建 .zip 包
    await this.createZip();
    
    console.log(`✅ 打包完成: ${this.buildDir}/${this.workflowName}.zip`);
  }

  async clean() {
    await fs.emptyDir(this.buildDir);
    await fs.ensureDir(this.packageDir);
  }

  async copyRuntimeFiles() {
    console.log('📁 复制运行时文件...');
    
    // 复制 .iflow 目录
    await fs.copy(
      path.join(__dirname, '../.iflow'),
      path.join(this.packageDir, '.iflow')
    );
    
    // 复制 configs 目录
    await fs.copy(
      path.join(__dirname, '../configs'),
      path.join(this.packageDir, 'configs')
    );
  }

  async copyDocumentation() {
    console.log('📄 复制文档...');
    
    await fs.copy(
      path.join(__dirname, '../README.md'),
      path.join(this.packageDir, 'README.md')
    );
    
    await fs.copy(
      path.join(__dirname, '../IFLOW.md'),
      path.join(this.packageDir, 'IFLOW.md')
    );
    
    await fs.copy(
      path.join(__dirname, '../package.json'),
      path.join(this.packageDir, 'package.json')
    );
  }

  async generateInstallConfig() {
    const config = {
      name: this.workflowName,
      version: '2.1.1',
      type: 'professional',
      namespace: 'skill-seekers',
      workspace: `${this.workflowName}-workspace`,
      dependencies: {
        python: '>=3.10',
        pip: ['skill-seekers>=2.1.1']
      },
      installSteps: [
        'copy_iflow_files',
        'create_workspace',
        'install_python_deps',
        'set_permissions',
        'verify_installation'
      ]
    };

    await fs.writeJSON(
      path.join(this.packageDir, 'install.json'),
      config,
      { spaces: 2 }
    );
  }

  async generateInstaller() {
    const installerScript = `#!/bin/bash
# Skill Seekers iFlow 工作流安装器

set -e

WORKFLOW_NAME="${this.workflowName}"
INSTALL_DIR="\\$PWD"
IFLOW_DIR="\\$INSTALL_DIR/.iflow"
WORKSPACE_DIR="\\$INSTALL_DIR/\\${WORKFLOW_NAME}-workspace"

echo "🚀 安装 Skill Seekers iFlow 工作流"

# 1. 创建 .iflow 目录
echo "📁 创建 .iflow 目录..."
mkdir -p "\\$IFLOW_DIR"

# 2. 复制核心文件
echo "📋 复制核心文件..."
cp -r .iflow/* "\\$IFLOW_DIR/"

# 3. 创建工作空间
echo "📂 创建工作空间..."
mkdir -p "\\$WORKSPACE_DIR/configs"
mkdir -p "\\$WORKSPACE_DIR/output"
mkdir -p "\\$WORKSPACE_DIR/cache"
mkdir -p "\\$WORKSPACE_DIR/logs"

# 4. 复制配置示例
echo "⚙️  复制配置示例..."
cp -r configs/* "\\$WORKSPACE_DIR/configs/"

# 5. 安装 Python 依赖
echo "📦 安装 Python 依赖..."
if command -v pip &> /dev/null; then
    pip install skill-seekers>=2.1.1
else
    echo "⚠️  警告：未找到 pip，请手动安装: pip install skill-seekers"
fi

# 6. 设置脚本权限
echo "🔐 设置脚本权限..."
find "\\$IFLOW_DIR/scripts" -name "*.py" -exec chmod +x {} \\; 2>/dev/null || true

# 7. 验证安装
echo "✅ 验证安装..."
if command -v skill-seekers &> /dev/null; then
    echo "✅ skill-seekers CLI 已安装"
    skill-seekers --version
else
    echo "⚠️  警告：skill-seekers CLI 未找到，请检查 PATH"
fi

echo ""
echo "✅ 工作流 \\$WORKFLOW_NAME 安装成功！"
echo ""
echo "📖 快速开始："
echo "  1. 查看可用配置: ls \\$WORKSPACE_DIR/configs/"
echo "  2. 抓取文档: skill-seekers scrape --config \\$WORKSPACE_DIR/configs/react.json"
echo "  3. 查看帮助: skill-seekers --help"
echo ""
echo "📚 详细文档: cat README.md"
`;

    await fs.writeFile(
      path.join(this.packageDir, 'install.sh'),
      installerScript
    );

    await fs.chmod(path.join(this.packageDir, 'install.sh'), '755');
  }

  async createZip() {
    console.log('🗜️  创建 .zip 包...');
    
    return new Promise((resolve, reject) => {
      const output = fs.createWriteStream(
        path.join(this.buildDir, `${this.workflowName}.zip`)
      );
      const archive = archiver('zip', { zlib: { level: 9 } });

      output.on('close', resolve);
      archive.on('error', reject);

      archive.pipe(output);
      archive.directory(this.packageDir, false);
      archive.finalize();
    });
  }
}

// 执行打包
async function main() {
  const packager = new IFlowPackager();
  await packager.package();
}

if (require.main === module) {
  main().catch(console.error);
}

module.exports = IFlowPackager;
```

**输出**：
- ✅ lib/package.js 创建完成
- ✅ 自动化打包流程建立

#### 任务 3.3：创建安装脚本（lib/install.js）

```javascript
// lib/install.js
const fs = require('fs-extra');
const path = require('path');
const { execSync } = require('child_process');

class IFlowInstaller {
  constructor(installDir = process.cwd()) {
    this.installDir = installDir;
    this.iflowDir = path.join(installDir, '.iflow');
    this.workspaceDir = path.join(installDir, 'skill-seekers-workspace');
  }

  async install() {
    console.log('🚀 安装 Skill Seekers iFlow 工作流');
    
    try {
      // 1. 创建目录结构
      await this.createDirectories();
      
      // 2. 复制文件
      await this.copyFiles();
      
      // 3. 安装依赖
      await this.installDependencies();
      
      // 4. 设置权限
      await this.setPermissions();
      
      // 5. 验证安装
      await this.verify();
      
      console.log('✅ 安装成功！');
      this.printQuickStart();
      
    } catch (error) {
      console.error('❌ 安装失败:', error.message);
      process.exit(1);
    }
  }

  async createDirectories() {
    console.log('📁 创建目录结构...');
    
    await fs.ensureDir(this.iflowDir);
    await fs.ensureDir(path.join(this.workspaceDir, 'configs'));
    await fs.ensureDir(path.join(this.workspaceDir, 'output'));
    await fs.ensureDir(path.join(this.workspaceDir, 'cache'));
    await fs.ensureDir(path.join(this.workspaceDir, 'logs'));
  }

  async copyFiles() {
    console.log('📋 复制文件...');
    
    // 复制 .iflow 目录
    await fs.copy('.iflow', this.iflowDir);
    
    // 复制配置示例
    await fs.copy('configs', path.join(this.workspaceDir, 'configs'));
  }

  async installDependencies() {
    console.log('📦 安装 Python 依赖...');
    
    try {
      execSync('pip install skill-seekers>=2.1.1', { stdio: 'inherit' });
    } catch (error) {
      console.warn('⚠️  警告：pip 安装失败，请手动安装: pip install skill-seekers');
    }
  }

  async setPermissions() {
    console.log('🔐 设置脚本权限...');
    
    const scriptsDir = path.join(this.iflowDir, 'scripts', 'skill-seekers');
    
    if (await fs.pathExists(scriptsDir)) {
      const scripts = await fs.readdir(scriptsDir);
      for (const script of scripts) {
        if (script.endsWith('.py')) {
          await fs.chmod(path.join(scriptsDir, script), '755');
        }
      }
    }
  }

  async verify() {
    console.log('✅ 验证安装...');
    
    try {
      const version = execSync('skill-seekers --version', { encoding: 'utf-8' });
      console.log(`✅ skill-seekers CLI 已安装: ${version.trim()}`);
    } catch (error) {
      console.warn('⚠️  警告：skill-seekers CLI 未找到，请检查 PATH');
    }
  }

  printQuickStart() {
    console.log('');
    console.log('📖 快速开始：');
    console.log(`  1. 查看可用配置: ls ${this.workspaceDir}/configs/`);
    console.log(`  2. 抓取文档: skill-seekers scrape --config ${this.workspaceDir}/configs/react.json`);
    console.log('  3. 查看帮助: skill-seekers --help');
    console.log('');
    console.log('📚 详细文档: cat README.md');
  }
}

// 执行安装
async function main() {
  const installer = new IFlowInstaller();
  await installer.install();
}

if (require.main === module) {
  main().catch(console.error);
}

module.exports = IFlowInstaller;
```

**输出**：
- ✅ lib/install.js 创建完成
- ✅ 自动化安装流程建立

---

### 阶段四：文档和示例（1 天）

#### 任务 4.1：创建 IFLOW.md

```markdown
# Skill Seekers - iFlow 工作流

## 🎯 工作流简介

Skill Seekers 是一个专业的 iFlow 工作流，可以自动将文档网站、GitHub 仓库和 PDF 文件转换为 Claude AI 技能包。

### 核心特性

- ✅ **文档抓取**：从任何文档网站自动提取内容
- ✅ **GitHub 分析**：深度代码仓库分析和 API 提取
- ✅ **PDF 处理**：从 PDF 文件提取文本、代码和表格
- ✅ **统一构建**：多源合并（文档 + GitHub + PDF）
- ✅ **AI 增强**：生成高质量 SKILL.md
- ✅ **异步高速**：2-3 倍速度提升

## 📦 安装

### 方法 1：通过 iFlow CLI 安装（推荐）

```bash
iflow install skill-seekers
```

### 方法 2：手动安装

```bash
# 1. 下载工作流包
# 2. 解压到项目目录
# 3. 运行安装脚本
./install.sh
```

## 🚀 快速开始

### 1. 抓取文档网站

```
/scrape-docs configs/react.json
```

### 2. 分析 GitHub 仓库

```
/analyze-github facebook/react
```

### 3. 提取 PDF 内容

```
/extract-pdf docs/manual.pdf --name myskill
```

### 4. 构建统一技能

```
/build-unified configs/react_unified.json
```

### 5. AI 增强技能

```
/enhance-skill output/react/
```

### 6. 打包技能

```
/package-skill output/react/
```

## 📋 可用命令

### 核心命令

- `/scrape-docs` - 抓取文档网站
- `/analyze-github` - 分析 GitHub 仓库
- `/extract-pdf` - 提取 PDF 内容
- `/build-unified` - 构建统一技能
- `/enhance-skill` - AI 增强技能
- `/package-skill` - 打包技能

### 辅助命令

- `/estimate-pages` - 估算页面数
- `/validate-config` - 验证配置文件
- `/list-configs` - 列出可用配置

## 🤖 智能代理

- **doc-scraper** - 文档抓取专家
- **github-analyzer** - GitHub 分析专家
- **pdf-extractor** - PDF 提取专家
- **unified-builder** - 统一构建专家
- **skill-enhancer** - 技能增强专家

## 📊 性能

- **抓取速度**：异步模式 ~55 页/秒（3 倍速度）
- **内存使用**：异步模式 ~40 MB（减少 66%）
- **构建时间**：小型文档 15-25 分钟，大型文档 30-45 分钟

## 📚 文档

- [完整文档](README.md)
- [故障排除](TROUBLESHOOTING.md)
- [API 文档](docs/API.md)

## 🔗 链接

- GitHub: https://github.com/yusufkaraaslan/Skill_Seekers
- PyPI: https://pypi.org/project/skill-seekers/
- 文档: https://github.com/yusufkaraaslan/Skill_Seekers#readme

## 📄 许可证

MIT License
```

**输出**：
- ✅ IFLOW.md 创建完成

#### 任务 4.2：更新 README.md

在原有 README.md 的基础上添加 iFlow 工作流相关内容：

```markdown
## 🔌 iFlow 工作流集成

Skill Seekers 现已作为 iFlow 工作流提供！

### 安装为 iFlow 工作流

```bash
iflow install skill-seekers
```

### 在 iFlow 中使用

```
/scrape-docs configs/react.json
/analyze-github facebook/react
/enhance-skill output/react/
/package-skill output/react/
```

### 详细文档

查看 [IFLOW.md](IFLOW.md) 了解完整的 iFlow 工作流使用指南。
```

**输出**：
- ✅ README.md 更新完成

#### 任务 4.3：创建使用示例

创建 `examples/iflow_usage.md`：

```markdown
# Skill Seekers iFlow 工作流使用示例

## 示例 1：为 React 创建技能

### 场景
您想为 React 框架创建一个完整的 Claude 技能包。

### 步骤

1. **抓取文档**
```
/scrape-docs configs/react.json --async --workers 8
```

2. **等待完成**（约 15-20 分钟）

3. **增强技能**
```
/enhance-skill output/react/
```

4. **打包技能**
```
/package-skill output/react/
```

5. **上传到 Claude**
- 打开 https://claude.ai/skills
- 上传 output/react.zip

### 结果
✅ 完整的 React 技能包，包含：
- 180+ 页文档
- 245+ 代码示例
- 智能分类的参考文档
- AI 增强的 SKILL.md

---

## 示例 2：分析 Django 项目（统一模式）

### 场景
您想创建一个包含 Django 文档和 GitHub 代码的完整技能，并检测文档与代码的冲突。

### 步骤

1. **使用统一配置**
```
/build-unified configs/django_unified.json
```

2. **等待完成**（约 30-45 分钟）

3. **查看冲突报告**
```
cat output/django/references/conflicts.md
```

4. **打包和上传**
```
/package-skill output/django/
```

### 结果
✅ 统一的 Django 技能包，包含：
- 完整的文档内容
- GitHub 代码分析
- API 提取和签名
- 冲突检测报告
- 单一真实来源

---

## 示例 3：从 PDF 创建技能

### 场景
您有一个 PDF 格式的技术手册，想将其转换为 Claude 技能。

### 步骤

1. **提取 PDF**
```
/extract-pdf docs/manual.pdf --name myskill --extract-tables --parallel
```

2. **增强技能**
```
/enhance-skill output/myskill/
```

3. **打包**
```
/package-skill output/myskill/
```

### 结果
✅ 从 PDF 提取的技能包，包含：
- 提取的文本内容
- 代码块识别
- 表格提取
- 智能分类

---

## 示例 4：快速迭代（使用缓存）

### 场景
您已经抓取过数据，现在想快速重建和测试不同的增强策略。

### 步骤

1. **跳过抓取，使用缓存**
```
/scrape-docs configs/react.json --skip-scrape
```

2. **尝试不同的增强**
```
/enhance-skill output/react/
```

3. **重新打包**
```
/package-skill output/react/
```

### 结果
✅ 快速迭代（1-3 分钟），无需重新抓取

---

## 示例 5：估算和测试

### 场景
您想为一个新的文档网站创建技能，但不确定页面数量。

### 步骤

1. **估算页面数**
```
/estimate-pages configs/newdocs.json
```

2. **限制页面数测试**
```
/scrape-docs configs/newdocs.json --max-pages 20
```

3. **验证质量**
```
cat output/newdocs/SKILL.md
```

4. **完整抓取**
```
/scrape-docs configs/newdocs.json
```

### 结果
✅ 安全测试，避免浪费时间在错误配置上

---

## 高级技巧

### 技巧 1：并行抓取多个框架

```
# 在不同终端中并行运行
/scrape-docs configs/react.json --async &
/scrape-docs configs/vue.json --async &
/scrape-docs configs/django.json --async &
```

### 技巧 2：自定义配置

```
# 交互式创建配置
/generate-config --interactive

# 使用自定义配置
/scrape-docs my-custom-config.json
```

### 技巧 3：批量增强

```bash
# 增强所有已构建的技能
for dir in output/*/; do
  /enhance-skill "$dir"
done
```

### 技巧 4：性能优化

```
# 小型文档
/scrape-docs configs/small.json --async --workers 4

# 大型文档
/scrape-docs configs/large.json --async --workers 8 --no-rate-limit
```

---

## 故障排除

### 问题：抓取速度慢
**解决方案**：使用异步模式
```
/scrape-docs configs/react.json --async --workers 8
```

### 问题：内存不足
**解决方案**：减少工作线程
```
/scrape-docs configs/large.json --async --workers 4
```

### 问题：配置无效
**解决方案**：验证配置
```
/validate-config configs/myconfig.json
```

### 问题：选择器不工作
**解决方案**：使用浏览器开发工具检查 CSS 选择器
```javascript
// 在浏览器控制台测试
document.querySelector('article')
document.querySelector('main')
document.querySelector('div[role="main"]')
```
```

**输出**：
- ✅ examples/iflow_usage.md 创建完成
- ✅ 包含 5 个完整示例和高级技巧

---

### 阶段五：测试和验证（1-2 天）

#### 任务 5.1：创建测试脚本

创建 `scripts/test_workflow.py`：

```python
#!/usr/bin/env python3
"""
iFlow 工作流测试脚本
验证所有组件是否正确安装和配置
"""

import os
import sys
import json
import subprocess
from pathlib import Path

class WorkflowTester:
    def __init__(self):
        self.tests_passed = 0
        self.tests_failed = 0
        self.errors = []
    
    def test_directory_structure(self):
        """测试目录结构"""
        print("📁 测试目录结构...")
        
        required_dirs = [
            '.iflow',
            '.iflow/agents/skill-seekers',
            '.iflow/commands/skill-seekers',
            '.iflow/scripts/skill-seekers',
            '.iflow/templates',
        ]
        
        for dir_path in required_dirs:
            if os.path.exists(dir_path):
                print(f"  ✅ {dir_path}")
                self.tests_passed += 1
            else:
                print(f"  ❌ {dir_path} 不存在")
                self.tests_failed += 1
                self.errors.append(f"目录不存在: {dir_path}")
    
    def test_agent_files(self):
        """测试智能代理文件"""
        print("\n🤖 测试智能代理文件...")
        
        agents = [
            'doc-scraper.md',
            'github-analyzer.md',
            'pdf-extractor.md',
            'unified-builder.md',
            'skill-enhancer.md',
        ]
        
        for agent in agents:
            agent_path = f'.iflow/agents/skill-seekers/{agent}'
            if os.path.exists(agent_path):
                print(f"  ✅ {agent}")
                self.tests_passed += 1
            else:
                print(f"  ❌ {agent} 不存在")
                self.tests_failed += 1
                self.errors.append(f"代理文件不存在: {agent}")
    
    def test_command_files(self):
        """测试斜杠命令文件"""
        print("\n⚡ 测试斜杠命令文件...")
        
        commands = [
            'scrape-docs.md',
            'analyze-github.md',
            'extract-pdf.md',
            'build-unified.md',
            'enhance-skill.md',
            'package-skill.md',
        ]
        
        for command in commands:
            command_path = f'.iflow/commands/skill-seekers/{command}'
            if os.path.exists(command_path):
                print(f"  ✅ {command}")
                self.tests_passed += 1
            else:
                print(f"  ❌ {command} 不存在")
                self.tests_failed += 1
                self.errors.append(f"命令文件不存在: {command}")
    
    def test_script_files(self):
        """测试运行时脚本"""
        print("\n📦 测试运行时脚本...")
        
        scripts = [
            'run_scraper.py',
            'run_github.py',
            'run_pdf.py',
            'run_unified.py',
            'run_enhance.py',
        ]
        
        for script in scripts:
            script_path = f'.iflow/scripts/skill-seekers/{script}'
            if os.path.exists(script_path):
                # 检查执行权限
                if os.access(script_path, os.X_OK):
                    print(f"  ✅ {script} (可执行)")
                    self.tests_passed += 1
                else:
                    print(f"  ⚠️  {script} (无执行权限)")
                    self.tests_passed += 1
            else:
                print(f"  ❌ {script} 不存在")
                self.tests_failed += 1
                self.errors.append(f"脚本文件不存在: {script}")
    
    def test_config_files(self):
        """测试配置文件"""
        print("\n⚙️  测试配置文件...")
        
        configs = [
            '.iflow/workflow.md',
            '.iflow/config.yml',
            '.iflow/settings.json',
        ]
        
        for config in configs:
            if os.path.exists(config):
                print(f"  ✅ {config}")
                self.tests_passed += 1
            else:
                print(f"  ❌ {config} 不存在")
                self.tests_failed += 1
                self.errors.append(f"配置文件不存在: {config}")
    
    def test_cli_installation(self):
        """测试 CLI 安装"""
        print("\n🔧 测试 CLI 安装...")
        
        try:
            result = subprocess.run(
                ['skill-seekers', '--version'],
                capture_output=True,
                text=True,
                timeout=5
            )
            
            if result.returncode == 0:
                print(f"  ✅ skill-seekers CLI 已安装: {result.stdout.strip()}")
                self.tests_passed += 1
            else:
                print(f"  ❌ skill-seekers CLI 返回错误")
                self.tests_failed += 1
                self.errors.append("CLI 返回错误")
                
        except FileNotFoundError:
            print(f"  ❌ skill-seekers CLI 未找到")
            self.tests_failed += 1
            self.errors.append("CLI 未安装")
        except Exception as e:
            print(f"  ❌ CLI 测试失败: {str(e)}")
            self.tests_failed += 1
            self.errors.append(f"CLI 测试失败: {str(e)}")
    
    def test_workspace(self):
        """测试工作空间"""
        print("\n📂 测试工作空间...")
        
        workspace_dirs = [
            'skill-seekers-workspace',
            'skill-seekers-workspace/configs',
            'skill-seekers-workspace/output',
            'skill-seekers-workspace/cache',
            'skill-seekers-workspace/logs',
        ]
        
        for dir_path in workspace_dirs:
            if os.path.exists(dir_path):
                print(f"  ✅ {dir_path}")
                self.tests_passed += 1
            else:
                print(f"  ⚠️  {dir_path} 不存在（将在首次运行时创建）")
                self.tests_passed += 1
    
    def print_summary(self):
        """打印测试总结"""
        print("\n" + "="*60)
        print("📊 测试总结")
        print("="*60)
        print(f"✅ 通过: {self.tests_passed}")
        print(f"❌ 失败: {self.tests_failed}")
        print(f"📊 总计: {self.tests_passed + self.tests_failed}")
        
        if self.tests_failed > 0:
            print("\n❌ 发现问题:")
            for i, error in enumerate(self.errors, 1):
                print(f"  {i}. {error}")
            print("\n💡 建议:")
            print("  1. 运行构建脚本: node lib/build.js")
            print("  2. 运行安装脚本: ./install.sh")
            print("  3. 检查 Python 依赖: pip install skill-seekers")
            return False
        else:
            print("\n✅ 所有测试通过！工作流已正确安装。")
            print("\n🚀 快速开始:")
            print("  /scrape-docs configs/react.json")
            print("  /analyze-github facebook/react")
            print("  /enhance-skill output/react/")
            return True
    
    def run_all_tests(self):
        """运行所有测试"""
        print("🧪 开始测试 Skill Seekers iFlow 工作流\n")
        
        self.test_directory_structure()
        self.test_agent_files()
        self.test_command_files()
        self.test_script_files()
        self.test_config_files()
        self.test_cli_installation()
        self.test_workspace()
        
        success = self.print_summary()
        return 0 if success else 1

def main():
    tester = WorkflowTester()
    return tester.run_all_tests()

if __name__ == "__main__":
    sys.exit(main())
```

**输出**：
- ✅ scripts/test_workflow.py 创建完成
- ✅ 自动化测试脚本建立

#### 任务 5.2：运行完整测试

```bash
# 1. 构建工作流
node lib/build.js

# 2. 运行测试
python scripts/test_workflow.py

# 3. 验证输出
# 预期：所有测试通过
```

**输出**：
- ✅ 构建成功
- ✅ 所有测试通过

#### 任务 5.3：打包和验证

```bash
# 1. 打包工作流
node lib/package.js

# 2. 验证打包结果
ls -lh dist/skill-seekers.zip

# 3. 解压验证
unzip -t dist/skill-seekers.zip
```

**输出**：
- ✅ 打包成功
- ✅ .zip 文件完整

---

### 阶段六：文档完善和发布准备（1 天）

#### 任务 6.1：创建 package.json

```json
{
  "name": "skill-seekers-iflow",
  "version": "2.1.1",
  "description": "iFlow workflow for Skill Seekers - Convert documentation websites, GitHub repos, and PDFs into Claude AI skills",
  "main": "lib/install.js",
  "scripts": {
    "build": "node lib/build.js",
    "package": "node lib/package.js",
    "test": "python scripts/test_workflow.py",
    "install-workflow": "node lib/install.js"
  },
  "keywords": [
    "iflow",
    "workflow",
    "claude",
    "ai",
    "documentation",
    "scraping",
    "skills"
  ],
  "author": "Yusuf Karaaslan",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/yusufkaraaslan/Skill_Seekers.git"
  },
  "dependencies": {
    "fs-extra": "^11.0.0",
    "archiver": "^6.0.0"
  },
  "devDependencies": {},
  "engines": {
    "node": ">=14.0.0"
  },
  "iflow": {
    "workflow": {
      "name": "skill-seekers",
      "version": "2.1.1",
      "namespace": "skill-seekers",
      "type": "professional"
    }
  }
}
```

**输出**：
- ✅ package.json 创建完成

#### 任务 6.2：更新 .gitignore

```gitignore
# 添加 iFlow 相关忽略规则

# 构建输出
dist/
*.zip

# 工作空间
skill-seekers-workspace/

# Node.js
node_modules/
package-lock.json

# Python（保持原有）
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# 测试（保持原有）
.pytest_cache/
.coverage
htmlcov/
.tox/

# IDE（保持原有）
.vscode/
.idea/
*.swp
*.swo
*~

# 输出（保持原有）
output/
```

**输出**：
- ✅ .gitignore 更新完成

#### 任务 6.3：创建发布检查清单

创建 `RELEASE_CHECKLIST.md`：

```markdown
# Skill Seekers iFlow 工作流发布检查清单

## 📋 发布前检查

### 代码和结构
- [ ] 所有代理文件已创建（5 个）
- [ ] 所有命令文件已创建（6 个）
- [ ] 所有脚本文件已创建（5 个）
- [ ] 所有模板文件已创建（3 个）
- [ ] 配置文件已创建（workflow.md, config.yml, settings.json）

### 构建和打包
- [ ] 构建脚本运行成功（`node lib/build.js`）
- [ ] 打包脚本运行成功（`node lib/package.js`）
- [ ] 安装脚本运行成功（`node lib/install.js`）
- [ ] .zip 文件完整且可解压

### 测试
- [ ] 所有单元测试通过（`pytest tests/`）
- [ ] 工作流测试通过（`python scripts/test_workflow.py`）
- [ ] CLI 命令可用（`skill-seekers --version`）
- [ ] 示例命令可执行

### 文档
- [ ] IFLOW.md 完整
- [ ] README.md 已更新
- [ ] examples/iflow_usage.md 完整
- [ ] 所有代理和命令都有文档
- [ ] CHANGELOG 已更新

### 兼容性
- [ ] Python 3.10+ 兼容
- [ ] Node.js 14+ 兼容
- [ ] macOS 测试通过
- [ ] Linux 测试通过
- [ ] Windows 测试通过（如适用）

### 安全性
- [ ] 无硬编码密钥或凭证
- [ ] 路径遍历防护
- [ ] 输入验证完整
- [ ] 依赖项无已知漏洞

## 📦 发布步骤

### 1. 最终构建
```bash
# 清理
rm -rf dist/ .iflow/

# 构建
node lib/build.js

# 打包
node lib/package.js
```

### 2. 测试打包结果
```bash
# 解压到临时目录
mkdir -p /tmp/test-install
cd /tmp/test-install
unzip /path/to/dist/skill-seekers.zip

# 运行安装
./install.sh

# 测试命令
skill-seekers --version
skill-seekers scrape --help
```

### 3. 创建 GitHub Release
- [ ] 创建新的 Git tag（v2.1.1-iflow）
- [ ] 推送 tag 到 GitHub
- [ ] 创建 GitHub Release
- [ ] 上传 skill-seekers.zip
- [ ] 编写 Release Notes

### 4. 更新文档
- [ ] 更新主 README.md
- [ ] 更新 CHANGELOG.md
- [ ] 添加 iFlow 安装说明

### 5. 社区通知
- [ ] 发布 GitHub Discussion
- [ ] 更新项目看板
- [ ] 通知贡献者

## ✅ 发布后验证

### 安装测试
- [ ] 从 GitHub Release 下载
- [ ] 解压和安装
- [ ] 运行基本命令
- [ ] 验证所有功能

### 文档测试
- [ ] 所有链接可访问
- [ ] 示例代码可运行
- [ ] 截图清晰准确

### 反馈收集
- [ ] 监控 GitHub Issues
- [ ] 收集用户反馈
- [ ] 记录改进建议

## 📝 版本信息

- **版本**: 2.1.1-iflow
- **发布日期**: [填写日期]
- **主要变更**: 
  - ✅ 改造为 iFlow 工作流
  - ✅ 添加 5 个智能代理
  - ✅ 添加 6 个斜杠命令
  - ✅ 完整的构建和打包系统
  - ✅ 自动化安装脚本

## 🔗 相关链接

- GitHub 仓库: https://github.com/yusufkaraaslan/Skill_Seekers
- PyPI 包: https://pypi.org/project/skill-seekers/
- 文档: https://github.com/yusufkaraaslan/Skill_Seekers#readme
```

**输出**：
- ✅ RELEASE_CHECKLIST.md 创建完成

---

## 📊 改造完成后的目录对比

### 开发者目录（改造后）

```
Skill_Seekers/
├── core/                           # 🌟 新增：统一开发源
│   ├── agents/skill-seekers/       # 5 个智能代理
│   ├── commands/skill-seekers/     # 6 个斜杠命令
│   ├── scripts/skill-seekers/      # 5 个运行时脚本
│   └── templates/                  # 3 个模板文件
├── .iflow/                         # 🌟 新增：运行时配置
│   ├── workflow.md
│   ├── config.yml
│   └── settings.json
├── lib/                            # 🌟 新增：构建工具
│   ├── build.js
│   ├── package.js
│   └── install.js
├── scripts/                        # 🌟 新增：开发脚本
│   ├── build_iflow.py
│   └── test_workflow.py
├── examples/                       # 🌟 新增：使用示例
│   └── iflow_usage.md
├── src/                            # ✅ 保持：原有源代码
├── tests/                          # ✅ 保持：原有测试
├── configs/                        # ✅ 保持：原有配置
├── docs/                           # ✅ 保持：原有文档
├── package.json                    # 🌟 新增：Node.js 配置
├── IFLOW.md                        # 🌟 新增：iFlow 说明
├── pyproject.toml                  # ✅ 保持：Python 配置
└── README.md                       # ✅ 更新：添加 iFlow 内容
```

### 用户目录（安装后）

```
user-project/
├── .iflow/                         # 从 core/ 复制
│   ├── workflow.md
│   ├── config.yml
│   ├── settings.json
│   ├── agents/skill-seekers/       # 5 个代理
│   ├── commands/skill-seekers/     # 6 个命令
│   ├── scripts/skill-seekers/      # 5 个脚本
│   └── templates/                  # 3 个模板
├── skill-seekers-workspace/        # 用户数据目录
│   ├── configs/                    # 24 个预设配置
│   ├── output/                     # 生成的技能包
│   ├── cache/                      # 缓存文件
│   └── logs/                       # 日志文件
└── 用户原有文件...
```

---

## 🎯 改造成果

### 新增功能

1. **5 个智能代理**
   - doc-scraper - 文档抓取专家
   - github-analyzer - GitHub 分析专家
   - pdf-extractor - PDF 提取专家
   - unified-builder - 统一构建专家
   - skill-enhancer - 技能增强专家

2. **6 个斜杠命令**
   - /scrape-docs - 抓取文档网站
   - /analyze-github - 分析 GitHub 仓库
   - /extract-pdf - 提取 PDF 内容
   - /build-unified - 构建统一技能
   - /enhance-skill - AI 增强技能
   - /package-skill - 打包技能

3. **完整的构建系统**
   - 自动化构建（core → .iflow）
   - 自动化打包（生成 .zip）
   - 自动化安装（一键部署）

4. **专业文档**
   - IFLOW.md - 工作流说明
   - examples/iflow_usage.md - 使用示例
   - 更新的 README.md

### 保持兼容性

- ✅ 原有 CLI 功能完全保留
- ✅ 原有测试全部通过（427 个）
- ✅ 原有配置文件继续可用（24 个）
- ✅ PyPI 包继续可用

### 新增价值

- ✅ 自然语言交互（通过智能代理）
- ✅ 简化的命令接口（斜杠命令）
- ✅ 更好的可移植性（单一源原则）
- ✅ 更容易分享（标准 iFlow 格式）
- ✅ 更好的文档（完整示例）

---

## 📅 时间估算

| 阶段 | 任务 | 预计时间 | 累计时间 |
|------|------|----------|----------|
| 阶段一 | 项目结构重组 | 1-2 天 | 1-2 天 |
| 阶段二 | iFlow 配置文件 | 1 天 | 2-3 天 |
| 阶段三 | 构建和打包系统 | 1-2 天 | 3-5 天 |
| 阶段四 | 文档和示例 | 1 天 | 4-6 天 |
| 阶段五 | 测试和验证 | 1-2 天 | 5-8 天 |
| 阶段六 | 文档完善和发布 | 1 天 | 6-9 天 |

**总计**: 6-9 天

---

## ✅ 验收标准

### 功能验收

- [ ] 所有智能代理正常工作
- [ ] 所有斜杠命令可执行
- [ ] 构建脚本运行成功
- [ ] 打包脚本生成有效 .zip
- [ ] 安装脚本正确部署

### 质量验收

- [ ] 所有原有测试通过（427 个）
- [ ] 新增工作流测试通过
- [ ] 代码质量符合规范
- [ ] 文档完整准确

### 兼容性验收

- [ ] 原有 CLI 功能保持
- [ ] 原有配置文件可用
- [ ] Python 3.10+ 兼容
- [ ] Node.js 14+ 兼容

### 文档验收

- [ ] IFLOW.md 完整
- [ ] 使用示例完整
- [ ] API 文档更新
- [ ] README 更新

---

## 🚀 下一步行动

### 立即开始

1. **创建 core/ 目录结构**
   ```bash
   mkdir -p core/agents/skill-seekers
   mkdir -p core/commands/skill-seekers
   mkdir -p core/scripts/skill-seekers
   mkdir -p core/templates
   ```

2. **创建第一个智能代理**
   - 从 doc-scraper.md 开始
   - 参考本计划中的模板

3. **创建第一个斜杠命令**
   - 从 scrape-docs.md 开始
   - 参考本计划中的模板

### 持续改进

1. **收集用户反馈**
   - 监控 GitHub Issues
   - 收集使用体验

2. **优化性能**
   - 改进构建速度
   - 优化打包大小

3. **扩展功能**
   - 添加更多智能代理
   - 支持更多命令

---

## 📞 支持和反馈

### 获取帮助

- **GitHub Issues**: https://github.com/yusufkaraaslan/Skill_Seekers/issues
- **文档**: https://github.com/yusufkaraaslan/Skill_Seekers#readme
- **社区**: GitHub Discussions

### 贡献

欢迎贡献！请查看：
- [CONTRIBUTING.md](CONTRIBUTING.md)
- [开发指南](docs/DEVELOPMENT.md)

---

## 📝 变更日志

### v2.1.1-iflow (改造版本)

**新增**：
- ✅ 5 个智能代理
- ✅ 6 个斜杠命令
- ✅ 完整的构建和打包系统
- ✅ 自动化安装脚本
- ✅ 专业文档和示例

**保持**：
- ✅ 所有原有功能
- ✅ 427 个测试全部通过
- ✅ PyPI 包继续可用

**改进**：
- ✅ 更好的可移植性
- ✅ 更容易分享
- ✅ 更简单的使用方式

---

## 🎉 总结

本改造计划将 Skill Seekers 项目成功转换为符合 iFlow 工作流规范的专业工具型工作流，同时保持了所有原有功能和兼容性。通过添加智能代理、斜杠命令和完整的构建系统，项目将获得更好的可移植性、更容易分享和更简单的使用方式。

预计改造时间为 **6-9 天**，涵盖从项目结构重组到文档完善和发布准备的全部流程。

---

**文档版本**: 1.0  
**创建日期**: 2025-12-18  
**最后更新**: 2025-12-18  
**作者**: iFlow CLI 助手
