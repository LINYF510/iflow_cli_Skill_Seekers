# 事件驱动架构

## 📋 产品需求文档（PRD）

### 1. 背景和动机

**现状问题**：
- 组件间紧密耦合，修改一个影响其他
- 难以添加新功能而不影响现有代码
- 无法灵活组合不同的处理流程
- 缺乏统一的扩展机制

**用户痛点**：
```
场景描述：
- 用户想在抓取完成后自动发送通知
- 需要修改核心抓取代码
- 担心影响其他功能
- 无法轻松添加或移除功能

用户期望：
- 通过插件添加功能
- 不修改核心代码
- 灵活组合功能
- 独立开发和部署
```

**业务价值**：
- 组件耦合度降低 80%
- 工作流灵活性提升 200%
- 可测试性提升 150%
- 支持第三方生态

---

### 2. 目标用户和场景

**目标用户**：
- 需要定制化功能的企业用户
- 第三方插件开发者
- 需要灵活工作流的用户
- 系统集成商

**核心场景**：

#### 场景 1：插件化扩展
```
用户操作：
1. 开发自定义通知插件
2. 注册到事件系统
3. 监听抓取完成事件
4. 自动发送邮件通知

预期结果：
- 不修改核心代码
- 插件独立部署
- 可随时启用/禁用
```

#### 场景 2：工作流编排
```
用户操作：
1. 定义事件链：抓取→分析→通知→归档
2. 每个步骤独立处理
3. 失败时不影响其他步骤
4. 可动态调整流程

预期结果：
- 灵活的工作流
- 故障隔离
- 易于维护
```

#### 场景 3：系统集成
```
用户操作：
1. 外部系统订阅事件
2. 接收抓取进度更新
3. 触发内部流程
4. 实现实时同步

预期结果：
- 松耦合集成
- 实时数据流
- 双向通信
```

---

### 3. 功能需求

#### 3.1 核心功能

**FR-1：事件总线**
- **描述**：统一的事件发布订阅机制
- **优先级**：P0
- **实现方式**：
  - 内存事件总线
  - 事件路由
  - 异步分发

**FR-2：事件定义**
- **描述**：标准化的事件格式
- **优先级**：P0
- **实现方式**：
  - 事件基类
  - 事件类型注册
  - 事件序列化

**FR-3：插件接口**
- **描述**：统一的插件开发接口
- **优先级**：P0
- **实现方式**：
  - 插件基类
  - 生命周期管理
  - 依赖注入

#### 3.2 高级功能

**FR-4：事件溯源**
- **描述**：持久化事件历史
- **优先级**：P1
- **实现方式**：
  - 事件存储
  - 重放机制
  - 状态重建

**FR-5：事件过滤**
- **描述**：基于条件的事件路由
- **优先级**：P1
- **实现方式**：
  - 条件表达式
  - 动态路由
  - 性能优化

---

### 4. 非功能需求

**NFR-1：性能**
- 事件延迟 < 10ms
- 支持 10k+ 事件/秒
- 内存使用稳定

**NFR-2：可靠性**
- 事件不丢失
- 故障隔离
- 优雅降级

**NFR-3：可扩展性**
- 支持动态加载插件
- 支持分布式事件
- 支持事件持久化

**NFR-4：兼容性**
- 向后兼容
- 插件版本管理
- API 稳定性

---

### 5. 成功指标

| 指标 | 当前 | 目标 | 测量方法 |
|------|------|------|----------|
| 组件耦合度 | 高 | 降低 80% | 依赖关系分析 |
| 工作流灵活性 | 低 | 提升 200% | 可组合流程数 |
| 插件开发时间 | N/A | < 1 天 | 从开发到部署 |
| 事件处理延迟 | N/A | < 10ms | 端到端测量 |
| 系统可测试性 | 低 | 提升 150% | 单元测试覆盖率 |

---

## 🏗️ 技术设计文档（TDD）

### 1. 架构设计

#### 1.1 整体架构

```
┌─────────────────────────────────────────────────────────┐
│                Event-Driven Architecture                 │
├─────────────────────────────────────────────────────────┤
│  ┌──────────────┐      ┌──────────────┐                │
│  │ Event Bus    │─────>│ Event Store  │                │
│  │              │      │ (Optional)   │                │
│  └──────┬───────┘      └──────┬───────┘                │
│         │                     │                         │
│         ├─> Publishers       ├─> Event History       │
│         │   - Scraper         │   - Persistence       │
│         │   - Analyzer        │   - Replay            │
│         │   - Builder         │                       │
│         │                     │                       │
│         ├─> Subscribers       ├─> State Management    │
│         │   - Notifier        │   - Snapshot          │
│         │   - Logger          │   - Recovery          │
│         │   - Plugin A        │                       │
│         │   - Plugin B        │                       │
│         │                     │                       │
│         └─> Event Router      └─> Query Interface     │
│             - Filtering           - Read Models        │
│             - Routing            - Projections         │
└─────────────────────────────────────────────────────────┘
```

#### 1.2 组件说明

**EventBus（事件总线）**
- 职责：事件的中央分发器
- 关键功能：
  - 注册订阅者
  - 发布事件
  - 异步分发

**Event（事件）**
- 职责：封装事件数据
- 关键功能：
  - 事件元数据
  - 序列化
  - 版本控制

---

### 2. 数据模型

#### 2.1 核心数据结构

```python
from dataclasses import dataclass
from typing import Any, Dict, Optional, List
from datetime import datetime
from enum import Enum
import uuid

class EventStatus(Enum):
    """事件状态"""
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"

@dataclass
class Event:
    """事件基类"""
    event_id: str
    event_type: str
    timestamp: datetime
    source: str
    data: Dict[str, Any]
    version: str = "1.0"
    metadata: Optional[Dict[str, Any]] = None
    
    def __post_init__(self):
        if not self.event_id:
            self.event_id = str(uuid.uuid4())

@dataclass
class ScrapingStartedEvent(Event):
    """抓取开始事件"""
    url: str
    config: Dict[str, Any]
    
    def __post_init__(self):
        self.event_type = "scraping.started"
        super().__post_init__()

@dataclass
class ScrapingCompletedEvent(Event):
    """抓取完成事件"""
    url: str
    pages_count: int
    duration: float
    
    def __post_init__(self):
        self.event_type = "scraping.completed"
        super().__post_init__()

@dataclass
class SkillBuiltEvent(Event):
    """技能构建完成事件"""
    skill_name: str
    output_path: str
    size: int
    
    def __post_init__(self):
        self.event_type = "skill.built"
        super().__post_init__()
```

#### 2.2 事件流配置

```yaml
# .iflow/events.yml

events:
  # 事件定义
  definitions:
    scraping.started:
      description: "抓取开始"
      schema:
        url: string
        config: object
    
    scraping.completed:
      description: "抓取完成"
      schema:
        url: string
        pages_count: integer
        duration: number
    
    skill.built:
      description: "技能构建完成"
      schema:
        skill_name: string
        output_path: string
        size: integer
  
  # 事件流
  flows:
    default:
      - scraping.started
      - scraping.completed
      - skill.built
    
    with_notification:
      - scraping.started
      - scraping.completed
        - notification.send
      - skill.built
        - notification.send
        - storage.backup
```

---

### 3. 接口设计

#### 3.1 核心接口

```python
from abc import ABC, abstractmethod
from typing import List, Callable, Any

class EventHandler(ABC):
    """事件处理器接口"""
    
    @abstractmethod
    def handle(self, event: Event) -> None:
        """处理事件"""
        pass
    
    @abstractmethod
    def can_handle(self, event_type: str) -> bool:
        """判断是否能处理事件"""
        pass

class EventStore(ABC):
    """事件存储接口"""
    
    @abstractmethod
    def save(self, event: Event) -> bool:
        """保存事件"""
        pass
    
    @abstractmethod
    def get_events(self, event_type: str, limit: int = 100) -> List[Event]:
        """获取事件"""
        pass
    
    @abstractmethod
    def replay(self, event_type: str, handler: EventHandler) -> None:
        """重放事件"""
        pass

class EventRouter(ABC):
    """事件路由接口"""
    
    @abstractmethod
    def route(self, event: Event) -> List[EventHandler]:
        """路由事件到处理器"""
        pass
```

---

### 4. 核心算法

#### 4.1 事件分发算法

```python
import asyncio
from typing import Dict, List
from concurrent.futures import ThreadPoolExecutor

class EventBus:
    """事件总线实现"""
    
    def __init__(self):
        self.subscribers: Dict[str, List[EventHandler]] = {}
        self.executor = ThreadPoolExecutor(max_workers=10)
        self.running = True
    
    def subscribe(self, event_type: str, handler: EventHandler):
        """订阅事件"""
        if event_type not in self.subscribers:
            self.subscribers[event_type] = []
        
        self.subscribers[event_type].append(handler)
    
    def unsubscribe(self, event_type: str, handler: EventHandler):
        """取消订阅"""
        if event_type in self.subscribers:
            self.subscribers[event_type].remove(handler)
    
    async def publish(self, event: Event):
        """发布事件（异步）"""
        if not self.running:
            return
        
        # 获取订阅者
        handlers = self.subscribers.get(event.event_type, [])
        
        if not handlers:
            return
        
        # 并行处理
        tasks = []
        for handler in handlers:
            if handler.can_handle(event.event_type):
                task = asyncio.create_task(
                    self._handle_event_async(handler, event)
                )
                tasks.append(task)
        
        # 等待所有处理完成
        if tasks:
            await asyncio.gather(*tasks, return_exceptions=True)
    
    def publish_sync(self, event: Event):
        """发布事件（同步）"""
        if not self.running:
            return
        
        handlers = self.subscribers.get(event.event_type, [])
        
        for handler in handlers:
            if handler.can_handle(event.event_type):
                self.executor.submit(self._handle_event, handler, event)
    
    async def _handle_event_async(self, handler: EventHandler, event: Event):
        """异步处理事件"""
        try:
            await asyncio.get_event_loop().run_in_executor(
                self.executor,
                handler.handle,
                event
            )
        except Exception as e:
            logger.error(f"Event handler error: {e}")
    
    def _handle_event(self, handler: EventHandler, event: Event):
        """同步处理事件"""
        try:
            handler.handle(event)
        except Exception as e:
            logger.error(f"Event handler error: {e}")
```

---

### 5. 关键代码实现

#### 5.1 事件系统核心

```python
# src/skill_seekers/events/event_system.py

import json
import logging
from typing import Dict, List, Type, Any
from datetime import datetime
from .event_bus import EventBus
from .event_store import MemoryEventStore
from .plugins import PluginManager

logger = logging.getLogger(__name__)

class EventSystem:
    """事件系统"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.event_bus = EventBus()
        self.event_store = MemoryEventStore()
        self.plugin_manager = PluginManager()
        
        # 注册内置事件
        self._register_builtin_events()
        
        # 加载插件
        if config.get('plugins', {}).get('enabled', True):
            self._load_plugins()
    
    def _register_builtin_events(self):
        """注册内置事件处理器"""
        from .handlers.logging_handler import LoggingHandler
        from .handlers.metrics_handler import MetricsHandler
        
        # 日志处理器
        self.event_bus.subscribe("*", LoggingHandler())
        
        # 指标处理器
        if self.config.get('metrics', {}).get('enabled', True):
            self.event_bus.subscribe("*", MetricsHandler())
    
    def _load_plugins(self):
        """加载插件"""
        plugins = self.plugin_manager.discover_plugins()
        
        for plugin in plugins:
            try:
                plugin.init(self.event_bus)
                logger.info(f"Loaded plugin: {plugin.name}")
            except Exception as e:
                logger.error(f"Failed to load plugin {plugin.name}: {e}")
    
    async def emit(self, event: Event):
        """发送事件"""
        # 持久化事件
        if self.config.get('event_store', {}).get('enabled', False):
            self.event_store.save(event)
        
        # 发布事件
        await self.event_bus.publish(event)
    
    def emit_sync(self, event: Event):
        """同步发送事件"""
        if self.config.get('event_store', {}).get('enabled', False):
            self.event_store.save(event)
        
        self.event_bus.publish_sync(event)
    
    def get_events(self, event_type: str = None, limit: int = 100) -> List[Event]:
        """获取事件历史"""
        return self.event_store.get_events(event_type, limit)
    
    def replay_events(self, event_type: str, handler: EventHandler):
        """重放事件"""
        self.event_store.replay(event_type, handler)


# 集成到抓取器
class EventDrivenScraper:
    """事件驱动的抓取器"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.event_system = EventSystem(config.get('events', {}))
    
    def scrape(self, urls: List[str]):
        """抓取文档"""
        # 发送开始事件
        start_event = ScrapingStartedEvent(
            event_id="",
            event_type="scraping.started",
            timestamp=datetime.now(),
            source="scraper",
            data={
                "urls": urls,
                "config": self.config
            },
            url=urls[0] if urls else "",
            config=self.config
        )
        
        self.event_system.emit_sync(start_event)
        
        try:
            # 执行抓取
            results = []
            for url in urls:
                result = self._scrape_page(url)
                results.append(result)
                
                # 发送页面完成事件
                page_event = PageScrapedEvent(
                    event_id="",
                    event_type="scraping.page_completed",
                    timestamp=datetime.now(),
                    source="scraper",
                    data={"url": url, "result": result},
                    url=url,
                    result=result
                )
                self.event_system.emit_sync(page_event)
            
            # 发送完成事件
            complete_event = ScrapingCompletedEvent(
                event_id="",
                event_type="scraping.completed",
                timestamp=datetime.now(),
                source="scraper",
                data={
                    "total_pages": len(results),
                    "successful": sum(1 for r in results if r['success'])
                },
                url=urls[0] if urls else "",
                pages_count=len(results),
                duration=0  # TODO: 计算实际耗时
            )
            
            self.event_system.emit_sync(complete_event)
            
            return results
            
        except Exception as e:
            # 发送错误事件
            error_event = ScrapingFailedEvent(
                event_id="",
                event_type="scraping.failed",
                timestamp=datetime.now(),
                source="scraper",
                data={"error": str(e), "url": urls[0] if urls else ""},
                error=str(e),
                url=urls[0] if urls else ""
            )
            self.event_system.emit_sync(error_event)
            raise
```

#### 5.2 插件系统

```python
# src/skill_seekers/events/plugins.py

import os
import importlib
from typing import List, Dict
from abc import ABC, abstractmethod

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
    
    @abstractmethod
    def init(self, event_bus: EventBus):
        """初始化插件"""
        pass
    
    @abstractmethod
    def destroy(self):
        """销毁插件"""
        pass

class PluginManager:
    """插件管理器"""
    
    def __init__(self):
        self.plugins: Dict[str, Plugin] = {}
        self.plugin_paths = [
            "skill_seekers.plugins.builtin",
            "skill_seekers_plugins"
        ]
    
    def discover_plugins(self) -> List[Plugin]:
        """发现插件"""
        plugins = []
        
        for path in self.plugin_paths:
            try:
                module_plugins = self._load_plugins_from_path(path)
                plugins.extend(module_plugins)
            except Exception as e:
                logger.warning(f"Failed to load plugins from {path}: {e}")
        
        return plugins
    
    def _load_plugins_from_path(self, path: str) -> List[Plugin]:
        """从路径加载插件"""
        plugins = []
        
        try:
            module = importlib.import_module(path)
            
            # 查找插件类
            for attr_name in dir(module):
                attr = getattr(module, attr_name)
                
                if (isinstance(attr, type) and 
                    issubclass(attr, Plugin) and 
                    attr != Plugin):
                    
                    plugin = attr()
                    plugins.append(plugin)
                    self.plugins[plugin.name] = plugin
        
        except ImportError:
            # 路径不存在，忽略
            pass
        
        return plugins
    
    def get_plugin(self, name: str) -> Plugin:
        """获取插件"""
        return self.plugins.get(name)
    
    def list_plugins(self) -> List[str]:
        """列出所有插件"""
        return list(self.plugins.keys())


# 示例插件：邮件通知
class EmailNotificationPlugin(Plugin):
    """邮件通知插件"""
    
    @property
    def name(self) -> str:
        return "email_notification"
    
    @property
    def version(self) -> str:
        return "1.0.0"
    
    def init(self, event_bus: EventBus):
        self.event_bus = event_bus
        
        # 订阅事件
        event_bus.subscribe("scraping.completed", self)
        event_bus.subscribe("skill.built", self)
    
    def destroy(self):
        # 取消订阅
        self.event_bus.unsubscribe("scraping.completed", self)
        self.event_bus.unsubscribe("skill.built", self)
    
    def can_handle(self, event_type: str) -> bool:
        return event_type in ["scraping.completed", "skill.built"]
    
    def handle(self, event: Event):
        """处理事件"""
        if event.event_type == "scraping.completed":
            self._send_scraping_notification(event)
        elif event.event_type == "skill.built":
            self._send_build_notification(event)
    
    def _send_scraping_notification(self, event: ScrapingCompletedEvent):
        """发送抓取完成通知"""
        subject = f"抓取完成: {event.pages_count} 页面"
        body = f"成功抓取 {event.pages_count} 页面，耗时 {event.duration:.2f} 秒"
        
        # TODO: 实际发送邮件
        logger.info(f"Email notification: {subject}")
    
    def _send_build_notification(self, event: SkillBuiltEvent):
        """发送构建完成通知"""
        subject = f"技能构建完成: {event.skill_name}"
        body = f"技能 {event.skill_name} 已构建完成，大小: {event.size} 字节"
        
        # TODO: 实际发送邮件
        logger.info(f"Email notification: {subject}")
```

---

## 6. 集成到现有系统

### 6.1 修改配置文件

```json
{
  "name": "react",
  "events": {
    "enabled": true,
    "event_store": {
      "enabled": true,
      "backend": "memory",
      "max_events": 10000
    },
    "plugins": {
      "enabled": true,
      "paths": [
        "skill_seekers.plugins.builtin",
        "skill_seekers_plugins"
      ]
    },
    "metrics": {
      "enabled": true
    }
  }
}
```

### 6.2 添加 CLI 命令

```python
# src/skill_seekers/cli/main.py

@cli.command()
@click.option('--event-type', help='事件类型')
@click.option('--limit', default=50, help='事件数量')
def events(event_type, limit):
    """查看事件历史"""
    from skill_seekers.events.event_system import EventSystem
    
    system = EventSystem({})
    events = system.get_events(event_type, limit)
    
    for event in events:
        print(f"{event.timestamp} - {event.event_type}")
        print(f"  Data: {event.data}")
        print()

@cli.command()
def plugins():
    """列出已加载的插件"""
    from skill_seekers.events.plugins import PluginManager
    
    manager = PluginManager()
    plugins = manager.discover_plugins()
    
    print("Available plugins:")
    for plugin in plugins:
        print(f"  - {plugin.name} v{plugin.version}")
```

---

## 7. 配置示例

### 7.1 基础配置

```yaml
# .iflow/events.yml

events:
  enabled: true
  
  # 事件存储
  event_store:
    enabled: false
    backend: memory  # memory, file, redis
    max_events: 10000
  
  # 插件配置
  plugins:
    enabled: true
    auto_load: true
    paths:
      - skill_seekers.plugins.builtin
      - skill_seekers_plugins
  
  # 指标收集
  metrics:
    enabled: true
    interval: 60  # 秒
```

### 7.2 高级配置

```yaml
# .iflow/events.yml

events:
  enabled: true
  
  event_store:
    enabled: true
    backend: redis
    redis:
      host: localhost
      port: 6379
      db: 1
    retention_days: 30
  
  plugins:
    enabled: true
    config:
      email_notification:
        smtp_host: smtp.gmail.com
        smtp_port: 587
        username: alerts@example.com
        password: ${EMAIL_PASSWORD}
      
      webhook:
        url: https://hooks.slack.com/services/xxx
        events:
          - scraping.completed
          - skill.built
  
  metrics:
    enabled: true
    prometheus:
      enabled: true
      port: 9090
```

---

## 8. 测试用例

### 8.1 单元测试

```python
# tests/test_event_system.py

import pytest
from skill_seekers.events.event_system import EventSystem, Event
from skill_seekers.events.plugins import Plugin

class TestEventSystem:
    """事件系统测试"""
    
    def test_event_creation(self):
        """测试事件创建"""
        event = Event(
            event_id="test-1",
            event_type="test.event",
            timestamp=datetime.now(),
            source="test",
            data={"key": "value"}
        )
        
        assert event.event_id == "test-1"
        assert event.event_type == "test.event"
        assert event.data["key"] == "value"
    
    def test_event_subscription(self):
        """测试事件订阅"""
        system = EventSystem({})
        
        # 创建测试处理器
        events_received = []
        
        class TestHandler:
            def handle(self, event):
                events_received.append(event)
            
            def can_handle(self, event_type):
                return event_type == "test.event"
        
        handler = TestHandler()
        system.event_bus.subscribe("test.event", handler)
        
        # 发送事件
        event = Event(
            event_id="test-2",
            event_type="test.event",
            timestamp=datetime.now(),
            source="test",
            data={}
        )
        
        system.emit_sync(event)
        
        # 验证事件被处理
        assert len(events_received) == 1
        assert events_received[0].event_id == "test-2"
    
    def test_plugin_loading(self):
        """测试插件加载"""
        from skill_seekers.events.plugins import PluginManager
        
        manager = PluginManager()
        plugins = manager.discover_plugins()
        
        # 验证插件被加载
        assert len(plugins) > 0
        
        # 验证插件接口
        for plugin in plugins:
            assert hasattr(plugin, 'name')
            assert hasattr(plugin, 'version')
            assert hasattr(plugin, 'init')
```

---

## 9. 实施计划

### 9.1 任务分解

| 任务 | 描述 | 预计时间 | 依赖 |
|------|------|----------|------|
| T1 | 设计事件架构和数据模型 | 2 小时 | 无 |
| T2 | 实现事件总线 | 3 小时 | T1 |
| T3 | 实现事件存储 | 3 小时 | T1 |
| T4 | 实现插件系统 | 4 小时 | T1 |
| T5 | 实现内置事件处理器 | 3 小时 | T2 |
| T6 | 集成到抓取器 | 3 小时 | T2, T4 |
| T7 | 实现事件路由和过滤 | 3 小时 | T2 |
| T8 | 添加示例插件 | 2 小时 | T4 |
| T9 | 编写单元测试 | 4 小时 | T2, T3, T4 |
| T10 | 性能测试和优化 | 2 小时 | T9 |
| T11 | 编写文档 | 2 小时 | T6 |

**总计**：31 小时（约 4 个工作日）

### 9.2 里程碑

- **M1**（2 天）：完成核心功能（T1-T4）
- **M2**（3 天）：完成集成和扩展（T5-T8）
- **M3**（4 天）：完成测试和文档（T9-T11）

---

## 10. 风险评估

| 风险 | 概率 | 影响 | 缓解措施 |
|------|------|------|----------|
| 事件风暴 | 中 | 中 | 1. 事件限流<br>2. 批量处理<br>3. 背压控制 |
| 插件冲突 | 中 | 中 | 1. 插件隔离<br>2. 依赖管理<br>3. 版本控制 |
| 性能退化 | 低 | 中 | 1. 异步处理<br>2. 事件池化<br>3. 性能监控 |
| 调试困难 | 中 | 低 | 1. 事件追踪<br>2. 调试工具<br>3. 日志增强 |

---

## 11. 成功指标

### 11.1 功能指标

- ✅ 支持事件发布订阅
- ✅ 支持插件系统
- ✅ 支持事件存储
- ✅ 支持事件路由
- ✅ 提供 5+ 内置插件

### 11.2 性能指标

- ✅ 事件延迟 < 10ms
- ✅ 支持 10k+ 事件/秒
- ✅ 内存使用稳定
- ✅ 插件加载 < 1 秒

### 11.3 可扩展性指标

- ✅ 组件耦合度降低 80%
- ✅ 工作流灵活性提升 200%
- ✅ 可测试性提升 150%
- ✅ 支持第三方插件

---

**文档版本**：1.0  
**创建日期**：2025-12-18  
**最后更新**：2025-12-18  
**状态**：待实施