# 插件化架构设计

## 📋 产品需求文档（PRD）

### 1. 背景和动机

**现状问题**：
- 所有功能耦合在核心代码中
- 添加新功能需要修改核心代码
- 无法支持第三方扩展
- 难以定制和扩展

**用户痛点**：
```
场景 1：企业用户想添加自定义抓取器
当前：
- 需要 fork 项目
- 修改核心代码
- 维护自己的版本
- 无法跟随官方更新

期望：
- 编写插件
- 注册到系统
- 无需修改核心
- 官方更新不影响
```

**业务价值**：
- **生态建设**：支持第三方开发者
- **灵活性**：满足定制需求
- **稳定性**：核心代码更稳定
- **创新**：社区驱动的功能创新

---

### 2. 目标用户和场景

**目标用户**：
- 第三方开发者（创建插件）
- 企业用户（定制功能）
- 高级用户（扩展能力）
- 社区贡献者（分享插件）

**核心场景**：

#### 场景 1：自定义抓取器插件
```
需求：
- 企业内部文档系统需要特殊认证
- 现有抓取器不支持

解决方案：
1. 创建插件：
   plugins/
   └── custom-auth-scraper/
       ├── plugin.yml
       ├── scraper.py
       └── README.md

2. 实现插件：
   class CustomAuthScraper(ScraperPlugin):
       def fetch_page(self, url):
           # 自定义认证逻辑
           headers = {'Authorization': f'Bearer {self.token}'}
           response = requests.get(url, headers=headers)
           return response.content

3. 注册插件：
   skill-seekers plugin install ./plugins/custom-auth-scraper

4. 使用插件：
   {
     "name": "internal-docs",
     "plugins": {
       "scraper": "custom-auth-scraper"
     }
   }

结果：
✅ 无需修改核心代码
✅ 插件独立维护
✅ 可以分享给其他团队
```

#### 场景 2：自定义内容处理器
```
需求：
- 需要特殊的内容清洗逻辑
- 需要提取特定格式的数据

解决方案：
1. 创建处理器插件
2. 实现 ProcessorPlugin 接口
3. 注册到处理管道
4. 配置中启用

结果：
✅ 灵活的内容处理
✅ 可复用的处理逻辑
✅ 不影响其他功能
```

#### 场景 3：社区插件市场
```
场景：
- 开发者创建了优秀的插件
- 想要分享给社区

流程：
1. 开发者发布插件到市场
2. 其他用户搜索和安装
3. 评分和反馈
4. 持续改进

命令：
$ skill-seekers plugin search "authentication"
$ skill-seekers plugin install oauth-scraper
$ skill-seekers plugin list
$ skill-seekers plugin update oauth-scraper

结果：
✅ 繁荣的插件生态
✅ 降低开发门槛
✅ 加速功能创新
```

---

### 3. 功能需求

#### 3.1 核心功能

**FR-1：插件接口定义**
- **描述**：定义标准的插件接口
- **插件类型**：
  - ScraperPlugin（抓取器）
  - ProcessorPlugin（处理器）
  - EnhancerPlugin（增强器）
  - ExporterPlugin（导出器）
  - ValidatorPlugin（验证器）

**FR-2：插件生命周期管理**
- **描述**：管理插件的加载、初始化、执行、卸载
- **生命周期**：
  ```
  install → load → initialize → execute → cleanup → unload
  ```

**FR-3：插件注册表**
- **描述**：中央注册表管理所有插件
- **功能**：
  - 插件发现
  - 插件加载
  - 依赖解析
  - 版本管理

**FR-4：钩子系统**
- **描述**：在关键点提供钩子，插件可以介入
- **钩子点**：
  ```python
  # 抓取钩子
  - before_scrape
  - after_scrape
  - before_fetch_page
  - after_fetch_page
  - on_error
  
  # 处理钩子
  - before_process
  - after_process
  - before_categorize
  - after_categorize
  
  # 构建钩子
  - before_build
  - after_build
  - before_enhance
  - after_enhance
  ```

**FR-5：插件配置**
- **描述**：每个插件有独立的配置
- **格式**：
  ```yaml
  plugins:
    custom-auth-scraper:
      enabled: true
      config:
        auth_type: "bearer"
        token_env: "AUTH_TOKEN"
  ```

---

### 4. 技术设计

#### 4.1 插件接口

```python
# core/plugins/interface.py

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
from enum import Enum

class PluginType(Enum):
    """插件类型"""
    SCRAPER = "scraper"
    PROCESSOR = "processor"
    ENHANCER = "enhancer"
    EXPORTER = "exporter"
    VALIDATOR = "validator"

class Plugin(ABC):
    """插件基类"""
    
    @property
    @abstractmethod
    def name(self) -> str:
        """插件名称"""
        pass
    
    @property
    @abstractmethod
    def version(self) -> str:
        """插件版本"""
        pass
    
    @property
    @abstractmethod
    def plugin_type(self) -> PluginType:
        """插件类型"""
        pass
    
    @abstractmethod
    def initialize(self, config: Dict) -> bool:
        """初始化插件"""
        pass
    
    @abstractmethod
    def cleanup(self) -> bool:
        """清理资源"""
        pass
    
    def get_metadata(self) -> Dict:
        """获取插件元数据"""
        return {
            'name': self.name,
            'version': self.version,
            'type': self.plugin_type.value,
            'author': getattr(self, 'author', 'Unknown'),
            'description': getattr(self, 'description', ''),
            'dependencies': getattr(self, 'dependencies', [])
        }

class ScraperPlugin(Plugin):
    """抓取器插件接口"""
    
    @abstractmethod
    def fetch_page(self, url: str, config: Dict) -> Optional[bytes]:
        """抓取页面"""
        pass
    
    @abstractmethod
    def extract_links(self, content: bytes, base_url: str) -> List[str]:
        """提取链接"""
        pass
    
    def supports_url(self, url: str) -> bool:
        """检查是否支持该 URL"""
        return True

class ProcessorPlugin(Plugin):
    """处理器插件接口"""
    
    @abstractmethod
    def process_content(self, content: bytes, metadata: Dict) -> Dict:
        """处理内容"""
        pass
    
    @abstractmethod
    def extract_code(self, content: Dict) -> List[Dict]:
        """提取代码块"""
        pass
    
    def supports_content_type(self, content_type: str) -> bool:
        """检查是否支持该内容类型"""
        return True

class EnhancerPlugin(Plugin):
    """增强器插件接口"""
    
    @abstractmethod
    def enhance_skill(self, skill_dir: str, config: Dict) -> bool:
        """增强技能"""
        pass
    
    @abstractmethod
    def generate_examples(self, references: List[str]) -> List[str]:
        """生成示例"""
        pass
```

---

#### 4.2 插件注册表

```python
# core/plugins/registry.py

from typing import Dict, List, Optional, Type
from pathlib import Path
import importlib.util
import yaml

class PluginRegistry:
    """插件注册表"""
    
    def __init__(self):
        self.plugins: Dict[str, Plugin] = {}
        self.plugin_dirs: List[Path] = [
            Path.home() / '.skill-seekers' / 'plugins',  # 用户插件
            Path(__file__).parent / 'builtin'            # 内置插件
        ]
    
    def discover_plugins(self) -> List[str]:
        """发现所有可用插件"""
        discovered = []
        
        for plugin_dir in self.plugin_dirs:
            if not plugin_dir.exists():
                continue
            
            # 遍历插件目录
            for item in plugin_dir.iterdir():
                if not item.is_dir():
                    continue
                
                # 检查是否有 plugin.yml
                plugin_yml = item / 'plugin.yml'
                if plugin_yml.exists():
                    discovered.append(str(item))
        
        return discovered
    
    def load_plugin(self, plugin_path: str) -> Optional[Plugin]:
        """加载插件"""
        plugin_dir = Path(plugin_path)
        
        # 读取插件元数据
        plugin_yml = plugin_dir / 'plugin.yml'
        with open(plugin_yml) as f:
            metadata = yaml.safe_load(f)
        
        # 加载插件模块
        plugin_name = metadata['name']
        plugin_module = metadata['module']
        plugin_class = metadata['class']
        
        module_path = plugin_dir / f"{plugin_module}.py"
        
        # 动态导入
        spec = importlib.util.spec_from_file_location(plugin_name, module_path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        
        # 实例化插件
        plugin_cls = getattr(module, plugin_class)
        plugin = plugin_cls()
        
        # 初始化
        plugin_config = metadata.get('config', {})
        if not plugin.initialize(plugin_config):
            print(f"⚠️  插件初始化失败: {plugin_name}")
            return None
        
        return plugin
    
    def register_plugin(self, plugin: Plugin) -> bool:
        """注册插件"""
        if plugin.name in self.plugins:
            print(f"⚠️  插件已存在: {plugin.name}")
            return False
        
        self.plugins[plugin.name] = plugin
        print(f"✓ 插件已注册: {plugin.name} v{plugin.version}")
        return True
    
    def get_plugin(self, name: str, plugin_type: Optional[PluginType] = None) -> Optional[Plugin]:
        """获取插件"""
        plugin = self.plugins.get(name)
        
        if plugin and plugin_type:
            if plugin.plugin_type != plugin_type:
                return None
        
        return plugin
    
    def list_plugins(self, plugin_type: Optional[PluginType] = None) -> List[Plugin]:
        """列出插件"""
        if plugin_type:
            return [p for p in self.plugins.values() if p.plugin_type == plugin_type]
        return list(self.plugins.values())
    
    def unload_plugin(self, name: str) -> bool:
        """卸载插件"""
        if name not in self.plugins:
            return False
        
        plugin = self.plugins[name]
        plugin.cleanup()
        del self.plugins[name]
        
        print(f"✓ 插件已卸载: {name}")
        return True
    
    def load_all(self) -> int:
        """加载所有插件"""
        discovered = self.discover_plugins()
        loaded = 0
        
        for plugin_path in discovered:
            plugin = self.load_plugin(plugin_path)
            if plugin:
                if self.register_plugin(plugin):
                    loaded += 1
        
        print(f"✓ 已加载 {loaded} 个插件")
        return loaded
```

#### 4.3 钩子系统

```python
# core/plugins/hooks.py

from typing import Callable, List, Dict, Any
from enum import Enum

class HookPoint(Enum):
    """钩子点"""
    # 抓取钩子
    BEFORE_SCRAPE = "before_scrape"
    AFTER_SCRAPE = "after_scrape"
    BEFORE_FETCH_PAGE = "before_fetch_page"
    AFTER_FETCH_PAGE = "after_fetch_page"
    ON_ERROR = "on_error"
    
    # 处理钩子
    BEFORE_PROCESS = "before_process"
    AFTER_PROCESS = "after_process"
    
    # 构建钩子
    BEFORE_BUILD = "before_build"
    AFTER_BUILD = "after_build"

class HookManager:
    """钩子管理器"""
    
    def __init__(self):
        self.hooks: Dict[HookPoint, List[Callable]] = {
            hook: [] for hook in HookPoint
        }
    
    def register_hook(self, hook_point: HookPoint, callback: Callable, priority: int = 0):
        """注册钩子"""
        self.hooks[hook_point].append({
            'callback': callback,
            'priority': priority
        })
        
        # 按优先级排序
        self.hooks[hook_point].sort(key=lambda h: h['priority'], reverse=True)
    
    def run_hook(self, hook_point: HookPoint, *args, **kwargs) -> Any:
        """运行钩子"""
        result = args[0] if args else None
        
        for hook in self.hooks[hook_point]:
            try:
                # 执行钩子，传递上一个钩子的结果
                result = hook['callback'](result, *args[1:], **kwargs)
            except Exception as e:
                print(f"⚠️  钩子执行失败: {hook_point.value} - {e}")
        
        return result
    
    def has_hooks(self, hook_point: HookPoint) -> bool:
        """检查是否有钩子"""
        return len(self.hooks[hook_point]) > 0
```

---

### 5. 插件示例

#### 5.1 自定义抓取器插件

```python
# plugins/custom-auth-scraper/scraper.py

from core.plugins import ScraperPlugin, PluginType
import requests

class CustomAuthScraper(ScraperPlugin):
    """自定义认证抓取器"""
    
    name = "custom-auth-scraper"
    version = "1.0.0"
    plugin_type = PluginType.SCRAPER
    author = "Your Name"
    description = "支持自定义认证的抓取器"
    
    def __init__(self):
        self.token = None
        self.session = None
    
    def initialize(self, config: Dict) -> bool:
        """初始化插件"""
        # 读取认证配置
        self.token = config.get('token') or os.getenv('AUTH_TOKEN')
        
        if not self.token:
            print("❌ 未配置认证 token")
            return False
        
        # 创建会话
        self.session = requests.Session()
        self.session.headers.update({
            'Authorization': f'Bearer {self.token}'
        })
        
        print(f"✓ {self.name} 初始化成功")
        return True
    
    def cleanup(self) -> bool:
        """清理资源"""
        if self.session:
            self.session.close()
        return True
    
    def fetch_page(self, url: str, config: Dict) -> Optional[bytes]:
        """抓取页面（带认证）"""
        try:
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            return response.content
        except Exception as e:
            print(f"❌ 抓取失败: {e}")
            return None
    
    def extract_links(self, content: bytes, base_url: str) -> List[str]:
        """提取链接（复用默认实现）"""
        from bs4 import BeautifulSoup
        from urllib.parse import urljoin
        
        soup = BeautifulSoup(content, 'html.parser')
        links = []
        
        for a in soup.find_all('a', href=True):
            href = a['href']
            absolute_url = urljoin(base_url, href)
            links.append(absolute_url)
        
        return links
    
    def supports_url(self, url: str) -> bool:
        """检查是否支持该 URL"""
        # 只支持内部文档域名
        return 'internal-docs.company.com' in url
```

**插件配置**：
```yaml
# plugins/custom-auth-scraper/plugin.yml

name: custom-auth-scraper
version: 1.0.0
type: scraper
author: Your Name
description: 支持自定义认证的抓取器

# 插件入口
module: scraper
class: CustomAuthScraper

# 依赖
dependencies:
  - requests>=2.32.0

# 配置模板
config:
  token: null  # 从环境变量 AUTH_TOKEN 读取
  timeout: 30
  retry: 3

# 钩子
hooks:
  - before_fetch_page
  - after_fetch_page
  - on_error
```

#### 5.2 内容清洗插件

```python
# plugins/content-cleaner/processor.py

from core.plugins import ProcessorPlugin, PluginType
from bs4 import BeautifulSoup
import re

class ContentCleanerPlugin(ProcessorPlugin):
    """内容清洗插件"""
    
    name = "content-cleaner"
    version = "1.0.0"
    plugin_type = PluginType.PROCESSOR
    
    def initialize(self, config: Dict) -> bool:
        """初始化"""
        self.remove_patterns = config.get('remove_patterns', [])
        self.replace_patterns = config.get('replace_patterns', {})
        return True
    
    def cleanup(self) -> bool:
        """清理"""
        return True
    
    def process_content(self, content: bytes, metadata: Dict) -> Dict:
        """处理内容"""
        # 解析 HTML
        soup = BeautifulSoup(content, 'html.parser')
        
        # 移除不需要的元素
        for pattern in self.remove_patterns:
            for element in soup.select(pattern):
                element.decompose()
        
        # 获取文本
        text = soup.get_text()
        
        # 文本替换
        for pattern, replacement in self.replace_patterns.items():
            text = re.sub(pattern, replacement, text)
        
        # 清理空白
        text = re.sub(r'\n\s*\n', '\n\n', text)
        text = text.strip()
        
        return {
            'text': text,
            'cleaned': True,
            'original_length': len(content),
            'cleaned_length': len(text)
        }
    
    def extract_code(self, content: Dict) -> List[Dict]:
        """提取代码块"""
        text = content.get('text', '')
        
        # 查找代码块
        code_blocks = []
        pattern = r'```(\w+)?\n(.*?)```'
        
        for match in re.finditer(pattern, text, re.DOTALL):
            language = match.group(1) or 'unknown'
            code = match.group(2).strip()
            
            code_blocks.append({
                'language': language,
                'code': code,
                'length': len(code)
            })
        
        return code_blocks
```

---

### 6. 集成到现有系统

#### 6.1 修改 Scraper

```python
# src/skill_seekers/cli/doc_scraper.py

from core.plugins import PluginRegistry, HookManager, HookPoint

class DocumentScraper:
    """文档抓取器（支持插件）"""
    
    def __init__(self, config_path: str):
        # ✅ 保持现有初始化
        self.config_path = config_path
        self.config = self.load_config(config_path)
        
        # 🌟 新增：插件系统（可选）
        self.plugins = PluginRegistry()
        self.hooks = HookManager()
        
        # 加载插件（如果配置了）
        if self.config.get('plugins', {}).get('enabled', False):
            self._load_plugins()
    
    def _load_plugins(self):
        """加载插件"""
        # 发现并加载所有插件
        self.plugins.load_all()
        
        # 注册插件的钩子
        for plugin in self.plugins.list_plugins():
            self._register_plugin_hooks(plugin)
    
    def _register_plugin_hooks(self, plugin: Plugin):
        """注册插件钩子"""
        # 抓取器插件
        if isinstance(plugin, ScraperPlugin):
            # 注册 fetch_page 钩子
            self.hooks.register_hook(
                HookPoint.BEFORE_FETCH_PAGE,
                lambda url: plugin.fetch_page(url, self.config)
            )
        
        # 处理器插件
        if isinstance(plugin, ProcessorPlugin):
            # 注册 process_content 钩子
            self.hooks.register_hook(
                HookPoint.AFTER_FETCH_PAGE,
                lambda content: plugin.process_content(content, {})
            )
    
    def fetch_page(self, url: str):
        """抓取页面（支持插件钩子）"""
        # 🌟 运行 before 钩子
        if self.hooks.has_hooks(HookPoint.BEFORE_FETCH_PAGE):
            url = self.hooks.run_hook(HookPoint.BEFORE_FETCH_PAGE, url)
        
        # ✅ 保持现有逻辑
        try:
            response = requests.get(url, timeout=30)
            content = response.content
        except Exception as e:
            # 🌟 运行错误钩子
            if self.hooks.has_hooks(HookPoint.ON_ERROR):
                self.hooks.run_hook(HookPoint.ON_ERROR, e, url)
            raise
        
        # 🌟 运行 after 钩子
        if self.hooks.has_hooks(HookPoint.AFTER_FETCH_PAGE):
            content = self.hooks.run_hook(HookPoint.AFTER_FETCH_PAGE, content)
        
        return content
```

---

### 7. 插件管理命令

```python
# src/skill_seekers/cli/plugin_manager.py

import click

@click.group()
def plugin():
    """插件管理"""
    pass

@plugin.command('list')
@click.option('--type', type=click.Choice(['scraper', 'processor', 'enhancer']))
def list_plugins(type):
    """列出已安装的插件"""
    registry = PluginRegistry()
    registry.load_all()
    
    plugin_type = PluginType(type) if type else None
    plugins = registry.list_plugins(plugin_type)
    
    if not plugins:
        print("未找到插件")
        return
    
    print(f"\n已安装的插件 ({len(plugins)}):\n")
    
    for plugin in plugins:
        metadata = plugin.get_metadata()
        print(f"📦 {metadata['name']} v{metadata['version']}")
        print(f"   类型: {metadata['type']}")
        print(f"   作者: {metadata['author']}")
        print(f"   描述: {metadata['description']}")
        print()

@plugin.command('install')
@click.argument('plugin_path')
def install_plugin(plugin_path):
    """安装插件"""
    print(f"📦 安装插件: {plugin_path}")
    
    # 复制插件到用户目录
    import shutil
    from pathlib import Path
    
    plugin_dir = Path(plugin_path)
    target_dir = Path.home() / '.skill-seekers' / 'plugins' / plugin_dir.name
    
    if target_dir.exists():
        print(f"⚠️  插件已存在: {plugin_dir.name}")
        return
    
    shutil.copytree(plugin_dir, target_dir)
    
    print(f"✓ 插件已安装: {plugin_dir.name}")
    print(f"📁 位置: {target_dir}")

@plugin.command('uninstall')
@click.argument('plugin_name')
def uninstall_plugin(plugin_name):
    """卸载插件"""
    print(f"🗑️  卸载插件: {plugin_name}")
    
    target_dir = Path.home() / '.skill-seekers' / 'plugins' / plugin_name
    
    if not target_dir.exists():
        print(f"❌ 插件不存在: {plugin_name}")
        return
    
    import shutil
    shutil.rmtree(target_dir)
    
    print(f"✓ 插件已卸载: {plugin_name}")

@plugin.command('search')
@click.argument('keyword')
def search_plugins(keyword):
    """搜索插件市场"""
    print(f"🔍 搜索插件: {keyword}")
    
    # TODO: 实现插件市场搜索
    print("插件市场功能开发中...")
```

---

### 8. 配置示例

```yaml
# .iflow/config.yml

plugins:
  enabled: true                    # 启用插件系统
  
  auto_load: true                  # 自动加载所有插件
  
  directories:                     # 插件目录
    - ~/.skill-seekers/plugins     # 用户插件
    - ./plugins                    # 项目插件
  
  # 启用的插件
  active:
    - name: custom-auth-scraper
      config:
        token_env: AUTH_TOKEN
    
    - name: content-cleaner
      config:
        remove_patterns:
          - "nav"
          - "footer"
          - ".sidebar"
        replace_patterns:
          "\\s+": " "
```

---

### 9. 测试用例

```python
# tests/test_plugins.py

import pytest
from core.plugins import PluginRegistry, ScraperPlugin

class TestPluginRegistry:
    """插件注册表测试"""
    
    def test_discover_plugins(self, tmp_path):
        """测试发现插件"""
        # 创建测试插件
        plugin_dir = tmp_path / "test-plugin"
        plugin_dir.mkdir()
        
        (plugin_dir / "plugin.yml").write_text("""
name: test-plugin
version: 1.0.0
type: scraper
module: plugin
class: TestPlugin
""")
        
        # 发现插件
        registry = PluginRegistry()
        registry.plugin_dirs = [tmp_path]
        discovered = registry.discover_plugins()
        
        assert len(discovered) == 1
        assert "test-plugin" in discovered[0]
    
    def test_load_plugin(self, tmp_path):
        """测试加载插件"""
        # 创建测试插件
        plugin_dir = tmp_path / "test-plugin"
        plugin_dir.mkdir()
        
        # 创建插件代码
        (plugin_dir / "plugin.py").write_text("""
from core.plugins import ScraperPlugin, PluginType

class TestPlugin(ScraperPlugin):
    name = "test-plugin"
    version = "1.0.0"
    plugin_type = PluginType.SCRAPER
    
    def initialize(self, config):
        return True
    
    def cleanup(self):
        return True
    
    def fetch_page(self, url, config):
        return b"test content"
    
    def extract_links(self, content, base_url):
        return []
""")
        
        # 加载插件
        registry = PluginRegistry()
        plugin = registry.load_plugin(str(plugin_dir))
        
        assert plugin is not None
        assert plugin.name == "test-plugin"
```

---

### 10. 实施计划

| 任务 | 描述 | 预计时间 |
|------|------|----------|
| T1 | 设计插件接口 | 4 小时 |
| T2 | 实现插件注册表 | 6 小时 |
| T3 | 实现钩子系统 | 4 小时 |
| T4 | 集成到现有系统 | 6 小时 |
| T5 | 创建示例插件 | 4 小时 |
| T6 | 插件管理命令 | 4 小时 |
| T7 | 测试 | 6 小时 |
| T8 | 文档 | 4 小时 |

**总计**：38 小时（约 5 个工作日）

---

**文档版本**：1.0  
**创建日期**：2025-12-18  
**状态**：待实施
