# 交互式配置生成器

## 📋 产品需求文档（PRD）

### 1. 背景和动机

**现状问题**：
- 配置文件需要手动编写，新手容易出错
- 选择器调试困难，需要反复试错
- 缺乏配置验证，运行时才发现错误
- 配置错误导致抓取失败，用户不知道原因

**用户痛点**：
```
场景描述：
- 新手想抓取 React 文档
- 复制了示例配置文件
- 运行后发现没有提取到内容
- 反复修改选择器，耗时 1 小时
- 最终发现是 URL 路径配置错误

用户期望：
- 问答式生成配置
- 自动检测选择器
- 实时验证配置
- 清晰的错误提示
```

**业务价值**：
- 配置错误率从 30% 降到 5%
- 配置时间从 20 分钟降到 5 分钟
- 新手成功率从 70% 提升到 95%
- 减少支持成本

---

### 2. 目标用户和场景

**目标用户**：
- 新手用户（不熟悉 CSS 选择器）
- 需要快速配置的用户
- 需要抓取新网站的用户
- 非技术背景的用户

**核心场景**：

#### 场景 1：新手配置生成
```
用户操作：
1. 运行 skill-seekers wizard
2. 输入网站 URL
3. 系统自动分析网站结构
4. 用户确认选择器
5. 生成配置文件

预期结果：
- 5 分钟内完成配置
- 选择器准确率 > 90%
- 生成的配置可直接使用
```

#### 场景 2：选择器调试
```
用户操作：
1. 选择器没有提取到内容
2. 运行 wizard --debug
3. 输入选择器
4. 系统实时显示匹配结果
5. 调整选择器直到正确

预期结果：
- 可视化选择器效果
- 实时反馈
- 快速定位问题
```

#### 场景 3：配置验证
```
用户操作：
1. 完成配置编写
2. 运行 wizard --validate config.json
3. 系统验证所有配置项
4. 显示验证结果和改进建议

预期结果：
- 提前发现配置错误
- 提供修复建议
- 确保配置正确性
```

---

### 3. 功能需求

#### 3.1 核心功能

**FR-1：交互式配置向导**
- **描述**：通过问答生成配置
- **优先级**：P0
- **实现方式**：
  - 步骤式引导
  - 智能默认值
  - 实时预览
  - 支持跳过和返回

**FR-2：自动选择器检测**
- **描述**：自动检测最佳选择器
- **优先级**：P0
- **实现方式**：
  - 分析网页结构
  - 常见模式匹配
  - 多候选选择器
  - 可视化预览

**FR-3：配置验证器**
- **描述**：验证配置正确性
- **优先级**：P0
- **实现方式**：
  - 语法验证
  - 逻辑验证
  - 实际测试
  - 错误定位

#### 3.2 高级功能

**FR-4：可视化调试**
- **描述**：可视化选择器匹配
- **优先级**：P1
- **实现方式**：
  - 高亮匹配元素
  - 显示提取内容
  - 支持实时编辑

**FR-5：配置模板**
- **描述**：预设配置模板
- **优先级**：P1
- **实现方式**：
  - 常用网站模板
  - 框架特定模板
  - 自定义模板

---

### 4. 非功能需求

**NFR-1：易用性**
- 无需技术背景
- 清晰的提示信息
- 友好的错误信息
- 支持多语言

**NFR-2：性能**
- 页面分析 < 5 秒
- 配置生成 < 1 秒
- 实时响应 < 100ms

**NFR-3：可靠性**
- 选择器准确率 > 90%
- 配置验证覆盖率 100%
- 优雅的错误处理

**NFR-4：兼容性**
- 支持所有主流网站
- 向后兼容旧配置
- 支持自定义扩展

---

### 5. 成功指标

| 指标 | 当前 | 目标 | 测量方法 |
|------|------|------|----------|
| 配置错误率 | 30% | 5% | 错误配置数 / 总配置数 |
| 配置时间 | 20 分钟 | 5 分钟 | 平均配置时间 |
| 新手成功率 | 70% | 95% | 成功抓取数 / 新手尝试数 |
| 选择器准确率 | N/A | 90% | 正确提取数 / 总测试数 |
| 用户满意度 | 3.0/5 | 4.5/5 | 用户反馈评分 |

---

## 🏗️ 技术设计文档（TDD）

### 1. 架构设计

#### 1.1 整体架构

```
┌─────────────────────────────────────────────────────────┐
│                  Config Wizard                          │
├─────────────────────────────────────────────────────────┤
│  ┌──────────────┐      ┌──────────────┐                │
│  │ Wizard       │─────>│ Analyzer     │                │
│  │ Engine       │      │              │                │
│  └──────┬───────┘      └──────┬───────┘                │
│         │                     │                         │
│         ├─> Questions        ├─> Page Analysis        │
│         │   - Step Guide     │   - DOM Structure      │
│         │   - Validation     │   - Content Detection   │
│         │                     │                         │
│         ├─> Templates        ├─> Selector Detection   │
│         │   - Presets         │   - Pattern Matching   │
│         │   - Custom          │   - Scoring            │
│         │                     │                         │
│         └─> Preview           └─> Visual Debugger      │
│             - Live Preview        - Highlighting       │
│             - Test Results        - Real-time Edit     │
└─────────────────────────────────────────────────────────┘
```

#### 1.2 组件说明

**WizardEngine（向导引擎）**
- 职责：控制配置生成流程
- 关键功能：
  - 步骤管理
  - 用户交互
  - 数据收集

**Analyzer（分析器）**
- 职责：分析网页结构
- 关键功能：
  - DOM 解析
  - 选择器生成
  - 内容检测

---

### 2. 数据模型

#### 2.1 核心数据结构

```python
from dataclasses import dataclass
from typing import List, Dict, Optional
from enum import Enum

class QuestionType(Enum):
    """问题类型"""
    TEXT = "text"
    URL = "url"
    SELECT = "select"
    MULTI_SELECT = "multi_select"
    CONFIRM = "confirm"

@dataclass
class Question:
    """向导问题"""
    id: str
    type: QuestionType
    text: str
    default: Optional[str] = None
    options: Optional[List[str]] = None
    required: bool = True
    validator: Optional[str] = None

@dataclass
class SelectorCandidate:
    """选择器候选"""
    selector: str
    confidence: float
    matched_count: int
    sample_content: List[str]

@dataclass
class ConfigTemplate:
    """配置模板"""
    name: str
    description: str
    url_patterns: List[str]
    selectors: Dict[str, str]
    categories: Dict[str, List[str]]
```

#### 2.2 向导流程

```python
# 向导步骤定义
WIZARD_STEPS = [
    {
        "id": "name",
        "type": "text",
        "text": "请输入技能名称",
        "default": "my_skill",
        "validator": "^[a-zA-Z0-9_-]+$"
    },
    {
        "id": "url",
        "type": "url",
        "text": "请输入要抓取的文档网站 URL",
        "required": True
    },
    {
        "id": "description",
        "type": "text",
        "text": "请输入技能描述（可选）",
        "required": False
    },
    {
        "id": "max_pages",
        "type": "text",
        "text": "最大抓取页面数",
        "default": "200",
        "validator": "^[0-9]+$"
    }
]
```

---

### 3. 接口设计

#### 3.1 核心接口

```python
from abc import ABC, abstractmethod
from typing import List, Dict, Optional

class PageAnalyzer(ABC):
    """页面分析器接口"""
    
    @abstractmethod
    def analyze(self, url: str) -> Dict:
        """分析页面结构"""
        pass
    
    @abstractmethod
    def detect_selectors(self, html: str) -> List[SelectorCandidate]:
        """检测选择器"""
        pass

class ConfigValidator(ABC):
    """配置验证器接口"""
    
    @abstractmethod
    def validate(self, config: Dict) -> List[str]:
        """验证配置，返回错误列表"""
        pass
    
    @abstractmethod
    def test_selectors(self, config: Dict) -> Dict[str, bool]:
        """测试选择器有效性"""
        pass
```

---

### 4. 核心算法

#### 4.1 选择器检测算法

```python
from bs4 import BeautifulSoup
import re
from collections import defaultdict

def detect_selectors(html: str) -> List[SelectorCandidate]:
    """
    自动检测最佳选择器
    
    使用启发式算法检测常见的内容容器
    
    时间复杂度：O(n*m)，n为元素数，m为模式数
    空间复杂度：O(n)
    """
    soup = BeautifulSoup(html, 'html.parser')
    candidates = []
    
    # 常见的内容容器模式
    patterns = [
        ('article', 3.0),  # 权重
        ('main', 3.0),
        ('[role="main"]', 3.0),
        ('.content', 2.5),
        ('#content', 2.5),
        ('.main', 2.0),
        ('div.container', 1.5),
        ('div.wrapper', 1.5),
    ]
    
    # 测试每个模式
    for selector, weight in patterns:
        elements = soup.select(selector)
        if elements:
            # 计算置信度
            confidence = calculate_confidence(elements, weight)
            
            # 提取样本内容
            sample_content = extract_sample_content(elements)
            
            candidates.append(SelectorCandidate(
                selector=selector,
                confidence=confidence,
                matched_count=len(elements),
                sample_content=sample_content
            ))
    
    # 按置信度排序
    candidates.sort(key=lambda x: x.confidence, reverse=True)
    
    return candidates[:5]  # 返回前 5 个候选

def calculate_confidence(elements, weight):
    """计算选择器置信度"""
    if not elements:
        return 0
    
    score = weight
    
    # 元素数量适中加分
    count = len(elements)
    if 1 <= count <= 10:
        score += 1.0
    elif 11 <= count <= 50:
        score += 0.5
    
    # 包含文本内容加分
    text_elements = [e for e in elements if e.get_text(strip=True)]
    if text_elements:
        score += len(text_elements) / count * 0.5
    
    # 包含标题加分
    has_heading = any(e.name in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6'] 
                     for e in elements)
    if has_heading:
        score += 0.5
    
    # 包含代码块加分
    has_code = any(e.find('code') or e.find('pre') for e in elements)
    if has_code:
        score += 0.3
    
    return score

def extract_sample_content(elements, max_samples=3):
    """提取样本内容"""
    samples = []
    for element in elements[:max_samples]:
        text = element.get_text(strip=True)
        if len(text) > 50:  # 只保留有意义的文本
            samples.append(text[:100] + "..." if len(text) > 100 else text)
    return samples
```

---

### 5. 关键代码实现

#### 5.1 向导引擎

```python
# src/skill_seekers/cli/config_wizard.py

import json
import re
from typing import Dict, List, Optional
from .page_analyzer import PageAnalyzer
from .config_validator import ConfigValidator
from .utils import logger

class ConfigWizard:
    """配置向导"""
    
    def __init__(self):
        self.analyzer = PageAnalyzer()
        self.validator = ConfigValidator()
        self.steps = WIZARD_STEPS
        self.answers = {}
    
    def run(self) -> Dict:
        """运行配置向导"""
        print("🧙 Skill Seekers 配置向导")
        print("=" * 50)
        print("我将帮助您创建抓取配置文件\n")
        
        # 收集基本信息
        self._collect_basic_info()
        
        # 分析网站
        if 'url' in self.answers:
            self._analyze_website()
        
        # 生成配置
        config = self._generate_config()
        
        # 验证配置
        self._validate_config(config)
        
        # 保存配置
        self._save_config(config)
        
        return config
    
    def _collect_basic_info(self):
        """收集基本信息"""
        for step in self.steps:
            self._ask_question(step)
    
    def _ask_question(self, step: Dict):
        """询问问题"""
        question_id = step['id']
        question_type = step['type']
        question_text = step['text']
        default = step.get('default')
        required = step.get('required', True)
        validator = step.get('validator')
        
        while True:
            # 显示问题
            prompt = f"❓ {question_text}"
            if default:
                prompt += f" (默认: {default})"
            prompt += ": "
            
            # 获取用户输入
            answer = input(prompt).strip()
            
            # 使用默认值
            if not answer and default:
                answer = default
            
            # 验证必填
            if required and not answer:
                print("❌ 此项为必填项，请重新输入")
                continue
            
            # 正则验证
            if validator and not re.match(validator, answer):
                print(f"❌ 输入格式不正确，请符合: {validator}")
                continue
            
            # URL 验证
            if question_type == 'url' and not self._is_valid_url(answer):
                print("❌ 请输入有效的 URL")
                continue
            
            self.answers[question_id] = answer
            break
    
    def _is_valid_url(self, url: str) -> bool:
        """验证 URL 有效性"""
        import requests
        
        try:
            response = requests.head(url, timeout=10)
            return response.status_code < 400
        except:
            return False
    
    def _analyze_website(self):
        """分析网站"""
        url = self.answers['url']
        print(f"\n🔍 正在分析网站: {url}")
        
        try:
            # 获取页面内容
            response = requests.get(url, timeout=10)
            html = response.text
            
            # 分析页面结构
            analysis = self.analyzer.analyze(url)
            
            # 检测选择器
            candidates = self.analyzer.detect_selectors(html)
            
            # 显示候选选择器
            if candidates:
                print("\n📋 检测到以下内容选择器:")
                for i, candidate in enumerate(candidates, 1):
                    print(f"\n{i}. {candidate.selector}")
                    print(f"   置信度: {candidate.confidence:.2f}")
                    print(f"   匹配数: {candidate.matched_count}")
                    if candidate.sample_content:
                        print(f"   示例内容:")
                        for sample in candidate.sample_content[:2]:
                            print(f"     - {sample}")
                
                # 选择选择器
                choice = input("\n请选择使用的选择器 (1-3，默认 1): ").strip()
                if not choice:
                    choice = '1'
                
                try:
                    idx = int(choice) - 1
                    if 0 <= idx < len(candidates):
                        self.answers['main_content_selector'] = candidates[idx].selector
                except:
                    self.answers['main_content_selector'] = candidates[0].selector
            
            # 检测标题选择器
            title_selectors = ['h1', '.title', '#title', 'title']
            for selector in title_selectors:
                if len(BeautifulSoup(html, 'html.parser').select(selector)) > 0:
                    self.answers['title_selector'] = selector
                    break
            
            print("✅ 网站分析完成\n")
            
        except Exception as e:
            print(f"⚠️ 网站分析失败: {e}")
            print("将使用默认配置\n")
    
    def _generate_config(self) -> Dict:
        """生成配置"""
        config = {
            "name": self.answers.get('name', 'my_skill'),
            "description": self.answers.get('description', ''),
            "base_url": self.answers.get('url', ''),
            "selectors": {
                "main_content": self.answers.get('main_content_selector', 'article'),
                "title": self.answers.get('title_selector', 'h1'),
                "code_blocks": "pre code"
            },
            "url_patterns": {
                "include": ["/docs", "/learn", "/guide"],
                "exclude": ["/blog", "/examples"]
            },
            "categories": {
                "getting_started": ["intro", "tutorial", "quickstart"],
                "api": ["api", "reference", "sdk"],
                "guides": ["guide", "howto", "examples"]
            },
            "rate_limit": 0.5,
            "max_pages": int(self.answers.get('max_pages', 200))
        }
        
        return config
    
    def _validate_config(self, config: Dict):
        """验证配置"""
        print("🔧 验证配置...")
        
        # 基本验证
        errors = self.validator.validate(config)
        
        if errors:
            print("\n❌ 发现配置错误:")
            for error in errors:
                print(f"   - {error}")
            
            choice = input("\n是否继续保存? (y/N): ").strip().lower()
            if choice != 'y':
                exit(1)
        
        # 测试选择器
        print("\n🧪 测试选择器...")
        results = self.validator.test_selectors(config)
        
        for selector, success in results.items():
            status = "✅" if success else "❌"
            print(f"   {status} {selector}")
        
        print("\n✅ 配置验证完成")
    
    def _save_config(self, config: Dict):
        """保存配置"""
        filename = f"configs/{config['name']}.json"
        
        try:
            import os
            os.makedirs('configs', exist_ok=True)
            
            with open(filename, 'w') as f:
                json.dump(config, f, indent=2, ensure_ascii=False)
            
            print(f"\n✅ 配置已保存到: {filename}")
            print(f"\n🚀 运行抓取:")
            print(f"   skill-seekers scrape --config {filename}")
            
        except Exception as e:
            print(f"\n❌ 保存配置失败: {e}")


class ConfigValidator:
    """配置验证器"""
    
    def validate(self, config: Dict) -> List[str]:
        """验证配置"""
        errors = []
        
        # 检查必需字段
        required_fields = ['name', 'base_url', 'selectors']
        for field in required_fields:
            if field not in config:
                errors.append(f"缺少必需字段: {field}")
        
        # 检查 URL
        if 'base_url' in config:
            url = config['base_url']
            if not url.startswith(('http://', 'https://')):
                errors.append("base_url 必须以 http:// 或 https:// 开头")
        
        # 检查选择器
        if 'selectors' in config:
            selectors = config['selectors']
            required_selectors = ['main_content', 'title']
            for selector in required_selectors:
                if selector not in selectors:
                    errors.append(f"缺少必需选择器: selectors.{selector}")
        
        # 检查数值
        numeric_fields = ['rate_limit', 'max_pages']
        for field in numeric_fields:
            if field in config:
                try:
                    float(config[field])
                except:
                    errors.append(f"{field} 必须是数字")
        
        return errors
    
    def test_selectors(self, config: Dict) -> Dict[str, bool]:
        """测试选择器"""
        results = {}
        
        try:
            from bs4 import BeautifulSoup
            import requests
            
            # 获取测试页面
            response = requests.get(config['base_url'], timeout=10)
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # 测试每个选择器
            for name, selector in config['selectors'].items():
                elements = soup.select(selector)
                results[name] = len(elements) > 0
                
                if not results[name]:
                    logger.warning(f"选择器未匹配到元素: {selector}")
        
        except Exception as e:
            logger.error(f"测试选择器失败: {e}")
            # 返回 False 表示测试失败
            for name in config.get('selectors', {}):
                results[name] = False
        
        return results
```

---

## 6. 集成到现有系统

### 6.1 添加 CLI 命令

```python
# src/skill_seekers/cli/main.py

from .config_wizard import ConfigWizard

@cli.command()
def wizard():
    """启动交互式配置向导"""
    wizard = ConfigWizard()
    wizard.run()

@cli.command()
@click.argument('config_path')
@click.option('--debug', is_flag=True, help='调试模式')
def validate(config_path, debug):
    """验证配置文件"""
    validator = ConfigValidator()
    
    with open(config_path) as f:
        config = json.load(f)
    
    # 基本验证
    errors = validator.validate(config)
    if errors:
        print("❌ 配置错误:")
        for error in errors:
            print(f"  - {error}")
        return
    
    # 测试选择器
    results = validator.test_selectors(config)
    print("🧪 选择器测试:")
    for selector, success in results.items():
        status = "✅" if success else "❌"
        print(f"  {status} {selector}")
    
    if debug:
        # 调试模式：显示详细信息
        print("\n🔍 调试信息:")
        for selector in config['selectors'].values():
            print(f"\n选择器: {selector}")
            # 显示匹配的元素数和内容
```

---

## 7. 配置示例

### 7.1 向导配置

```yaml
# .iflow/wizard.yml
wizard:
  # 默认模板
  templates:
    - name: "React 文档"
      url_pattern: "react.dev"
      selectors:
        main_content: "article"
        title: "h1"
    
    - name: "Django 文档"
      url_pattern: "docs.djangoproject.com"
      selectors:
        main_content: ".document"
        title: "h1"
  
  # 选择器模式
  selector_patterns:
    main_content:
      - "article"
      - "main"
      - "[role='main']"
      - ".content"
      - "#content"
    
    title:
      - "h1"
      - ".title"
      - "#title"
      - "title"
    
    code_blocks:
      - "pre code"
      - ".highlight"
      - "code"
```

---

## 8. 测试用例

### 8.1 单元测试

```python
# tests/test_config_wizard.py

import pytest
from skill_seekers.cli.config_wizard import ConfigWizard, ConfigValidator

class TestConfigWizard:
    """配置向导测试"""
    
    def test_url_validation(self):
        """测试 URL 验证"""
        wizard = ConfigWizard()
        
        assert wizard._is_valid_url("https://react.dev") == True
        assert wizard._is_valid_url("http://example.com") == True
        assert wizard._is_valid_url("invalid-url") == False
    
    def test_config_generation(self):
        """测试配置生成"""
        wizard = ConfigWizard()
        wizard.answers = {
            'name': 'test_skill',
            'url': 'https://example.com',
            'description': 'Test skill',
            'max_pages': '100',
            'main_content_selector': 'article',
            'title_selector': 'h1'
        }
        
        config = wizard._generate_config()
        
        assert config['name'] == 'test_skill'
        assert config['base_url'] == 'https://example.com'
        assert config['max_pages'] == 100
        assert config['selectors']['main_content'] == 'article'
    
    def test_selector_detection(self, sample_html):
        """测试选择器检测"""
        from skill_seekers.cli.page_analyzer import detect_selectors
        
        candidates = detect_selectors(sample_html)
        
        assert len(candidates) > 0
        assert all(c.confidence > 0 for c in candidates)
    
    def test_config_validation(self):
        """测试配置验证"""
        validator = ConfigValidator()
        
        # 有效配置
        valid_config = {
            'name': 'test',
            'base_url': 'https://example.com',
            'selectors': {
                'main_content': 'article',
                'title': 'h1'
            }
        }
        errors = validator.validate(valid_config)
        assert len(errors) == 0
        
        # 无效配置
        invalid_config = {
            'name': 'test',
            'base_url': 'invalid-url'
        }
        errors = validator.validate(invalid_config)
        assert len(errors) > 0
```

---

## 9. 实施计划

### 9.1 任务分解

| 任务 | 描述 | 预计时间 | 依赖 |
|------|------|----------|------|
| T1 | 设计向导流程和问题 | 2 小时 | 无 |
| T2 | 实现向导引擎 | 4 小时 | T1 |
| T3 | 实现页面分析器 | 4 小时 | 无 |
| T4 | 实现选择器检测算法 | 3 小时 | T3 |
| T5 | 实现配置验证器 | 3 小时 | 无 |
| T6 | 实现可视化调试 | 4 小时 | T4 |
| T7 | 添加 CLI 命令 | 2 小时 | T2, T5 |
| T8 | 实现配置模板 | 3 小时 | T1 |
| T9 | 编写单元测试 | 4 小时 | T2, T3, T5 |
| T10 | 用户体验优化 | 3 小时 | T9 |
| T11 | 编写文档 | 2 小时 | T7 |

**总计**：34 小时（约 4 个工作日）

### 9.2 里程碑

- **M1**（2 天）：完成核心功能（T1-T5）
- **M2**（3 天）：完成调试和模板（T6-T8）
- **M3**（4 天）：完成测试和优化（T9-T11）

---

## 10. 风险评估

| 风险 | 概率 | 影响 | 缓解措施 |
|------|------|------|----------|
| 选择器检测不准确 | 中 | 中 | 1. 多候选选择器<br>2. 用户确认机制<br>3. 可视化预览 |
| 网站结构复杂 | 中 | 中 | 1. 常见模式库<br>2. 手动调整<br>3. 学习机制 |
| 用户体验不佳 | 低 | 高 | 1. 用户测试<br>2. 迭代优化<br>3. 清晰的提示 |
| 配置兼容性问题 | 低 | 低 | 1. 向后兼容<br>2. 版本控制<br>3. 迁移工具 |

---

## 11. 成功指标

### 11.1 功能指标

- ✅ 支持交互式配置生成
- ✅ 支持自动选择器检测
- ✅ 支持配置验证
- ✅ 支持可视化调试
- ✅ 支持 10+ 配置模板

### 11.2 性能指标

- ✅ 页面分析 < 5 秒
- ✅ 配置生成 < 1 秒
- ✅ 实时响应 < 100ms
- ✅ 选择器准确率 > 90%

### 11.3 用户体验指标

- ✅ 配置错误率 < 5%
- ✅ 配置时间 < 5 分钟
- ✅ 新手成功率 > 95%
- ✅ 用户满意度 > 4.5/5

---

**文档版本**：1.0  
**创建日期**：2025-12-18  
**最后更新**：2025-12-18  
**状态**：待实施