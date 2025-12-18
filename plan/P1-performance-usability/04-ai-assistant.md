# AI 驱动的帮助系统

## 📋 产品需求文档（PRD）

### 1. 背景和动机

**现状问题**：
- 错误信息不够友好（技术性太强）
- 用户需要手动查找文档（效率低）
- 配置错误难以排查（试错成本高）
- 缺乏智能建议（无法优化）

**用户痛点**：
```
场景 1：选择器配置错误
当前体验：
  ❌ Error: No content extracted
  
用户困惑：
  - 为什么没有提取到内容？
  - 选择器哪里错了？
  - 应该用什么选择器？
  - 需要花 10-20 分钟查文档和调试

期望体验：
  ❌ 错误：无法提取内容
  
  🤖 AI 分析：
  问题：CSS 选择器 'article' 在目标网站不存在
  
  建议方案：
  1. 尝试选择器：'main'
  2. 尝试选择器：'div[role="main"]'
  3. 尝试选择器：'.content'
  
  快速测试：
  $ skill-seekers test-selector https://react.dev/ 'main'
  ✓ 选择器 'main' 有效，提取到 1,234 字符
  
  📚 相关文档：docs/troubleshooting.md#selector-issues
  
  用户节省：10-20 分钟 → 1-2 分钟
```

**业务价值**：
- **降低门槛**：新手上手时间从 2 小时降到 15 分钟
- **提升效率**：问题解决时间减少 80%
- **减少支持**：自助解决率从 40% 提升到 80%
- **用户满意度**：从 3.5/5 提升到 4.5/5

---

### 2. 目标用户和场景

**目标用户**：
- 新手用户（第一次使用）
- 配置调试者（遇到问题）
- 性能优化者（寻求建议）
- 高级用户（探索最佳实践）

**核心场景**：

#### 场景 1：错误诊断和修复
```
用户操作：
1. 运行：skill-seekers scrape --config configs/mysite.json
2. 遇到错误：❌ Error: Connection timeout

AI 助手介入：
  🤖 AI 分析：
  
  错误类型：网络连接超时
  可能原因：
  1. 目标网站响应慢（最常见）
  2. 网络不稳定
  3. 速率限制触发
  
  建议方案：
  1. 增加超时时间：
     在配置中添加：
     {
       "timeout": 60,  // 从 30 秒增加到 60 秒
       "rate_limit": 1.0  // 从 0.5 秒增加到 1.0 秒
     }
  
  2. 启用重试机制：
     {
       "retry": {
         "enabled": true,
         "max_retries": 3,
         "backoff": 2.0
       }
     }
  
  3. 检查网络连接：
     $ ping docs.example.com
     $ curl -I https://docs.example.com
  
  💡 自动修复：
  是否自动应用建议 1？(Y/n):

用户体验：
- 从"不知道怎么办"到"有明确方案"
- 从"手动查文档"到"自动建议"
- 从"反复试错"到"一次成功"
```

#### 场景 2：配置优化建议
```
用户操作：
1. 运行：skill-seekers scrape --config configs/react.json
2. 抓取完成，但速度慢（30 分钟）

AI 助手分析：
  🤖 性能分析报告：
  
  当前配置：
  - 模式：同步
  - 速率限制：0.5 秒
  - 最大页面：200
  
  性能瓶颈：
  1. 未启用异步模式（损失 3 倍速度）
  2. 速率限制过于保守（可以更快）
  3. 未启用缓存（重复请求）
  
  优化建议：
  {
    "async": true,           // ✅ 启用异步
    "workers": 8,            // ✅ 8 个工作线程
    "rate_limit": 0.2,       // ✅ 提高速率
    "cache": {
      "enabled": true        // ✅ 启用缓存
    }
  }
  
  预期效果：
  - 速度提升：3-5 倍
  - 时间节省：从 30 分钟到 6-10 分钟
  
  💡 一键优化：
  $ skill-seekers optimize configs/react.json --apply

用户体验：
- 自动发现性能问题
- 提供具体优化方案
- 一键应用优化
```

#### 场景 3：交互式学习
```
新手用户：
  用户："我想抓取一个文档网站，但不知道怎么开始"
  
  AI 助手：
  🤖 欢迎使用 Skill Seekers！让我帮您快速上手。
  
  请告诉我：
  1. 文档网站的 URL？
     例如：https://react.dev/
  
  用户："https://mydocs.com"
  
  AI 助手：
  ✓ 检测到文档网站：https://mydocs.com
  
  让我快速分析一下...
  
  📊 分析结果：
  - 页面数：约 500 页
  - 主内容选择器：'article'
  - 预计时间：10-15 分钟
  
  💡 我已为您生成配置：
  {
    "name": "mydocs",
    "base_url": "https://mydocs.com",
    "selectors": {
      "main_content": "article",
      "title": "h1"
    },
    "max_pages": 500
  }
  
  下一步：
  1. 查看配置：cat configs/mydocs.json
  2. 开始抓取：skill-seekers scrape --config configs/mydocs.json
  3. 需要帮助：skill-seekers help scrape
  
  要我帮您开始抓取吗？(Y/n):

用户体验：
- 零学习曲线
- 对话式引导
- 自动配置生成
```

---

### 3. 功能需求

#### 3.1 核心功能

**FR-1：智能错误分析**
- **描述**：自动分析错误并提供解决方案
- **输入**：错误信息 + 上下文
- **输出**：
  - 错误原因分析
  - 3-5 个解决方案（按优先级排序）
  - 相关文档链接
  - 快速修复命令
- **覆盖错误类型**：
  - 网络错误（连接超时、DNS 失败）
  - 配置错误（选择器无效、URL 模式错误）
  - 权限错误（GitHub token、API key）
  - 资源错误（磁盘满、内存不足）

**FR-2：配置优化建议**
- **描述**：分析配置并提供优化建议
- **分析维度**：
  - 性能（速度、资源使用）
  - 质量（内容完整性、分类准确性）
  - 可靠性（错误率、重试策略）
- **建议类型**：
  - 参数调整（rate_limit, workers）
  - 功能启用（async, cache, distributed）
  - 最佳实践（选择器、URL 模式）

**FR-3：交互式帮助**
- **描述**：命令行中的即时帮助
- **触发方式**：
  ```bash
  # 命令后加 ?
  skill-seekers scrape ?
  
  # 专门的帮助命令
  skill-seekers help scrape
  
  # 错误时自动触发
  ❌ Error → 🤖 AI 分析
  ```
- **帮助内容**：
  - 命令用法和参数
  - 常见示例
  - 相关命令
  - 故障排除

**FR-4：最佳实践推荐**
- **描述**：基于项目特征推荐最佳实践
- **分析因素**：
  - 文档类型（API 文档、教程、博客）
  - 文档规模（小、中、大）
  - 网站特征（静态、动态、SPA）
- **推荐内容**：
  - 选择器策略
  - 抓取参数
  - 分类规则
  - 后处理步骤

**FR-5：上下文感知**
- **描述**：根据用户历史和项目上下文提供建议
- **上下文信息**：
  - 当前命令
  - 最近错误
  - 项目配置
  - 用户历史
- **个性化**：
  - 记住用户偏好
  - 学习常见问题
  - 适应用户水平

---

### 4. 技术设计

#### 4.1 AI 助手架构

```
┌─────────────────────────────────────────┐
│          User Interface (CLI)            │
└────────────────┬────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────┐
│           AI Assistant                   │
│  ┌──────────────────────────────────┐  │
│  │    Context Collector              │  │
│  │  - Current command                │  │
│  │  - Recent errors                  │  │
│  │  - Project config                 │  │
│  │  - User history                   │  │
│  └──────────────┬───────────────────┘  │
│                 │                       │
│                 ▼                       │
│  ┌──────────────────────────────────┐  │
│  │    Analyzer                       │  │
│  │  - Error analyzer                 │  │
│  │  - Config analyzer                │  │
│  │  - Performance analyzer           │  │
│  └──────────────┬───────────────────┘  │
│                 │                       │
│                 ▼                       │
│  ┌──────────────────────────────────┐  │
│  │    Solution Generator             │  │
│  │  - Rule-based solutions           │  │
│  │  - AI-powered suggestions         │  │
│  │  - Best practices                 │  │
│  └──────────────┬───────────────────┘  │
│                 │                       │
│                 ▼                       │
│  ┌──────────────────────────────────┐  │
│  │    Response Formatter             │  │
│  │  - Friendly messages              │  │
│  │  - Code examples                  │  │
│  │  - Links to docs                  │  │
│  └──────────────────────────────────┘  │
└─────────────────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────┐
│        Knowledge Base                    │
│  - Error patterns                        │
│  - Solution templates                    │
│  - Best practices                        │
│  - Documentation index                   │
└─────────────────────────────────────────┘
```

#### 4.2 核心实现

```python
# core/assistant/ai_assistant.py

from typing import Dict, List, Optional
from dataclasses import dataclass
import anthropic

@dataclass
class AssistantContext:
    """助手上下文"""
    command: str
    args: Dict
    error: Optional[Exception]
    config: Optional[Dict]
    history: List[Dict]
    environment: Dict

@dataclass
class AssistantResponse:
    """助手响应"""
    analysis: str                    # 问题分析
    solutions: List[Dict]            # 解决方案列表
    examples: List[str]              # 代码示例
    docs_links: List[str]            # 文档链接
    quick_fix: Optional[str]         # 快速修复命令

class AIAssistant:
    """AI 助手"""
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = config or {}
        self.enabled = self.config.get('enabled', True)
        
        # 初始化 Claude 客户端（如果配置了 API key）
        api_key = self.config.get('api_key') or os.getenv('ANTHROPIC_API_KEY')
        if api_key:
            self.client = anthropic.Anthropic(api_key=api_key)
            self.mode = 'api'
        else:
            self.client = None
            self.mode = 'rule-based'  # 降级到基于规则
        
        # 加载知识库
        self.knowledge_base = self._load_knowledge_base()
    
    def analyze_error(
        self,
        error: Exception,
        context: AssistantContext
    ) -> AssistantResponse:
        """
        分析错误并提供解决方案
        
        流程：
        1. 识别错误类型
        2. 收集上下文信息
        3. 生成解决方案
        4. 格式化响应
        """
        # 识别错误类型
        error_type = self._identify_error_type(error)
        
        # 基于规则的快速响应
        if error_type in self.knowledge_base['errors']:
            return self._rule_based_response(error_type, error, context)
        
        # AI 驱动的深度分析
        if self.mode == 'api':
            return self._ai_powered_response(error, context)
        
        # 降级：通用响应
        return self._generic_response(error, context)
    
    def optimize_config(
        self,
        config_path: str,
        performance_data: Optional[Dict] = None
    ) -> Dict:
        """
        分析配置并提供优化建议
        
        分析维度：
        - 性能：速度、资源使用
        - 质量：内容完整性
        - 可靠性：错误率
        """
        # 加载配置
        with open(config_path) as f:
            config = json.load(f)
        
        # 分析配置
        issues = []
        suggestions = []
        
        # 检查异步模式
        if not config.get('async'):
            issues.append({
                'type': 'performance',
                'severity': 'high',
                'message': '未启用异步模式',
                'impact': '速度损失 2-3 倍'
            })
            suggestions.append({
                'field': 'async',
                'current': False,
                'suggested': True,
                'reason': '异步模式可提升速度 2-3 倍',
                'example': '"async": true, "workers": 8'
            })
        
        # 检查速率限制
        rate_limit = config.get('rate_limit', 0.5)
        if rate_limit > 1.0:
            issues.append({
                'type': 'performance',
                'severity': 'medium',
                'message': '速率限制过于保守',
                'impact': '抓取速度较慢'
            })
            suggestions.append({
                'field': 'rate_limit',
                'current': rate_limit,
                'suggested': 0.5,
                'reason': '大多数网站支持更快的请求速率',
                'example': '"rate_limit": 0.5'
            })
        
        # 检查缓存
        if not config.get('cache', {}).get('enabled'):
            suggestions.append({
                'field': 'cache',
                'current': None,
                'suggested': {'enabled': True},
                'reason': '缓存可避免重复请求，节省 30-50% 时间',
                'example': '"cache": {"enabled": true}'
            })
        
        # 使用 AI 进行深度分析（如果可用）
        if self.mode == 'api' and performance_data:
            ai_suggestions = self._ai_analyze_config(config, performance_data)
            suggestions.extend(ai_suggestions)
        
        return {
            'issues': issues,
            'suggestions': suggestions,
            'optimized_config': self._apply_suggestions(config, suggestions)
        }
    
    def interactive_help(self, command: str) -> str:
        """
        交互式帮助
        
        根据命令提供上下文相关的帮助
        """
        # 查找命令文档
        if command in self.knowledge_base['commands']:
            doc = self.knowledge_base['commands'][command]
            
            return f"""
📖 命令：{command}

描述：{doc['description']}

用法：
  {doc['usage']}

常见示例：
{self._format_examples(doc['examples'])}

参数说明：
{self._format_parameters(doc['parameters'])}

相关命令：
{self._format_related(doc['related'])}

💡 提示：{doc['tips']}

📚 详细文档：{doc['docs_link']}
"""
        
        # AI 生成帮助（如果命令不在知识库）
        if self.mode == 'api':
            return self._ai_generate_help(command)
        
        return f"未找到命令 '{command}' 的帮助信息"
    
    def suggest_next_steps(
        self,
        current_state: str,
        context: AssistantContext
    ) -> List[str]:
        """
        建议下一步操作
        
        基于当前状态和上下文，智能推荐后续步骤
        """
        suggestions = []
        
        if current_state == 'scrape_completed':
            suggestions = [
                "💡 增强技能：skill-seekers enhance output/{name}/",
                "💡 打包技能：skill-seekers package output/{name}/",
                "💡 查看结果：cat output/{name}/SKILL.md"
            ]
        
        elif current_state == 'enhanced':
            suggestions = [
                "💡 打包技能：skill-seekers package output/{name}/",
                "💡 上传到 Claude：skill-seekers upload output/{name}.zip"
            ]
        
        elif current_state == 'error':
            suggestions = [
                "💡 查看错误日志：cat logs/error.log",
                "💡 验证配置：skill-seekers validate-config {config}",
                "💡 获取帮助：skill-seekers help"
            ]
        
        return suggestions
    
    # 内部方法
    
    def _identify_error_type(self, error: Exception) -> str:
        """识别错误类型"""
        error_str = str(error).lower()
        
        if 'timeout' in error_str or 'timed out' in error_str:
            return 'network_timeout'
        elif 'connection' in error_str:
            return 'connection_error'
        elif 'selector' in error_str or 'no content' in error_str:
            return 'selector_error'
        elif 'rate limit' in error_str or '429' in error_str:
            return 'rate_limit'
        elif 'permission' in error_str or '403' in error_str:
            return 'permission_error'
        elif 'not found' in error_str or '404' in error_str:
            return 'not_found'
        else:
            return 'unknown'
    
    def _rule_based_response(
        self,
        error_type: str,
        error: Exception,
        context: AssistantContext
    ) -> AssistantResponse:
        """基于规则的响应"""
        template = self.knowledge_base['errors'][error_type]
        
        # 填充模板
        analysis = template['analysis'].format(error=str(error))
        
        solutions = []
        for i, sol in enumerate(template['solutions'], 1):
            solutions.append({
                'priority': i,
                'description': sol['description'],
                'steps': sol['steps'],
                'example': sol.get('example')
            })
        
        return AssistantResponse(
            analysis=analysis,
            solutions=solutions,
            examples=template.get('examples', []),
            docs_links=template.get('docs_links', []),
            quick_fix=template.get('quick_fix')
        )
    
    def _ai_powered_response(
        self,
        error: Exception,
        context: AssistantContext
    ) -> AssistantResponse:
        """AI 驱动的响应"""
        # 构建提示词
        prompt = f"""
你是 Skill Seekers 的 AI 助手。用户遇到了以下错误：

错误信息：
{str(error)}

上下文：
- 命令：{context.command}
- 参数：{context.args}
- 配置：{context.config}

请分析错误原因并提供 3-5 个解决方案，按优先级排序。

输出格式：
1. 错误分析（1-2 句话）
2. 解决方案列表（每个包含描述、步骤、示例）
3. 相关文档链接
4. 快速修复命令（如果有）
"""
        
        # 调用 Claude API
        response = self.client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=1024,
            messages=[{"role": "user", "content": prompt}]
        )
        
        # 解析响应
        content = response.content[0].text
        
        # 解析为结构化数据
        return self._parse_ai_response(content)
    
    def _load_knowledge_base(self) -> Dict:
        """加载知识库"""
        return {
            'errors': {
                'network_timeout': {
                    'analysis': '网络连接超时，可能是目标网站响应慢或网络不稳定',
                    'solutions': [
                        {
                            'description': '增加超时时间',
                            'steps': [
                                '在配置中添加 "timeout": 60',
                                '增加速率限制 "rate_limit": 1.0'
                            ],
                            'example': '{"timeout": 60, "rate_limit": 1.0}'
                        },
                        {
                            'description': '启用重试机制',
                            'steps': [
                                '在配置中添加 retry 配置'
                            ],
                            'example': '{"retry": {"enabled": true, "max_retries": 3}}'
                        }
                    ],
                    'docs_links': ['docs/troubleshooting.md#network-timeout'],
                    'quick_fix': None
                },
                'selector_error': {
                    'analysis': 'CSS 选择器无法找到内容，可能是选择器不正确',
                    'solutions': [
                        {
                            'description': '尝试常见选择器',
                            'steps': [
                                '尝试 "main"',
                                '尝试 "article"',
                                '尝试 "div[role=\\"main\\"]"'
                            ],
                            'example': '"main_content": "main"'
                        },
                        {
                            'description': '使用浏览器开发工具',
                            'steps': [
                                '打开目标网站',
                                '按 F12 打开开发工具',
                                '找到主内容区域',
                                '复制选择器'
                            ]
                        }
                    ],
                    'docs_links': ['docs/troubleshooting.md#selector-issues'],
                    'quick_fix': 'skill-seekers test-selector {url} "main"'
                }
            },
            'commands': {
                'scrape': {
                    'description': '从文档网站抓取内容',
                    'usage': 'skill-seekers scrape --config <path> [options]',
                    'parameters': [
                        {'name': '--config', 'required': True, 'description': '配置文件路径'},
                        {'name': '--async', 'required': False, 'description': '启用异步模式'}
                    ],
                    'examples': [
                        'skill-seekers scrape --config configs/react.json',
                        'skill-seekers scrape --config configs/godot.json --async --workers 8'
                    ],
                    'related': ['enhance', 'package', 'estimate'],
                    'tips': '首次抓取建议先用 estimate 命令估算页面数',
                    'docs_link': 'docs/commands/scrape.md'
                }
            }
        }
```

#### 4.3 集成到现有系统

```python
# src/skill_seekers/cli/doc_scraper.py

from core.assistant import AIAssistant

class DocumentScraper:
    """文档抓取器（集成 AI 助手）"""
    
    def __init__(self, config_path: str):
        # ✅ 保持现有初始化
        self.config_path = config_path
        self.config = self.load_config(config_path)
        
        # 🌟 新增：AI 助手（可选）
        assistant_config = self.config.get('ai_assistant', {})
        if assistant_config.get('enabled', True):
            self.assistant = AIAssistant(assistant_config)
        else:
            self.assistant = None
    
    def fetch_page(self, url: str):
        """抓取页面（增强错误处理）"""
        try:
            # ✅ 保持现有逻辑
            response = requests.get(url, timeout=30)
            return response.content
            
        except Exception as e:
            # ✅ 保持现有错误输出
            print(f"❌ 错误: {e}")
            
            # 🌟 新增：AI 分析（如果启用）
            if self.assistant:
                context = AssistantContext(
                    command='scrape',
                    args={'config': self.config_path, 'url': url},
                    error=e,
                    config=self.config,
                    history=[],
                    environment={}
                )
                
                response = self.assistant.analyze_error(e, context)
                self._print_assistant_response(response)
            
            return None
    
    def _print_assistant_response(self, response: AssistantResponse):
        """打印 AI 助手响应"""
        print(f"\n🤖 AI 分析：")
        print(f"{response.analysis}\n")
        
        if response.solutions:
            print("建议方案：")
            for i, solution in enumerate(response.solutions, 1):
                print(f"\n{i}. {solution['description']}")
                if 'steps' in solution:
                    for step in solution['steps']:
                        print(f"   - {step}")
                if 'example' in solution:
                    print(f"   示例：{solution['example']}")
        
        if response.quick_fix:
            print(f"\n💡 快速修复：")
            print(f"  $ {response.quick_fix}")
        
        if response.docs_links:
            print(f"\n📚 相关文档：")
            for link in response.docs_links:
                print(f"  - {link}")
```

---

## 5. 知识库设计

### 5.1 错误模式库

```yaml
# core/assistant/knowledge/errors.yml

errors:
  network_timeout:
    pattern: ["timeout", "timed out"]
    analysis: "网络连接超时，可能是目标网站响应慢或网络不稳定"
    solutions:
      - description: "增加超时时间"
        priority: 1
        steps:
          - "在配置中添加 'timeout': 60"
          - "增加速率限制 'rate_limit': 1.0"
        example: '{"timeout": 60, "rate_limit": 1.0}'
        success_rate: 0.85
      
      - description: "启用重试机制"
        priority: 2
        steps:
          - "在配置中添加 retry 配置"
        example: '{"retry": {"enabled": true, "max_retries": 3}}'
        success_rate: 0.90
      
      - description: "检查网络连接"
        priority: 3
        steps:
          - "运行: ping docs.example.com"
          - "运行: curl -I https://docs.example.com"
        diagnostic: true
    
    docs_links:
      - "docs/troubleshooting.md#network-timeout"
      - "docs/configuration.md#timeout-settings"
    
    quick_fix: null
  
  selector_error:
    pattern: ["no content", "selector", "empty"]
    analysis: "CSS 选择器无法找到内容，可能是选择器不正确"
    solutions:
      - description: "尝试常见选择器"
        priority: 1
        steps:
          - "尝试 'main'"
          - "尝试 'article'"
          - "尝试 'div[role=\"main\"]'"
        example: '"main_content": "main"'
        success_rate: 0.75
      
      - description: "使用浏览器开发工具"
        priority: 2
        steps:
          - "打开目标网站"
          - "按 F12 打开开发工具"
          - "找到主内容区域"
          - "右键 → Copy → Copy selector"
        diagnostic: true
    
    docs_links:
      - "docs/troubleshooting.md#selector-issues"
      - "docs/configuration.md#selectors"
    
    quick_fix: "skill-seekers test-selector {url} 'main'"
```

### 5.2 最佳实践库

```yaml
# core/assistant/knowledge/best_practices.yml

best_practices:
  small_docs:
    condition:
      max_pages: "<500"
    recommendations:
      - field: "async"
        value: true
        reason: "小型文档也能从异步获益"
      - field: "workers"
        value: 4
        reason: "4 个工作线程足够"
      - field: "rate_limit"
        value: 0.3
        reason: "可以更快的速率"
  
  large_docs:
    condition:
      max_pages: ">2000"
    recommendations:
      - field: "async"
        value: true
        reason: "异步模式必需"
      - field: "workers"
        value: 8
        reason: "大型文档需要更多线程"
      - field: "checkpoint"
        value: {"enabled": true, "interval": 1000}
        reason: "启用检查点避免进度丢失"
      - field: "cache"
        value: {"enabled": true}
        reason: "缓存可显著提升速度"
  
  api_docs:
    condition:
      doc_type: "api"
    recommendations:
      - field: "categories"
        value: {"api": ["api", "reference"], "guides": ["guide", "tutorial"]}
        reason: "API 文档需要明确的分类"
      - field: "extract_api"
        value: true
        reason: "自动提取 API 签名"
```

---

## 6. 使用示例

### 6.1 基础使用

```bash
# 启用 AI 助手（默认启用）
skill-seekers scrape --config configs/react.json

# 遇到错误时自动分析
❌ 错误：无法提取内容

🤖 AI 分析：
问题：CSS 选择器 'article' 在目标网站不存在
建议：尝试选择器 'main', 'div[role="main"]'
快速测试：skill-seekers test-selector https://react.dev/ 'main'
```

### 6.2 配置优化

```bash
# 分析配置
skill-seekers optimize configs/react.json

# 输出
🤖 配置优化建议：

发现 3 个优化机会：

1. 启用异步模式（高优先级）
   当前：false
   建议：true, workers: 8
   效果：速度提升 2-3 倍
   
2. 调整速率限制（中优先级）
   当前：0.5 秒
   建议：0.3 秒
   效果：速度提升 40%

3. 启用缓存（中优先级）
   当前：未启用
   建议：{"enabled": true}
   效果：重复请求减少 50%

💡 一键应用：
$ skill-seekers optimize configs/react.json --apply

# 应用优化
skill-seekers optimize configs/react.json --apply

✓ 已应用 3 个优化
✓ 配置已保存：configs/react.optimized.json
```

### 6.3 交互式帮助

```bash
# 命令帮助
skill-seekers scrape ?

# 输出
📖 命令：scrape

描述：从文档网站抓取内容并构建 Claude 技能包

用法：
  skill-seekers scrape --config <path> [options]

常见示例：
  1. 基础抓取：
     skill-seekers scrape --config configs/react.json
  
  2. 异步高速抓取：
     skill-seekers scrape --config configs/godot.json --async --workers 8
  
  3. 使用缓存：
     skill-seekers scrape --config configs/react.json --skip-scrape

参数说明：
  --config    配置文件路径（必需）
  --async     启用异步模式
  --workers   工作线程数（默认 4）
  
💡 提示：首次抓取建议先用 estimate 命令估算页面数

📚 详细文档：docs/commands/scrape.md
```

---

## 7. 配置

```yaml
# .iflow/config.yml

ai_assistant:
  enabled: true                    # 启用 AI 助手
  
  mode: auto                       # auto, api, rule-based
  # auto: 有 API key 用 AI，否则用规则
  # api: 强制使用 AI（需要 API key）
  # rule-based: 只使用规则（不需要 API key）
  
  api_key: null                    # Anthropic API key（可选）
  # 如果不设置，从环境变量 ANTHROPIC_API_KEY 读取
  
  features:
    error_analysis: true           # 错误分析
    config_optimization: true      # 配置优化
    interactive_help: true         # 交互式帮助
    next_steps: true               # 下一步建议
  
  response:
    max_solutions: 5               # 最多显示 5 个方案
    include_examples: true         # 包含代码示例
    include_docs_links: true       # 包含文档链接
    suggest_quick_fix: true        # 建议快速修复
  
  context:
    track_history: true            # 跟踪用户历史
    max_history: 10                # 最多保留 10 条历史
    learn_preferences: true        # 学习用户偏好
```

---

## 8. 成功指标

| 指标 | 当前 | 目标 | 测量方法 |
|------|------|------|----------|
| 问题自助解决率 | 40% | 80% | 统计无需查文档解决的问题 |
| 平均解决时间 | 10 分钟 | 2 分钟 | 从遇到问题到解决的时间 |
| 配置错误率 | 30% | 5% | 统计首次配置成功率 |
| 用户满意度 | 3.5/5 | 4.5/5 | 用户调查 |
| 文档查找次数 | 5 次/会话 | 1 次/会话 | 统计文档访问 |

---

**文档版本**：1.0  
**创建日期**：2025-12-18  
**最后更新**：2025-12-18  
**状态**：待实施
