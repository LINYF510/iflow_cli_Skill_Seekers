# 实时监控仪表板

## 📋 产品需求文档（PRD）

### 1. 背景和动机

**现状问题**：
- 无法实时查看系统运行状态
- 缺乏直观的性能指标展示
- 问题发现滞后，影响用户体验
- 运维成本高，需要人工监控

**用户痛点**：
```
场景描述：
- 用户运行大型抓取任务
- 不知道进度如何
- 出现问题无法及时发现
- 只能通过日志文件查看状态

用户期望：
- Web 界面实时显示进度
- 图表展示性能指标
- 告警通知异常情况
- 历史数据分析
```

**业务价值**：
- 可见性提升 400%
- 问题发现时间减少 80%
- 运维效率提升 200%
- 用户体验显著改善

---

### 2. 目标用户和场景

**目标用户**：
- 需要监控抓取进度的用户
- 运维人员
- 系统管理员
- 技术支持团队

**核心场景**：

#### 场景 1：实时进度监控
```
用户操作：
1. 启动抓取任务
2. 打开监控仪表板
3. 实时查看抓取进度
4. 监控性能指标
5. 及时发现问题

预期结果：
- 实时进度显示
- 性能指标可视化
- 问题及时发现
```

#### 场景 2：历史数据分析
```
用户操作：
1. 查看历史抓取记录
2. 分析性能趋势
3. 对比不同配置效果
4. 优化抓取策略

预期结果：
- 历史数据可视化
- 趋势分析
- 决策支持
```

#### 场景 3：告警和通知
```
用户操作：
1. 设置告警规则
2. 系统自动监控
3. 异常时发送通知
4. 快速响应处理

预期结果：
- 主动告警
- 及时通知
- 快速响应
```

---

### 3. 功能需求

#### 3.1 核心功能

**FR-1：实时监控界面**
- **描述**：Web 界面实时显示系统状态
- **优先级**：P0
- **实现方式**：
  - React 前端
  - WebSocket 实时更新
  - 响应式设计

**FR-2：性能指标图表**
- **描述**：可视化展示关键指标
- **优先级**：P0
- **实现方式**：
  - Chart.js 图表库
  - 实时数据更新
  - 多种图表类型

**FR-3：告警系统**
- **描述**：异常检测和通知
- **优先级**：P0
- **实现方式**：
  - 规则引擎
  - 多渠道通知
  - 告警历史

#### 3.2 高级功能

**FR-4：历史数据分析**
- **描述**：存储和查询历史数据
- **优先级**：P1
- **实现方式**：
  - 时间序列数据库
  - 数据聚合
  - 趋势分析

**FR-5：自定义仪表板**
- **描述**：用户自定义监控面板
- **优先级**：P1
- **实现方式**：
  - 拖拽式布局
  - 组件库
  - 配置保存

---

### 4. 非功能需求

**NFR-1：性能**
- UI 响应时间 < 100ms
- 数据更新延迟 < 1 秒
- 支持并发用户 > 10

**NFR-2：可靠性**
- 7×24 小时可用
- 数据不丢失
- 自动恢复

**NFR-3：易用性**
- 直观的界面设计
- 无需培训
- 移动端适配

**NFR-4：安全性**
- 认证和授权
- 数据加密
- 访问控制

---

### 5. 成功指标

| 指标 | 当前 | 目标 | 测量方法 |
|------|------|------|----------|
| 可见性 | 低 | 提升 400% | 监控覆盖率 |
| 问题发现时间 | 60 分钟 | 12 分钟 | 平均发现时间 |
| 用户满意度 | 3.0/5 | 4.5/5 | 用户反馈 |
| 运维效率 | 低 | 提升 200% | 处理问题数/时间 |
| 系统可用性 | 95% | 99.9% | 正常运行时间 |

---

## 🏗️ 技术设计文档（TDD）

### 1. 架构设计

#### 1.1 整体架构

```
┌─────────────────────────────────────────────────────────┐
│                Monitoring Dashboard                      │
├─────────────────────────────────────────────────────────┤
│  ┌──────────────┐      ┌──────────────┐                │
│  │ Web UI       │─────>│ REST API     │                │
│  │ (React)      │      │              │                │
│  └──────┬───────┘      └──────┬───────┘                │
│         │                     │                         │
│         ├─> Dashboard         ├─> Metrics Endpoint   │
│         │   - Real-time       │   - Prometheus       │
│         │   - Charts          │   - Custom           │
│         │                     │                       │
│         ├─> Alerts            ├─> Alert Manager      │
│         │   - Rules           │   - Evaluation       │
│         │   - Notifications   │   - Dispatch         │
│         │                     │                       │
│         └─> History           └─> Data Store         │
│             - Trends              │   - InfluxDB        │
│             - Analysis           │   - Retention       │
└─────────────────────────────────────────────────────────┘
```

#### 1.2 组件说明

**Web UI（Web 界面）**
- 职责：用户交互界面
- 关键功能：
  - 实时数据展示
  - 图表渲染
  - 用户交互

**REST API（API 服务）**
- 职责：数据接口服务
- 关键功能：
  - 指标查询
  - 告警管理
  - 配置接口

---

### 2. 数据模型

#### 2.1 核心数据结构

```python
from dataclasses import dataclass
from typing import List, Dict, Optional, Any
from datetime import datetime
from enum import Enum

class MetricType(Enum):
    """指标类型"""
    COUNTER = "counter"
    GAUGE = "gauge"
    HISTOGRAM = "histogram"
    SUMMARY = "summary"

class AlertSeverity(Enum):
    """告警级别"""
    INFO = "info"
    WARNING = "warning"
    ERROR = "error"
    CRITICAL = "critical"

@dataclass
class Metric:
    """指标数据"""
    name: str
    type: MetricType
    value: float
    labels: Dict[str, str]
    timestamp: datetime

@dataclass
class Alert:
    """告警"""
    id: str
    name: str
    severity: AlertSeverity
    message: str
    condition: str
    triggered_at: datetime
    resolved_at: Optional[datetime] = None
    labels: Dict[str, str] = None

@dataclass
class Dashboard:
    """仪表板配置"""
    id: str
    name: str
    description: str
    widgets: List['Widget']
    layout: Dict[str, Any]
    created_at: datetime
    updated_at: datetime

@dataclass
class Widget:
    """仪表板组件"""
    id: str
    type: str  # chart, metric, table, log
    title: str
    query: str
    config: Dict[str, Any]
    position: Dict[str, int]
```

#### 2.2 指标定义

```python
# 系统指标
SYSTEM_METRICS = {
    "scraper_pages_total": {
        "type": "counter",
        "description": "抓取页面总数"
    },
    "scraper_pages_success": {
        "type": "counter",
        "description": "成功抓取页面数"
    },
    "scraper_duration_seconds": {
        "type": "histogram",
        "description": "抓取耗时分布"
    },
    "scraper_queue_size": {
        "type": "gauge",
        "description": "待抓取队列大小"
    },
    "system_cpu_usage": {
        "type": "gauge",
        "description": "CPU 使用率"
    },
    "system_memory_usage": {
        "type": "gauge",
        "description": "内存使用率"
    }
}

# 告警规则
ALERT_RULES = [
    {
        "name": "高错误率",
        "condition": "scraper_error_rate > 0.1",
        "severity": "warning",
        "duration": "5m"
    },
    {
        "name": "CPU 使用率过高",
        "condition": "system_cpu_usage > 0.8",
        "severity": "warning",
        "duration": "2m"
    },
    {
        "name": "内存不足",
        "condition": "system_memory_usage > 0.9",
        "severity": "critical",
        "duration": "1m"
    }
]
```

---

### 3. 接口设计

#### 3.1 REST API

```python
from fastapi import FastAPI, HTTPException
from typing import List, Optional

app = FastAPI(title="Skill Seekers Monitoring API")

@app.get("/api/v1/metrics")
async def get_metrics(
    metric_name: Optional[str] = None,
    start_time: Optional[datetime] = None,
    end_time: Optional[datetime] = None
) -> List[Metric]:
    """获取指标数据"""
    pass

@app.get("/api/v1/alerts")
async def get_alerts(
    severity: Optional[AlertSeverity] = None,
    active_only: bool = True
) -> List[Alert]:
    """获取告警列表"""
    pass

@app.post("/api/v1/alerts/{alert_id}/resolve")
async def resolve_alert(alert_id: str) -> Alert:
    """解决告警"""
    pass

@app.get("/api/v1/dashboards")
async def get_dashboards() -> List[Dashboard]:
    """获取仪表板列表"""
    pass

@app.post("/api/v1/dashboards")
async def create_dashboard(dashboard: Dashboard) -> Dashboard:
    """创建仪表板"""
    pass

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket 实时数据推送"""
    pass
```

---

### 4. 核心算法

#### 4.1 实时数据推送

```python
import asyncio
import json
from typing import Set
from fastapi import WebSocket

class WebSocketManager:
    """WebSocket 连接管理器"""
    
    def __init__(self):
        self.active_connections: Set[WebSocket] = set()
    
    async def connect(self, websocket: WebSocket):
        """建立连接"""
        await websocket.accept()
        self.active_connections.add(websocket)
    
    def disconnect(self, websocket: WebSocket):
        """断开连接"""
        self.active_connections.discard(websocket)
    
    async def broadcast(self, message: dict):
        """广播消息"""
        if not self.active_connections:
            return
        
        message_str = json.dumps(message)
        disconnected = set()
        
        for connection in self.active_connections:
            try:
                await connection.send_text(message_str)
            except:
                disconnected.add(connection)
        
        # 清理断开的连接
        for conn in disconnected:
            self.active_connections.discard(conn)

class MetricsCollector:
    """指标收集器"""
    
    def __init__(self, websocket_manager: WebSocketManager):
        self.websocket_manager = websocket_manager
        self.running = False
    
    async def start(self):
        """开始收集指标"""
        self.running = True
        
        while self.running:
            # 收集指标
            metrics = await self._collect_metrics()
            
            # 广播指标
            await self.websocket_manager.broadcast({
                "type": "metrics",
                "data": metrics
            })
            
            # 等待下次收集
            await asyncio.sleep(1)
    
    async def _collect_metrics(self) -> List[dict]:
        """收集系统指标"""
        import psutil
        
        metrics = []
        
        # CPU 使用率
        cpu_percent = psutil.cpu_percent()
        metrics.append({
            "name": "system_cpu_usage",
            "value": cpu_percent / 100,
            "timestamp": datetime.now().isoformat()
        })
        
        # 内存使用率
        memory = psutil.virtual_memory()
        metrics.append({
            "name": "system_memory_usage",
            "value": memory.percent / 100,
            "timestamp": datetime.now().isoformat()
        })
        
        # 磁盘使用率
        disk = psutil.disk_usage('/')
        metrics.append({
            "name": "system_disk_usage",
            "value": disk.used / disk.total,
            "timestamp": datetime.now().isoformat()
        })
        
        return metrics
```

---

### 5. 关键代码实现

#### 5.1 监控服务

```python
# src/skill_seekers/monitoring/server.py

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import uvicorn
from .metrics import MetricsCollector
from .alerts import AlertManager
from .dashboard import DashboardManager

app = FastAPI()

# 静态文件服务
app.mount("/static", StaticFiles(directory="static"), name="static")

# WebSocket 管理器
websocket_manager = WebSocketManager()

# 核心组件
metrics_collector = MetricsCollector(websocket_manager)
alert_manager = AlertManager(websocket_manager)
dashboard_manager = DashboardManager()

@app.get("/", response_class=HTMLResponse)
async def get_dashboard():
    """返回仪表板页面"""
    with open("static/index.html") as f:
        return HTMLResponse(f.read())

@app.get("/api/v1/metrics")
async def get_metrics(
    metric_name: Optional[str] = None,
    start_time: Optional[datetime] = None,
    end_time: Optional[datetime] = None
):
    """获取指标数据"""
    return await metrics_collector.get_metrics(
        metric_name, start_time, end_time
    )

@app.get("/api/v1/alerts")
async def get_alerts(
    severity: Optional[str] = None,
    active_only: bool = True
):
    """获取告警列表"""
    return await alert_manager.get_alerts(severity, active_only)

@app.post("/api/v1/alerts/{alert_id}/resolve")
async def resolve_alert(alert_id: str):
    """解决告警"""
    return await alert_manager.resolve_alert(alert_id)

@app.get("/api/v1/dashboards")
async def get_dashboards():
    """获取仪表板列表"""
    return await dashboard_manager.get_dashboards()

@app.post("/api/v1/dashboards")
async def create_dashboard(dashboard: dict):
    """创建仪表板"""
    return await dashboard_manager.create_dashboard(dashboard)

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket 实时数据推送"""
    await websocket_manager.connect(websocket)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        websocket_manager.disconnect(websocket)

@app.on_event("startup")
async def startup_event():
    """启动事件"""
    # 启动指标收集
    asyncio.create_task(metrics_collector.start())
    
    # 启动告警检查
    asyncio.create_task(alert_manager.start())

def run_server(host: str = "0.0.0.0", port: int = 8000):
    """运行监控服务器"""
    uvicorn.run(app, host=host, port=port)
```

#### 5.2 前端界面

```javascript
// static/js/dashboard.js

class Dashboard {
    constructor() {
        this.ws = null;
        this.charts = {};
        this.init();
    }
    
    init() {
        // 初始化 WebSocket
        this.initWebSocket();
        
        // 初始化图表
        this.initCharts();
        
        // 加载初始数据
        this.loadInitialData();
    }
    
    initWebSocket() {
        const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
        const wsUrl = `${protocol}//${window.location.host}/ws`;
        
        this.ws = new WebSocket(wsUrl);
        
        this.ws.onmessage = (event) => {
            const data = JSON.parse(event.data);
            this.handleWebSocketMessage(data);
        };
        
        this.ws.onclose = () => {
            // 重连逻辑
            setTimeout(() => this.initWebSocket(), 5000);
        };
    }
    
    initCharts() {
        // CPU 使用率图表
        const cpuCtx = document.getElementById('cpu-chart').getContext('2d');
        this.charts.cpu = new Chart(cpuCtx, {
            type: 'line',
            data: {
                labels: [],
                datasets: [{
                    label: 'CPU 使用率',
                    data: [],
                    borderColor: 'rgb(75, 192, 192)',
                    tension: 0.1
                }]
            },
            options: {
                scales: {
                    y: {
                        beginAtZero: true,
                        max: 1
                    }
                }
            }
        });
        
        // 内存使用率图表
        const memoryCtx = document.getElementById('memory-chart').getContext('2d');
        this.charts.memory = new Chart(memoryCtx, {
            type: 'line',
            data: {
                labels: [],
                datasets: [{
                    label: '内存使用率',
                    data: [],
                    borderColor: 'rgb(255, 99, 132)',
                    tension: 0.1
                }]
            },
            options: {
                scales: {
                    y: {
                        beginAtZero: true,
                        max: 1
                    }
                }
            }
        });
        
        // 抓取进度图表
        const progressCtx = document.getElementById('progress-chart').getContext('2d');
        this.charts.progress = new Chart(progressCtx, {
            type: 'doughnut',
            data: {
                labels: ['已完成', '进行中', '待处理'],
                datasets: [{
                    data: [0, 0, 0],
                    backgroundColor: [
                        'rgb(75, 192, 192)',
                        'rgb(255, 205, 86)',
                        'rgb(201, 203, 207)'
                    ]
                }]
            }
        });
    }
    
    handleWebSocketMessage(data) {
        switch (data.type) {
            case 'metrics':
                this.updateMetrics(data.data);
                break;
            case 'alerts':
                this.updateAlerts(data.data);
                break;
        }
    }
    
    updateMetrics(metrics) {
        metrics.forEach(metric => {
            switch (metric.name) {
                case 'system_cpu_usage':
                    this.updateChart(this.charts.cpu, metric.value);
                    break;
                case 'system_memory_usage':
                    this.updateChart(this.charts.memory, metric.value);
                    break;
            }
        });
    }
    
    updateChart(chart, value) {
        const now = new Date().toLocaleTimeString();
        
        // 保持最多 20 个数据点
        if (chart.data.labels.length > 20) {
            chart.data.labels.shift();
            chart.data.datasets[0].data.shift();
        }
        
        chart.data.labels.push(now);
        chart.data.datasets[0].data.push(value);
        chart.update('none');
    }
    
    async loadInitialData() {
        // 加载初始指标数据
        const response = await fetch('/api/v1/metrics');
        const metrics = await response.json();
        this.updateMetrics(metrics);
        
        // 加载告警
        const alertsResponse = await fetch('/api/v1/alerts');
        const alerts = await alertsResponse.json();
        this.updateAlerts(alerts);
    }
    
    updateAlerts(alerts) {
        const alertsContainer = document.getElementById('alerts');
        alertsContainer.innerHTML = '';
        
        alerts.forEach(alert => {
            const alertElement = document.createElement('div');
            alertElement.className = `alert alert-${alert.severity}`;
            alertElement.innerHTML = `
                <strong>${alert.name}</strong>: ${alert.message}
                <small>${new Date(alert.triggered_at).toLocaleString()}</small>
            `;
            alertsContainer.appendChild(alertElement);
        });
    }
}

// 初始化仪表板
document.addEventListener('DOMContentLoaded', () => {
    new Dashboard();
});
```

---

## 6. 集成到现有系统

### 6.1 修改抓取器

```python
# src/skill_seekers/cli/doc_scraper.py

from prometheus_client import Counter, Histogram, Gauge

# 定义指标
pages_total = Counter('scraper_pages_total', 'Total pages scraped')
pages_success = Counter('scraper_pages_success', 'Successfully scraped pages')
scrape_duration = Histogram('scraper_duration_seconds', 'Scraping duration')
queue_size = Gauge('scraper_queue_size', 'Queue size')

class DocumentationScraper:
    def __init__(self, config):
        self.config = config
        # 初始化指标
        self.metrics = {
            'pages_total': pages_total,
            'pages_success': pages_success,
            'scrape_duration': scrape_duration,
            'queue_size': queue_size
        }
    
    def scrape(self):
        """抓取文档"""
        with self.metrics['scrape_duration'].time():
            for url in self.urls:
                self.metrics['queue_size'].set(len(self.urls))
                
                try:
                    self._scrape_page(url)
                    self.metrics['pages_success'].inc()
                except:
                    pass
                finally:
                    self.metrics['pages_total'].inc()
```

### 6.2 添加 CLI 命令

```python
# src/skill_seekers/cli/main.py

@cli.command()
@click.option('--host', default='0.0.0.0', help='监听地址')
@click.option('--port', default=8000, help='监听端口')
def monitor(host, port):
    """启动监控服务"""
    from skill_seekers.monitoring.server import run_server
    
    print(f"启动监控服务: http://{host}:{port}")
    run_server(host, port)
```

---

## 7. 配置示例

### 7.1 基础配置

```yaml
# .iflow/monitoring.yml

monitoring:
  enabled: true
  
  # 服务配置
  server:
    host: "0.0.0.0"
    port: 8000
    static_dir: "static"
  
  # 指标配置
  metrics:
    enabled: true
    interval: 1  # 收集间隔（秒）
    retention: 7  # 保留天数
  
  # 告警配置
  alerts:
    enabled: true
    rules:
      - name: "高错误率"
        condition: "scraper_error_rate > 0.1"
        severity: "warning"
        duration: "5m"
        notifications:
          - type: "console"
          - type: "email"
            to: "admin@example.com"
```

---

## 8. 测试用例

### 8.1 单元测试

```python
# tests/test_monitoring.py

import pytest
from fastapi.testclient import TestClient
from skill_seekers.monitoring.server import app

client = TestClient(app)

class TestMonitoringAPI:
    """监控 API 测试"""
    
    def test_get_metrics(self):
        """测试获取指标"""
        response = client.get("/api/v1/metrics")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
    
    def test_get_alerts(self):
        """测试获取告警"""
        response = client.get("/api/v1/alerts")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
    
    def test_websocket(self):
        """测试 WebSocket 连接"""
        with client.websocket_connect("/ws") as websocket:
            # 发送测试消息
            websocket.send_text("ping")
            # 接收响应
            data = websocket.receive_text()
            assert data is not None
```

---

## 9. 实施计划

### 9.1 任务分解

| 任务 | 描述 | 预计时间 | 依赖 |
|------|------|----------|------|
| T1 | 设计监控架构 | 2 小时 | 无 |
| T2 | 实现 REST API | 4 小时 | T1 |
| T3 | 实现 WebSocket 服务 | 3 小时 | T2 |
| T4 | 实现前端界面 | 5 小时 | T1 |
| T5 | 实现指标收集 | 3 小时 | T2 |
| T6 | 实现告警系统 | 4 小时 | T2, T5 |
| T7 | 集成到抓取器 | 2 小时 | T5 |
| T8 | 实现历史数据存储 | 3 小时 | T2 |
| T9 | 编写测试 | 4 小时 | T2, T3, T4 |
| T10 | 部署和优化 | 2 小时 | T9 |
| T11 | 编写文档 | 2 小时 | T7 |

**总计**：34 小时（约 4 个工作日）

### 9.2 里程碑

- **M1**（2 天）：完成后端 API（T1-T3, T5）
- **M2**（3 天）：完成前端界面（T4, T7）
- **M3**（4 天）：完成告警和测试（T6, T8-T11）

---

## 10. 风险评估

| 风险 | 概率 | 影响 | 缓解措施 |
|------|------|------|----------|
| 性能瓶颈 | 中 | 中 | 1. 数据缓存<br>2. 分页加载<br>3. 性能监控 |
| 实时数据延迟 | 中 | 低 | 1. WebSocket 优化<br>2. 批量推送<br>3. 降级机制 |
| 前端兼容性 | 低 | 低 | 1. 现代浏览器支持<br>2. 优雅降级<br>3. Polyfill |
| 数据存储增长 | 中 | 低 | 1. 数据轮转<br>2. 压缩存储<br>3. 清理策略 |

---

## 11. 成功指标

### 11.1 功能指标

- ✅ 实时监控界面
- ✅ 性能指标图表
- ✅ 告警系统
- ✅ 历史数据分析
- ✅ 自定义仪表板

### 11.2 性能指标

- ✅ UI 响应时间 < 100ms
- ✅ 数据更新延迟 < 1 秒
- ✅ 支持并发用户 > 10
- ✅ 系统可用性 > 99.9%

### 11.3 用户体验指标

- ✅ 可见性提升 400%
- ✅ 问题发现时间减少 80%
- ✅ 用户满意度 > 4.5/5
- ✅ 运维效率提升 200%

---

**文档版本**：1.0  
**创建日期**：2025-12-18  
**最后更新**：2025-12-18  
**状态**：待实施