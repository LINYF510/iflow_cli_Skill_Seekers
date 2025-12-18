# 分布式追踪

## 📋 产品需求文档（PRD）

### 1. 背景和动机

**现状问题**：
- 无法追踪请求在系统中的完整路径
- 性能瓶颈难以定位
- 跨组件调用链不透明
- 分布式环境下问题排查困难

**用户痛点**：
```
场景描述：
- 用户报告抓取任务很慢
- 开发者不知道瓶颈在哪
- 是网络问题？解析问题？还是构建问题？
- 需要逐个组件添加日志，效率低

用户期望：
- 一条请求的完整调用链
- 自动识别性能瓶颈
- 可视化调用关系
- 详细的性能指标
```

**业务价值**：
- 问题定位时间减少 90%
- 性能优化有完整依据
- 端到端可见性 100%
- 支持复杂系统调试

---

### 2. 目标用户和场景

**目标用户**：
- 需要性能优化的开发者
- 运维人员
- 系统架构师
- 技术支持团队

**核心场景**：

#### 场景 1：性能瓶颈定位
```
用户操作：
1. 运行抓取任务，开启追踪
2. 系统自动生成追踪数据
3. 查看调用链图
4. 识别最慢的操作
5. 针对性优化

预期结果：
- 快速定位瓶颈
- 精确的性能数据
- 优化效果可量化
```

#### 场景 2：错误追踪
```
用户操作：
1. 抓取任务失败
2. 查看错误追踪
3. 定位错误发生的组件
4. 查看错误上下文
5. 快速修复

预期结果：
- 错误根因分析
- 完整的错误上下文
- 减少调试时间
```

#### 场景 3：系统监控
```
用户操作：
1. 实时查看系统追踪
2. 监控关键指标
3. 设置告警阈值
4. 及时发现问题

预期结果：
- 实时系统健康
- 主动发现问题
- 提高系统稳定性
```

---

### 3. 功能需求

#### 3.1 核心功能

**FR-1：OpenTelemetry 集成**
- **描述**：使用行业标准追踪框架
- **优先级**：P0
- **实现方式**：
  - OpenTelemetry Python SDK
  - 自动埋点
  - 追踪上下文传播

**FR-2：Span 和 Trace**
- **描述**：追踪单元和追踪链
- **优先级**：P0
- **实现方式**：
  - 自动创建 Span
  - 嵌套 Span 支持
  - 自定义标签

**FR-3：上下文传播**
- **描述**：跨组件传递追踪信息
- **优先级**：P0
- **实现方式**：
  - HTTP 头传播
  - 异步任务传播
  - 进程内传播

#### 3.2 高级功能

**FR-4：性能指标**
- **描述**：收集和展示性能数据
- **优先级**：P1
- **实现方式**：
  - 延迟统计
  - 吞吐量统计
  - 错误率统计

**FR-5：可视化界面**
- **描述**：展示调用链和性能数据
- **优先级**：P1
- **实现方式**：
  - Jaeger 集成
  - Zipkin 支持
  - 自定义 UI

---

### 4. 非功能需求

**NFR-1：性能**
- 追踪开销 < 5%
- 不影响业务性能
- 支持高并发

**NFR-2：可靠性**
- 追踪数据不丢失
- 异常情况优雅处理
- 降级机制

**NFR-3：可扩展性**
- 支持自定义埋点
- 支持多种后端
- 支持采样策略

**NFR-4：兼容性**
- 向后兼容
- 不影响现有功能
- 可配置启用

---

### 5. 成功指标

| 指标 | 当前 | 目标 | 测量方法 |
|------|------|------|----------|
| 问题定位时间 | 60 分钟 | 6 分钟 | 从发现到解决的时间 |
| 性能瓶颈识别率 | 0% | 100% | 自动识别的瓶颈比例 |
| 追踪覆盖率 | 0% | 90% | 被追踪的关键操作比例 |
| 追踪开销 | N/A | < 5% | 追踪对性能的影响 |
| 可视化完整性 | N/A | 100% | 完整调用链展示比例 |

---

## 🏗️ 技术设计文档（TDD）

### 1. 架构设计

#### 1.1 整体架构

```
┌─────────────────────────────────────────────────────────┐
│                Distributed Tracing                      │
├─────────────────────────────────────────────────────────┤
│  ┌──────────────┐      ┌──────────────┐                │
│  │ OpenTelemetry│─────>│ Trace Exporter│                │
│  │ SDK          │      │              │                │
│  └──────┬───────┘      └──────┬───────┘                │
│         │                     │                         │
│         ├─> Tracer           ├─> Jaeger              │
│         │   - Auto Instrumentation│                   │
│         │   - Manual Spans    ├─> Zipkin              │
│         │                     │                       │
│         ├─> Context          ├─> Prometheus          │
│         │   - Propagation     │   - Metrics           │
│         │   - Extraction      │                       │
│         │                     │                       │
│         └─> Sampling         └─> Custom Backend      │
│             - Rate Based          │                   │
│             - Probability         │                   │
└─────────────────────────────────────────────────────────┘
```

#### 1.2 组件说明

**Tracer（追踪器）**
- 职责：创建和管理 Span
- 关键功能：
  - 自动埋点
  - 手动埋点
  - 上下文管理

**Trace Exporter（追踪导出器）**
- 职责：导出追踪数据
- 关键功能：
  - 多后端支持
  - 批量导出
  - 错误处理

---

### 2. 数据模型

#### 2.1 核心数据结构

```python
from dataclasses import dataclass
from typing import Dict, List, Optional
from datetime import datetime
from enum import Enum

class SpanKind(Enum):
    """Span 类型"""
    INTERNAL = "INTERNAL"
    SERVER = "SERVER"
    CLIENT = "CLIENT"
    PRODUCER = "PRODUCER"
    CONSUMER = "CONSUMER"

class SpanStatus(Enum):
    """Span 状态"""
    OK = "OK"
    ERROR = "ERROR"
    UNSET = "UNSET"

@dataclass
class SpanAttribute:
    """Span 属性"""
    key: str
    value: str
    type: str = "string"

@dataclass
class SpanEvent:
    """Span 事件"""
    name: str
    timestamp: datetime
    attributes: Dict[str, str]

@dataclass
class SpanData:
    """Span 数据"""
    trace_id: str
    span_id: str
    parent_span_id: Optional[str]
    name: str
    kind: SpanKind
    start_time: datetime
    end_time: Optional[datetime]
    status: SpanStatus
    attributes: List[SpanAttribute]
    events: List[SpanEvent]
```

#### 2.2 追踪配置

```yaml
# .iflow/tracing.yml

tracing:
  enabled: true
  
  # 服务信息
  service:
    name: "skill-seekers"
    version: "2.1.1"
    environment: "production"
  
  # 采样策略
  sampling:
    type: "probability"  # probability, rate, always_on, always_off
    probability: 0.1  # 10% 采样率
    rate: 100  # 每秒最多 100 个追踪
  
  # 导出器
  exporters:
    jaeger:
      enabled: true
      endpoint: "http://localhost:14268/api/traces"
    
    zipkin:
      enabled: false
      endpoint: "http://localhost:9411/api/v2/spans"
    
    file:
      enabled: false
      path: ".iflow/traces.json"
  
  # 自动埋点
  instrumentation:
    http:
      enabled: true
      capture_headers: false
    
    requests:
      enabled: true
    
    database:
      enabled: true
```

---

### 3. 接口设计

#### 3.1 核心接口

```python
from abc import ABC, abstractmethod
from typing import Optional, Dict, Any

class Tracer(ABC):
    """追踪器接口"""
    
    @abstractmethod
    def start_span(self, name: str, parent: Optional['Span'] = None) -> 'Span':
        """开始 Span"""
        pass
    
    @abstractmethod
    def get_current_span(self) -> Optional['Span']:
        """获取当前 Span"""
        pass

class Span(ABC):
    """Span 接口"""
    
    @abstractmethod
    def set_attribute(self, key: str, value: Any) -> None:
        """设置属性"""
        pass
    
    @abstractmethod
    def add_event(self, name: str, attributes: Optional[Dict[str, Any]] = None) -> None:
        """添加事件"""
        pass
    
    @abstractmethod
    def end(self) -> None:
        """结束 Span"""
        pass

class TraceExporter(ABC):
    """追踪导出器接口"""
    
    @abstractmethod
    def export(self, spans: List[SpanData]) -> bool:
        """导出 Span 数据"""
        pass
```

---

### 4. 核心算法

#### 4.1 上下文传播算法

```python
import contextvars
from typing import Optional

# 上下文变量
current_span: contextvars.ContextVar[Optional['Span']] = contextvars.ContextVar(
    'current_span', default=None
)

class TraceContext:
    """追踪上下文"""
    
    @staticmethod
    def get_current_span() -> Optional['Span']:
        """获取当前 Span"""
        return current_span.get()
    
    @staticmethod
    def set_current_span(span: Optional['Span']) -> contextvars.Token:
        """设置当前 Span"""
        return current_span.set(span)
    
    @staticmethod
    def with_span(span: 'Span'):
        """上下文管理器"""
        return _SpanContextManager(span)

class _SpanContextManager:
    """Span 上下文管理器"""
    
    def __init__(self, span: 'Span'):
        self.span = span
        self.token = None
    
    def __enter__(self):
        self.token = TraceContext.set_current_span(self.span)
        return self.span
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.token:
            current_span.reset(self.token)

# HTTP 头传播
class HTTPPropagator:
    """HTTP 传播器"""
    
    TRACE_PARENT_HEADER = "traceparent"
    TRACE_STATE_HEADER = "tracestate"
    
    def inject(self, headers: Dict[str, str], span: 'Span'):
        """注入追踪信息到 HTTP 头"""
        trace_id = span.get_trace_id()
        span_id = span.get_span_id()
        
        # traceparent 格式: version-trace_id-parent_id-flags
        traceparent = f"00-{trace_id}-{span_id}-01"
        headers[self.TRACE_PARENT_HEADER] = traceparent
    
    def extract(self, headers: Dict[str, str]) -> Optional[Dict[str, str]]:
        """从 HTTP 头提取追踪信息"""
        traceparent = headers.get(self.TRACE_PARENT_HEADER)
        if not traceparent:
            return None
        
        # 解析 traceparent
        parts = traceparent.split('-')
        if len(parts) != 4:
            return None
        
        return {
            'trace_id': parts[1],
            'parent_span_id': parts[2],
            'flags': parts[3]
        }
```

---

### 5. 关键代码实现

#### 5.1 追踪系统

```python
# src/skill_seekers/tracing/tracer.py

import time
import uuid
from typing import Dict, List, Optional, Any
from opentelemetry import trace
from opentelemetry.exporter.jaeger.thrift import JaegerExporter
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.sdk.trace.sampling import TraceIdRatioBased
from .utils import logger

class SkillSeekersTracer:
    """Skill Seekers 追踪器"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.tracer = None
        self._setup_tracing()
    
    def _setup_tracing(self):
        """设置追踪"""
        if not self.config.get('enabled', False):
            return
        
        # 创建 TracerProvider
        trace.set_tracer_provider(TracerProvider())
        tracer_provider = trace.get_tracer_provider()
        
        # 设置采样
        sampling_config = self.config.get('sampling', {})
        if sampling_config.get('type') == 'probability':
            sampler = TraceIdRatioBased(sampling_config.get('probability', 0.1))
            tracer_provider.sampler = sampler
        
        # 添加导出器
        self._setup_exporters(tracer_provider)
        
        # 获取 tracer
        self.tracer = trace.get_tracer(
            self.config['service']['name'],
            self.config['service']['version']
        )
        
        logger.info("Tracing initialized")
    
    def _setup_exporters(self, tracer_provider):
        """设置导出器"""
        exporters = self.config.get('exporters', {})
        
        # Jaeger
        if exporters.get('jaeger', {}).get('enabled', False):
            jaeger_exporter = JaegerExporter(
                endpoint=exporters['jaeger']['endpoint']
            )
            tracer_provider.add_span_processor(
                BatchSpanProcessor(jaeger_exporter)
            )
            logger.info("Jaeger exporter enabled")
        
        # 文件导出器（用于调试）
        if exporters.get('file', {}).get('enabled', False):
            from .file_exporter import FileExporter
            file_exporter = FileExporter(
                exporters['file']['path']
            )
            tracer_provider.add_span_processor(
                BatchSpanProcessor(file_exporter)
            )
            logger.info("File exporter enabled")
    
    def start_span(self, name: str, **kwargs) -> 'SpanWrapper':
        """开始 Span"""
        if not self.tracer:
            return SpanWrapper(None)
        
        span = self.tracer.start_span(name, **kwargs)
        return SpanWrapper(span)
    
    def trace_function(self, name: str = None):
        """函数装饰器"""
        def decorator(func):
            def wrapper(*args, **kwargs):
                span_name = name or f"{func.__module__}.{func.__name__}"
                
                with self.start_span(span_name) as span:
                    # 添加函数参数
                    if args:
                        span.set_attribute("function.args_count", len(args))
                    if kwargs:
                        span.set_attribute("function.kwargs_count", len(kwargs))
                    
                    try:
                        result = func(*args, **kwargs)
                        span.set_status(trace.Status(trace.StatusCode.OK))
                        return result
                    except Exception as e:
                        span.set_status(
                            trace.Status(
                                trace.StatusCode.ERROR,
                                description=str(e)
                            )
                        )
                        span.record_exception(e)
                        raise
            
            return wrapper
        return decorator


class SpanWrapper:
    """Span 包装器"""
    
    def __init__(self, span: Optional[trace.Span]):
        self.span = span
    
    def __enter__(self):
        if self.span:
            self.span.__enter__()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.span:
            self.span.__exit__(exc_type, exc_val, exc_tb)
    
    def set_attribute(self, key: str, value: Any):
        """设置属性"""
        if self.span:
            self.span.set_attribute(key, value)
    
    def add_event(self, name: str, attributes: Optional[Dict[str, Any]] = None):
        """添加事件"""
        if self.span:
            self.span.add_event(name, attributes or {})
    
    def set_status(self, status):
        """设置状态"""
        if self.span:
            self.span.set_status(status)
    
    def record_exception(self, exception: Exception):
        """记录异常"""
        if self.span:
            self.span.record_exception(exception)


# 全局追踪器实例
_tracer: Optional[SkillSeekersTracer] = None

def init_tracing(config: Dict):
    """初始化追踪系统"""
    global _tracer
    _tracer = SkillSeekersTracer(config)

def get_tracer() -> SkillSeekersTracer:
    """获取追踪器"""
    global _tracer
    if _tracer is None:
        # 使用默认配置
        _tracer = SkillSeekersTracer({'enabled': False})
    return _tracer
```

#### 5.2 自动埋点

```python
# src/skill_seekers/tracing/instrumentation.py

import functools
import requests
from typing import Any, Callable
from .tracer import get_tracer

class Instrumentation:
    """自动埋点"""
    
    @staticmethod
    def instrument_requests():
        """埋点 requests 库"""
        original_request = requests.request
        
        @functools.wraps(original_request)
        def traced_request(method: str, url: str, **kwargs) -> Any:
            tracer = get_tracer()
            
            with tracer.start_span(f"HTTP {method}") as span:
                span.set_attribute("http.method", method)
                span.set_attribute("http.url", url)
                span.set_attribute("http.scheme", url.split('://')[0])
                
                try:
                    response = original_request(method, url, **kwargs)
                    
                    span.set_attribute("http.status_code", response.status_code)
                    span.set_attribute("http.status_text", response.reason)
                    
                    if response.ok:
                        span.set_status(trace.Status(trace.StatusCode.OK))
                    else:
                        span.set_status(
                            trace.Status(
                                trace.StatusCode.ERROR,
                                description=f"HTTP {response.status_code}"
                            )
                        )
                    
                    return response
                
                except Exception as e:
                    span.set_status(
                        trace.Status(
                            trace.StatusCode.ERROR,
                            description=str(e)
                        )
                    )
                    span.record_exception(e)
                    raise
        
        requests.request = traced_request
    
    @staticmethod
    def instrument_scraper(scraper_class):
        """埋点抓取器"""
        original_scrape_page = scraper_class._scrape_page
        
        @functools.wraps(original_scrape_page)
        def traced_scrape_page(self, url: str) -> Any:
            tracer = get_tracer()
            
            with tracer.start_span("scrape_page") as span:
                span.set_attribute("scraper.url", url)
                span.set_attribute("scraper.class", self.__class__.__name__)
                
                start_time = time.time()
                
                try:
                    result = original_scrape_page(self, url)
                    
                    duration = time.time() - start_time
                    span.set_attribute("scraper.duration", duration)
                    
                    if result:
                        span.set_attribute("scraper.success", True)
                        span.set_status(trace.Status(trace.StatusCode.OK))
                    else:
                        span.set_attribute("scraper.success", False)
                        span.set_status(
                            trace.Status(
                                trace.StatusCode.ERROR,
                                description="Scraping failed"
                            )
                        )
                    
                    return result
                
                except Exception as e:
                    duration = time.time() - start_time
                    span.set_attribute("scraper.duration", duration)
                    span.set_attribute("scraper.success", False)
                    
                    span.set_status(
                        trace.Status(
                            trace.StatusCode.ERROR,
                            description=str(e)
                        )
                    )
                    span.record_exception(e)
                    raise
        
        scraper_class._scrape_page = traced_scrape_page
    
    @staticmethod
    def instrument_builder(builder_class):
        """埋点构建器"""
        original_build = builder_class.build
        
        @functools.wraps(original_build)
        def traced_build(self, *args, **kwargs) -> Any:
            tracer = get_tracer()
            
            with tracer.start_span("build_skill") as span:
                span.set_attribute("builder.class", self.__class__.__name__)
                span.set_attribute("builder.pages_count", len(getattr(self, 'pages', [])))
                
                start_time = time.time()
                
                try:
                    result = original_build(self, *args, **kwargs)
                    
                    duration = time.time() - start_time
                    span.set_attribute("builder.duration", duration)
                    
                    if result:
                        output_size = self._get_output_size(result)
                        span.set_attribute("builder.output_size", output_size)
                        span.set_status(trace.Status(trace.StatusCode.OK))
                    
                    return result
                
                except Exception as e:
                    duration = time.time() - start_time
                    span.set_attribute("builder.duration", duration)
                    
                    span.set_status(
                        trace.Status(
                            trace.StatusCode.ERROR,
                            description=str(e)
                        )
                    )
                    span.record_exception(e)
                    raise
        
        builder_class.build = traced_build
```

---

## 6. 集成到现有系统

### 6.1 初始化追踪

```python
# src/skill_seekers/cli/main.py

from skill_seekers.tracing import init_tracing

@cli.command()
@click.option('--config', required=True, help='配置文件路径')
@click.option('--tracing', is_flag=True, help='启用分布式追踪')
def scrape(config, tracing):
    """抓取文档"""
    # 加载配置
    with open(config) as f:
        cfg = json.load(f)
    
    # 初始化追踪
    if tracing or cfg.get('tracing', {}).get('enabled', False):
        tracing_config = cfg.get('tracing', {'enabled': True})
        init_tracing(tracing_config)
        
        # 启用自动埋点
        from skill_seekers.tracing.instrumentation import Instrumentation
        Instrumentation.instrument_requests()
        Instrumentation.instrument_scraper(DocumentationScraper)
        Instrumentation.instrument_builder(SkillBuilder)
    
    # 执行抓取
    scraper = DocumentationScraper(cfg)
    scraper.scrape()
```

### 6.2 添加追踪命令

```python
# src/skill_seekers/cli/main.py

@cli.command()
@click.option('--service', default='skill-seekers', help='服务名称')
@click.option('--duration', default=30, help='追踪时长（秒）')
def trace(service, duration):
    """实时查看追踪数据"""
    import time
    
    print(f"开始追踪服务: {service}")
    print(f"追踪时长: {duration} 秒")
    print("请访问 http://localhost:16686 查看 Jaeger UI")
    
    time.sleep(duration)
    print("追踪结束")
```

---

## 7. 配置示例

### 7.1 基础配置

```yaml
# .iflow/tracing.yml

tracing:
  enabled: true
  
  service:
    name: "skill-seekers"
    version: "2.1.1"
    environment: "development"
  
  sampling:
    type: "probability"
    probability: 0.1  # 10% 采样率
  
  exporters:
    jaeger:
      enabled: true
      endpoint: "http://localhost:14268/api/traces"
```

### 7.2 生产配置

```yaml
# .iflow/tracing.yml

tracing:
  enabled: true
  
  service:
    name: "skill-seekers"
    version: "2.1.1"
    environment: "production"
  
  sampling:
    type: "rate"
    rate: 100  # 每秒最多 100 个追踪
  
  exporters:
    jaeger:
      enabled: true
      endpoint: "http://jaeger-collector:14268/api/traces"
      tls:
        enabled: true
        cert_path: "/etc/ssl/certs/jaeger.crt"
    
    zipkin:
      enabled: true
      endpoint: "http://zipkin:9411/api/v2/spans"
  
  instrumentation:
    http:
      enabled: true
      capture_headers: false
      capture_request_body: false
      capture_response_body: false
    
    requests:
      enabled: true
    
    database:
      enabled: true
      capture_statement: false
```

---

## 8. 测试用例

### 8.1 单元测试

```python
# tests/test_tracing.py

import pytest
from skill_seekers.tracing.tracer import SkillSeekersTracer, SpanWrapper

class TestTracing:
    """追踪系统测试"""
    
    def test_tracer_initialization(self):
        """测试追踪器初始化"""
        config = {
            'enabled': True,
            'service': {
                'name': 'test',
                'version': '1.0.0'
            },
            'sampling': {
                'type': 'always_on'
            },
            'exporters': {
                'file': {
                    'enabled': True,
                    'path': '/tmp/test_traces.json'
                }
            }
        }
        
        tracer = SkillSeekersTracer(config)
        assert tracer.tracer is not None
    
    def test_span_creation(self):
        """测试 Span 创建"""
        config = {'enabled': False}
        tracer = SkillSeekersTracer(config)
        
        with tracer.start_span("test_span") as span:
            assert isinstance(span, SpanWrapper)
    
    def test_function_tracing(self):
        """测试函数追踪"""
        config = {'enabled': False}
        tracer = SkillSeekersTracer(config)
        
        @tracer.trace_function("test_function")
        def test_func(x, y):
            return x + y
        
        result = test_func(1, 2)
        assert result == 3
    
    def test_http_instrumentation(self):
        """测试 HTTP 埋点"""
        from skill_seekers.tracing.instrumentation import Instrumentation
        
        # 启用埋点
        Instrumentation.instrument_requests()
        
        # 发送请求
        response = requests.get("https://httpbin.org/get")
        
        assert response.status_code == 200
```

---

## 9. 实施计划

### 9.1 任务分解

| 任务 | 描述 | 预计时间 | 依赖 |
|------|------|----------|------|
| T1 | 设计追踪架构 | 2 小时 | 无 |
| T2 | 实现 Tracer 和 Span | 3 小时 | T1 |
| T3 | 实现 OpenTelemetry 集成 | 4 小时 | T2 |
| T4 | 实现自动埋点 | 4 小时 | T3 |
| T5 | 实现导出器（Jaeger/文件） | 3 小时 | T3 |
| T6 | 集成到抓取器 | 2 小时 | T4 |
| T7 | 实现上下文传播 | 3 小时 | T2 |
| T8 | 添加 CLI 命令 | 2 小时 | T6 |
| T9 | 编写单元测试 | 4 小时 | T2, T3, T4 |
| T10 | 性能测试和优化 | 2 小时 | T9 |
| T11 | 编写文档 | 2 小时 | T8 |

**总计**：31 小时（约 4 个工作日）

### 9.2 里程碑

- **M1**（2 天）：完成核心功能（T1-T3）
- **M2**（3 天）：完成埋点和集成（T4-T7）
- **M3**（4 天）：完成测试和文档（T8-T11）

---

## 10. 风险评估

| 风险 | 概率 | 影响 | 缓解措施 |
|------|------|------|----------|
| 性能影响 | 中 | 中 | 1. 采样策略<br>2. 异步导出<br>3. 性能监控 |
| 数据量过大 | 中 | 低 | 1. 智能采样<br>2. 数据压缩<br>3. 保留策略 |
| 依赖复杂性 | 中 | 低 | 1. 可选依赖<br>2. 降级机制<br>3. 清晰文档 |
| 调试困难 | 低 | 低 | 1. 本地导出<br>2. 调试工具<br>3. 日志增强 |

---

## 11. 成功指标

### 11.1 功能指标

- ✅ 支持 OpenTelemetry 标准
- ✅ 支持自动埋点
- ✅ 支持 Jaeger 导出
- ✅ 支持上下文传播
- ✅ 追踪覆盖率 > 90%

### 11.2 性能指标

- ✅ 追踪开销 < 5%
- ✅ 支持高并发
- ✅ 延迟 < 10ms
- ✅ 数据不丢失

### 11.3 可用性指标

- ✅ 问题定位时间减少 90%
- ✅ 端到端可见性 100%
- ✅ 支持实时监控
- ✅ 可视化展示

---

**文档版本**：1.0  
**创建日期**：2025-12-18  
**最后更新**：2025-12-18  
**状态**：待实施