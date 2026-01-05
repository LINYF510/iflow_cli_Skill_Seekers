# Smart Scraper - 智能文档爬取器

## 功能特性

Smart Scraper 是一个基于路径感知的智能文档爬取器，具有以下特性：

### 1. 同站点限制
- 只抓取与入口 URL 相同域名下的页面
- 自动过滤外部链接

### 2. 路径级别限制
- 只抓取入口 URL 同级路径或子路径下的页面
- 不会抓取更高层级的页面（例如从 `/docs/api` 不会抓取根路径 `/`）

### 3. 跳转次数限制
- 默认最多跳转 3 次（可配置）
- 使用广度优先搜索（BFS）策略
- 避免无限递归爬取

### 4. 智能过滤
- 自动跳过文件下载链接（PDF、ZIP 等）
- 跳过登录、注册等非内容页面
- 移除 URL 片段（#anchor）
- 避免重复抓取

## 使用方法

### 基本用法

```bash
python smart_scraper.py --url https://platform.iflow.cn/cli/quickstart
```

### 自定义参数

```bash
# 自定义输出目录
python smart_scraper.py --url https://react.dev --output output/react

# 增加最大跳转次数和页面数
python smart_scraper.py --url https://docs.python.org --max-hops 4 --max-pages 200

# 更快的爬取速度（降低速率限制）
python smart_scraper.py --url https://vuejs.org --rate-limit 0.1

# 启用详细日志
python smart_scraper.py --url https://example.com --verbose
```

### 通过 generate_skill.py 使用

```bash
# 使用智能爬取模式生成 skill
python generate_skill.py \
  --name iflow-cli \
  --description "iFlow CLI documentation" \
  --urls https://platform.iflow.cn/cli/quickstart \
  --smart-scrape
```

## 参数说明

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `--url` | 入口 URL（必需） | - |
| `--output` | 输出目录 | output/ |
| `--max-hops` | 最大跳转次数 | 3 |
| `--max-pages` | 最大抓取页面数 | 100 |
| `--rate-limit` | 请求间隔（秒） | 0.5 |
| `--verbose` | 启用详细日志 | False |

## 爬取规则详解

### 入口 URL 示例

假设入口 URL 为：`https://www.example.com/docs/api`

### ✅ 允许抓取的 URL

1. **同级路径**
   - `https://www.example.com/docs/changelog`
   - `https://www.example.com/docs/tutorial`

2. **子路径**
   - `https://www.example.com/docs/api/authentication`
   - `https://www.example.com/docs/api/endpoints/users`

3. **同级路径的子路径**
   - `https://www.example.com/docs/protocol/def`
   - `https://www.example.com/docs/guide/getting-started`

### ❌ 不允许抓取的 URL

1. **不同域名**
   - `https://www.anotherexample.com`
   - `https://docs.example.com`（如果入口是 `www.example.com`）

2. **更高层级路径**
   - `https://www.example.com/`
   - `https://www.example.com/products`

3. **不同路径分支**
   - `https://www.example.com/blogs`
   - `https://www.example.com/community`

4. **文件下载**
   - `https://www.example.com/docs/api.pdf`
   - `https://www.example.com/downloads/archive.zip`

5. **非内容页面**
   - `https://www.example.com/login`
   - `https://www.example.com/register`
   - `https://www.example.com/search`

## 输出结构

```
output/
└── {skill_name}_data/
    ├── pages/
    │   ├── page_title_abc123.json
    │   ├── another_title_def456.json
    │   └── ...
    └── summary.json
```

### 页面数据格式

每个页面的 JSON 文件包含：

```json
{
  "url": "https://example.com/docs/api",
  "depth": 0,
  "title": "API Documentation",
  "content": "Page content text...",
  "headings": [
    {
      "level": "h1",
      "text": "API Documentation",
      "id": "api-documentation"
    }
  ],
  "code_samples": [
    {
      "code": "console.log('Hello');",
      "language": "javascript"
    }
  ],
  "links": [
    "https://example.com/docs/api/authentication",
    "https://example.com/docs/api/endpoints"
  ]
}
```

### 摘要文件格式

```json
{
  "entry_url": "https://example.com/docs/api",
  "entry_host": "www.example.com",
  "entry_path": "/docs/api",
  "entry_depth": 2,
  "max_hops": 3,
  "max_pages": 100,
  "total_pages": 25,
  "total_urls": 30,
  "pages": [
    {
      "url": "https://example.com/docs/api",
      "title": "API Documentation",
      "depth": 0
    }
  ]
}
```

## 与传统爬取器的对比

| 特性 | 传统爬取器 | 智能爬取器 |
|------|-----------|-----------|
| 路径限制 | 仅基于域名 | 基于域名 + 路径级别 |
| 跳转控制 | 无限制 | 最多 3 次跳转 |
| 爬取范围 | 整个站点 | 特定路径分支 |
| 适用场景 | 完整文档站点 | 特定主题文档 |
| 精确度 | 较低 | 较高 |

## 最佳实践

### 1. 选择合适的入口 URL

选择文档的根目录或主要章节入口：

```bash
# ✅ 推荐：从文档根目录开始
python smart_scraper.py --url https://docs.example.com

# ✅ 推荐：从特定章节开始
python smart_scraper.py --url https://docs.example.com/api

# ❌ 不推荐：从深层页面开始（可能遗漏相关内容）
python smart_scraper.py --url https://docs.example.com/api/v2/users
```

### 2. 调整参数

根据文档大小调整参数：

```bash
# 小型文档（< 50 页）
python smart_scraper.py --url https://example.com/docs --max-pages 50

# 中型文档（50-200 页）
python smart_scraper.py --url https://example.com/docs --max-pages 200 --max-hops 4

# 大型文档（> 200 页）
python smart_scraper.py --url https://example.com/docs --max-pages 500 --max-hops 5
```

### 3. 使用速率限制

避免对服务器造成过大压力：

```bash
# 保守设置（对服务器友好）
python smart_scraper.py --url https://example.com/docs --rate-limit 1.0

# 标准设置（平衡速度和服务器负载）
python smart_scraper.py --url https://example.com/docs --rate-limit 0.5

# 激进设置（仅用于小型文档或本地测试）
python smart_scraper.py --url https://example.com/docs --rate-limit 0.1
```

## 故障排除

### 问题：抓取页面过少

**可能原因**：
- 入口 URL 选择不当
- max-hops 或 max-pages 设置过低

**解决方案**：
```bash
# 增加跳转次数
python smart_scraper.py --url https://example.com/docs --max-hops 5

# 增加最大页面数
python smart_scraper.py --url https://example.com/docs --max-pages 200

# 从更上层的路径开始
python smart_scraper.py --url https://example.com/docs
```

### 问题：抓取到不相关的内容

**可能原因**：
- 入口 URL 路径过于宽泛

**解决方案**：
```bash
# 从更具体的路径开始
python smart_scraper.py --url https://example.com/docs/api

# 减少跳转次数
python smart_scraper.py --url https://example.com/docs --max-hops 2
```

### 问题：爬取速度慢

**可能原因**：
- rate-limit 设置过高

**解决方案**：
```bash
# 降低速率限制
python smart_scraper.py --url https://example.com/docs --rate-limit 0.1
```

## 技术细节

### 深度计算算法

```python
def calculate_depth(from_url: str, to_url: str) -> int:
    """
    计算两个 URL 之间的跳转次数

    示例：
    - from: https://example.com/docs/api
    - to: https://example.com/docs/api/users
    - depth: 1 (向下 1 层)

    - from: https://example.com/docs/api/users
    - to: https://example.com/docs/guide
    - depth: 2 (向上 1 层 + 向下 1 层)
    """
    # 计算路径差异
    # 返回跳转次数
```

### URL 验证规则

```python
def is_valid_url(self, url: str, current_depth: int) -> bool:
    """
    验证 URL 是否应该被抓取

    检查项：
    1. 相同域名
    2. 路径级别不低于入口 URL
    3. 不超过最大跳转次数
    4. 未被访问过
    5. 不是文件下载
    6. 不是非内容页面
    """
```

### 爬取策略

使用广度优先搜索（BFS）：
1. 从入口 URL 开始（深度 0）
2. 抓取页面并提取链接
3. 将链接添加到队列（深度 +1）
4. 重复直到队列为空或达到限制

## 贡献

欢迎提交问题和改进建议！

## 许可证

与 Skill_Seekers 项目保持一致。