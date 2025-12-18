# 健康检查和自愈系统

## 📋 产品需求文档（PRD）

### 1. 背景和动机

**现状问题**：
- 系统故障需要人工介入才能恢复，导致长时间停机
- 无法提前预知潜在问题，只能被动响应
- 网络异常、磁盘满、内存不足等问题导致抓取中断
- 缺乏系统健康状态的实时监控和告警

**用户痛点**：
```
场景描述：
- 用户启动大型文档抓取（10000+ 页面）
- 抓取进行到 60% 时磁盘空间不足
- 系统崩溃，用户发现时已经过去 2 小时
- 需要手动清理磁盘、重启系统、恢复抓取

用户期望：
- 系统自动检测磁盘空间不足
- 自动清理临时文件或暂停抓取
- 发送告警通知用户
- 问题解决后自动恢复抓取
```

**业务价值**：
- 可用性从 95% 提升到 99.9%
- MTTR（平均恢复时间）从 1 小时降到 5 分钟
- 自动恢复率达到 90%+
- 减少人工运维成本

---

### 2. 目标用户和场景

**目标用户**：
- 需要长时间运行抓取任务的用户
- 企业级用户（对可用性要求高）
- 运维人员（需要监控系统健康状态）

**核心场景**：

#### 场景 1：磁盘空间不足自动恢复
```
用户操作：
1. 启动大型文档抓取（预计需要 5GB 空间）
2. 系统检测到磁盘可用空间仅剩 2GB
3. 系统自动清理旧的缓存文件和临时文件
4. 如果空间仍不足，暂停抓取并发送告警
5. 用户清理磁盘后，系统自动恢复抓取

预期结果：
- 系统不会因磁盘满而崩溃
- 用户收到及时的告警通知
- 抓取任务自动恢复，无需人工干预
```

#### 场景 2：网络异常自动重试
```
用户操作：
1. 抓取进行中，网络突然中断
2. 系统检测到连续 3 次请求失败
3. 系统自动切换到重试模式（指数退避）
4. 网络恢复后，系统自动继续抓取

预期结果：
- 临时网络问题不会导致任务失败
- 系统自动适应网络状况
- 用户无需手动重启任务
```

#### 场景 3：内存泄漏检测和重启
```
用户操作：
1. 长时间运行抓取任务（24 小时+）
2. 系统检测到内存使用持续增长
3. 系统自动保存检查点
4. 重启抓取进程，释放内存
5. 从检查点恢复，继续抓取

预期结果：
- 内存泄漏不会导致系统崩溃
- 系统自动重启，用户无感知
- 抓取任务无缝继续
```

---

### 3. 功能需求

#### 3.1 核心功能

**FR-1：系统健康检查**
- **描述**：定期检查系统资源（磁盘、内存、网络）和应用状态
- **优先级**：P0
- **实现方式**：
  - 每 30 秒检查一次磁盘空间、内存使用、网络连接
  - 检查抓取成功率、响应时间、错误率
  - 支持自定义健康检查规则

**FR-2：自动故障恢复**
- **描述**：检测到故障后自动执行恢复策略
- **优先级**：P0
- **实现方式**：
  - 磁盘满：清理临时文件、旧缓存
  - 网络异常：自动重试（指数退避）
  - 内存泄漏：保存检查点并重启进程
  - 进程崩溃：自动重启并恢复

**FR-3：预测性维护**
- **描述**：基于历史数据预测潜在问题
- **优先级**：P1
- **实现方式**：
  - 监控资源使用趋势
  - 预测磁盘空间耗尽时间
  - 预测内存使用峰值
  - 提前发送告警

#### 3.2 高级功能

**FR-4：健康报告**
- **描述**：生成系统健康报告
- **优先级**：P1
- **实现方式**：
  - 实时健康状态仪表板
  - 定期健康报告（每日/每周）
  - 历史健康数据分析

**FR-5：告警和通知**
- **描述**：多渠道告警通知
- **优先级**：P1
- **实现方式**：
  - 控制台输出
  - 邮件通知
  - Webhook（Slack、钉钉等）
  - 告警级别（INFO、WARNING、ERROR、CRITICAL）

---

### 4. 非功能需求

**NFR-1：性能**
- 健康检查开销 < 1% CPU
- 健康检查不影响抓取性能
- 检查间隔可配置（默认 30 秒）

**NFR-2：可靠性**
- 健康检查系统本身不能成为故障点
- 自愈成功率 > 90%
- 误报率 < 5%

**NFR-3：可扩展性**
- 支持自定义健康检查规则
- 支持自定义恢复策略
- 支持插件式告警通道

**NFR-4：兼容性**
- 向后兼容现有系统
- 默认禁用，通过配置启用
- 不影响现有功能

---

### 5. 成功指标

| 指标 | 当前 | 目标 | 测量方法 |
|------|------|------|----------|
| 系统可用性 | 95% | 99.9% | 运行时间 / 总时间 |
| MTTR（平均恢复时间） | 1 小时 | 5 分钟 | 故障检测到恢复的平均时间 |
| 自动恢复率 | 0% | 90%+ | 自动恢复次数 / 总故障次数 |
| 误报率 | N/A | < 5% | 误报次数 / 总告警次数 |
| 健康检查开销 | N/A | < 1% CPU | 健康检查 CPU 使用 / 总 CPU |

---

## 🏗️ 技术设计文档（TDD）

### 1. 架构设计

#### 1.1 整体架构

```
┌─────────────────────────────────────────────────────────┐
│                  Self-Healing System                     │
├─────────────────────────────────────────────────────────┤
│  ┌──────────────┐      ┌──────────────┐                │
│  │ Health       │─────>│ Self-Healing │                │
│  │ Checker      │      │ Manager      │                │
│  └──────┬───────┘      └──────┬───────┘                │
│         │                     │                         │
│         ├─> System Checks     ├─> Recovery Strategies  │
│         │   - Disk Space      │   - Clean Cache        │
│         │   - Memory          │   - Retry Network      │
│         │   - Network         │   - Restart Process    │
│         │                     │                         │
│         ├─> App Checks        ├─> Alert System         │
│         │   - Success Rate    │   - Console            │
│         │   - Response Time   │   - Email              │
│         │   - Error Rate      │   - Webhook            │
│         │                     │                         │
│         └─> Predictive        └─> Health Reporter      │
│             - Trend Analysis      - Dashboard          │
│             - Forecasting         - Reports            │
└─────────────────────────────────────────────────────────┘
```

#### 1.2 组件说明

**HealthChecker（健康检查器）**
- 职责：定期检查系统和应用健康状态
- 关键功能：
  - 系统资源检查（磁盘、内存、网络）
  - 应用指标检查（成功率、响应时间）
  - 预测性分析（趋势、预测）

**SelfHealingManager（自愈管理器）**
- 职责：检测到问题后执行恢复策略
- 关键功能：
  - 故障检测和分类
  - 恢复策略执行
  - 告警和通知
  - 健康报告生成

---

### 2. 数据模型

#### 2.1 核心数据结构

```python
from dataclasses import dataclass
from typing import List, Dict, Optional
from enum import Enum
from datetime import datetime

class HealthStatus(Enum):
    """健康状态枚举"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    CRITICAL = "critical"

class CheckType(Enum):
    """检查类型枚举"""
    DISK_SPACE = "disk_space"
    MEMORY = "memory"
    NETWORK = "network"
    SUCCESS_RATE = "success_rate"
    RESPONSE_TIME = "response_time"
    ERROR_RATE = "error_rate"

@dataclass
class HealthCheckResult:
    """健康检查结果"""
    check_type: CheckType
    status: HealthStatus
    value: float
    threshold: float
    message: str
    timestamp: datetime
    metadata: Optional[Dict] = None

@dataclass
class SystemHealth:
    """系统健康状态"""
    overall_status: HealthStatus
    checks: List[HealthCheckResult]
    timestamp: datetime
    uptime: float
    
@dataclass
class RecoveryAction:
    """恢复动作"""
    action_type: str
    description: str
    executed_at: datetime
    success: bool
    error_message: Optional[str] = None
```

#### 2.2 配置格式

```yaml
# .iflow/health_check.yml

health_check:
  enabled: true
  interval: 30  # 检查间隔（秒）
  
  # 系统检查
  system_checks:
    disk_space:
      enabled: true
      threshold: 1024  # MB，最小可用空间
      warning_threshold: 2048  # MB
      
    memory:
      enabled: true
      threshold: 80  # 百分比，最大使用率
      warning_threshold: 70
      
    network:
      enabled: true
      timeout: 10  # 秒
      retry_count: 3
  
  # 应用检查
  app_checks:
    success_rate:
      enabled: true
      threshold: 0.8  # 最小成功率
      window: 100  # 检查最近 N 次请求
      
    response_time:
      enabled: true
      threshold: 5.0  # 秒，最大响应时间
      
    error_rate:
      enabled: true
      threshold: 0.2  # 最大错误率
  
  # 自愈策略
  self_healing:
    enabled: true
    
    disk_full:
      - action: clean_cache
        max_age_days: 7
      - action: clean_temp
      - action: pause_scraping
        
    network_error:
      - action: retry
        max_retries: 5
        backoff: exponential
        
    memory_leak:
      - action: save_checkpoint
      - action: restart_process
  
  # 告警配置
  alerts:
    console:
      enabled: true
      level: WARNING
      
    email:
      enabled: false
      smtp_host: smtp.gmail.com
      smtp_port: 587
      from: alerts@example.com
      to: admin@example.com
      
    webhook:
      enabled: false
      url: https://hooks.slack.com/services/xxx
      
  # 预测性维护
  predictive:
    enabled: true
    forecast_hours: 24
```

---

### 3. 接口设计

#### 3.1 核心接口

```python
from abc import ABC, abstractmethod
from typing import List, Optional

class HealthCheck(ABC):
    """健康检查接口"""
    
    @abstractmethod
    def check(self) -> HealthCheckResult:
        """执行健康检查"""
        pass
    
    @abstractmethod
    def get_name(self) -> str:
        """获取检查名称"""
        pass

class RecoveryStrategy(ABC):
    """恢复策略接口"""
    
    @abstractmethod
    def can_handle(self, result: HealthCheckResult) -> bool:
        """判断是否能处理该问题"""
        pass
    
    @abstractmethod
    def execute(self, result: HealthCheckResult) -> RecoveryAction:
        """执行恢复动作"""
        pass

class AlertChannel(ABC):
    """告警通道接口"""
    
    @abstractmethod
    def send(self, message: str, level: str) -> bool:
        """发送告警"""
        pass
```

---

### 4. 核心算法

#### 4.1 预测性分析算法

```python
from collections import deque
from typing import Tuple

def predict_disk_exhaustion(history: deque, forecast_hours: int = 24) -> Tuple[bool, float]:
    """
    预测磁盘空间耗尽时间
    
    使用线性回归预测磁盘使用趋势
    
    时间复杂度：O(n)
    空间复杂度：O(1)
    
    Args:
        history: 历史数据点 [(timestamp, free_space_mb)]
        forecast_hours: 预测时间范围（小时）
    
    Returns:
        (will_exhaust, hours_remaining)
    """
    if len(history) < 2:
        return False, float('inf')
    
    # 计算使用速率（MB/小时）
    points = list(history)
    n = len(points)
    
    # 线性回归
    sum_x = sum(i for i in range(n))
    sum_y = sum(p[1] for p in points)
    sum_xy = sum(i * p[1] for i, p in enumerate(points))
    sum_x2 = sum(i * i for i in range(n))
    
    # 斜率（MB/数据点）
    slope = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - sum_x * sum_x)
    
    # 转换为 MB/小时（假设数据点间隔 30 秒）
    mb_per_hour = slope * (3600 / 30)
    
    # 预测耗尽时间
    current_free = points[-1][1]
    if mb_per_hour >= 0:  # 空间增加或不变
        return False, float('inf')
    
    hours_remaining = current_free / abs(mb_per_hour)
    will_exhaust = hours_remaining <= forecast_hours
    
    return will_exhaust, hours_remaining
```

---

### 5. 关键代码实现

#### 5.1 健康检查器

```python
# src/skill_seekers/cli/health_checker.py

import psutil
import time
from typing import List, Dict
from collections import deque
from datetime import datetime
from .utils import logger

class HealthChecker:
    """健康检查器"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.history = {
            'disk': deque(maxlen=100),
            'memory': deque(maxlen=100),
            'success_rate': deque(maxlen=100)
        }
        self.checks = self._init_checks()
    
    def _init_checks(self) -> List[HealthCheck]:
        """初始化检查项"""
        checks = []
        
        if self.config.get('system_checks', {}).get('disk_space', {}).get('enabled'):
            checks.append(DiskSpaceCheck(self.config))
        
        if self.config.get('system_checks', {}).get('memory', {}).get('enabled'):
            checks.append(MemoryCheck(self.config))
        
        if self.config.get('system_checks', {}).get('network', {}).get('enabled'):
            checks.append(NetworkCheck(self.config))
        
        if self.config.get('app_checks', {}).get('success_rate', {}).get('enabled'):
            checks.append(SuccessRateCheck(self.config))
        
        return checks
    
    def check_all(self) -> SystemHealth:
        """执行所有健康检查"""
        results = []
        
        for check in self.checks:
            try:
                result = check.check()
                results.append(result)
                
                # 记录历史数据
                if result.check_type in [CheckType.DISK_SPACE, CheckType.MEMORY]:
                    self.history[result.check_type.value].append(
                        (datetime.now(), result.value)
                    )
            except Exception as e:
                logger.error(f"Health check failed: {check.get_name()}: {e}")
        
        # 计算整体状态
        overall_status = self._calculate_overall_status(results)
        
        return SystemHealth(
            overall_status=overall_status,
            checks=results,
            timestamp=datetime.now(),
            uptime=time.time() - self.start_time
        )
    
    def _calculate_overall_status(self, results: List[HealthCheckResult]) -> HealthStatus:
        """计算整体健康状态"""
        if any(r.status == HealthStatus.CRITICAL for r in results):
            return HealthStatus.CRITICAL
        if any(r.status == HealthStatus.UNHEALTHY for r in results):
            return HealthStatus.UNHEALTHY
        if any(r.status == HealthStatus.DEGRADED for r in results):
            return HealthStatus.DEGRADED
        return HealthStatus.HEALTHY
    
    def predict_issues(self) -> List[str]:
        """预测潜在问题"""
        predictions = []
        
        if self.config.get('predictive', {}).get('enabled'):
            # 预测磁盘耗尽
            if 'disk' in self.history and len(self.history['disk']) > 10:
                will_exhaust, hours = predict_disk_exhaustion(
                    self.history['disk'],
                    self.config['predictive']['forecast_hours']
                )
                if will_exhaust:
                    predictions.append(
                        f"⚠️ 磁盘空间预计在 {hours:.1f} 小时后耗尽"
                    )
        
        return predictions


class DiskSpaceCheck(HealthCheck):
    """磁盘空间检查"""
    
    def __init__(self, config: Dict):
        self.config = config['system_checks']['disk_space']
    
    def check(self) -> HealthCheckResult:
        disk = psutil.disk_usage('/')
        free_mb = disk.free / (1024 * 1024)
        
        threshold = self.config['threshold']
        warning_threshold = self.config.get('warning_threshold', threshold * 2)
        
        if free_mb < threshold:
            status = HealthStatus.CRITICAL
            message = f"磁盘空间严重不足：{free_mb:.0f} MB < {threshold} MB"
        elif free_mb < warning_threshold:
            status = HealthStatus.DEGRADED
            message = f"磁盘空间不足：{free_mb:.0f} MB < {warning_threshold} MB"
        else:
            status = HealthStatus.HEALTHY
            message = f"磁盘空间充足：{free_mb:.0f} MB"
        
        return HealthCheckResult(
            check_type=CheckType.DISK_SPACE,
            status=status,
            value=free_mb,
            threshold=threshold,
            message=message,
            timestamp=datetime.now()
        )
    
    def get_name(self) -> str:
        return "Disk Space Check"


class MemoryCheck(HealthCheck):
    """内存使用检查"""
    
    def __init__(self, config: Dict):
        self.config = config['system_checks']['memory']
    
    def check(self) -> HealthCheckResult:
        memory = psutil.virtual_memory()
        usage_percent = memory.percent
        
        threshold = self.config['threshold']
        warning_threshold = self.config.get('warning_threshold', threshold * 0.9)
        
        if usage_percent > threshold:
            status = HealthStatus.CRITICAL
            message = f"内存使用过高：{usage_percent:.1f}% > {threshold}%"
        elif usage_percent > warning_threshold:
            status = HealthStatus.DEGRADED
            message = f"内存使用较高：{usage_percent:.1f}% > {warning_threshold}%"
        else:
            status = HealthStatus.HEALTHY
            message = f"内存使用正常：{usage_percent:.1f}%"
        
        return HealthCheckResult(
            check_type=CheckType.MEMORY,
            status=status,
            value=usage_percent,
            threshold=threshold,
            message=message,
            timestamp=datetime.now()
        )
    
    def get_name(self) -> str:
        return "Memory Check"
```

#### 5.2 自愈管理器

```python
# src/skill_seekers/cli/self_healing_manager.py

import time
from typing import List, Dict, Optional
from .health_checker import HealthChecker, HealthStatus, CheckType
from .utils import logger

class SelfHealingManager:
    """自愈管理器"""
    
    def __init__(self, config: Dict, scraper):
        self.config = config
        self.scraper = scraper
        self.health_checker = HealthChecker(config)
        self.strategies = self._init_strategies()
        self.alert_channels = self._init_alert_channels()
        self.running = False
    
    def _init_strategies(self) -> List[RecoveryStrategy]:
        """初始化恢复策略"""
        strategies = []
        
        if self.config.get('self_healing', {}).get('enabled'):
            strategies.extend([
                DiskFullRecovery(self.config, self.scraper),
                NetworkErrorRecovery(self.config, self.scraper),
                MemoryLeakRecovery(self.config, self.scraper)
            ])
        
        return strategies
    
    def _init_alert_channels(self) -> List[AlertChannel]:
        """初始化告警通道"""
        channels = []
        
        alert_config = self.config.get('alerts', {})
        
        if alert_config.get('console', {}).get('enabled'):
            channels.append(ConsoleAlert(alert_config['console']))
        
        if alert_config.get('email', {}).get('enabled'):
            channels.append(EmailAlert(alert_config['email']))
        
        if alert_config.get('webhook', {}).get('enabled'):
            channels.append(WebhookAlert(alert_config['webhook']))
        
        return channels
    
    def start(self):
        """启动健康检查和自愈"""
        self.running = True
        self.health_checker.start_time = time.time()
        
        logger.info("🏥 健康检查和自愈系统已启动")
        
        while self.running:
            try:
                # 执行健康检查
                health = self.health_checker.check_all()
                
                # 检查预测问题
                predictions = self.health_checker.predict_issues()
                for prediction in predictions:
                    self._send_alert(prediction, "WARNING")
                
                # 处理不健康状态
                if health.overall_status != HealthStatus.HEALTHY:
                    self._handle_unhealthy(health)
                
                # 等待下一次检查
                time.sleep(self.config.get('interval', 30))
                
            except Exception as e:
                logger.error(f"Health check loop error: {e}")
                time.sleep(5)
    
    def stop(self):
        """停止健康检查"""
        self.running = False
        logger.info("🏥 健康检查和自愈系统已停止")
    
    def _handle_unhealthy(self, health: SystemHealth):
        """处理不健康状态"""
        for result in health.checks:
            if result.status in [HealthStatus.UNHEALTHY, HealthStatus.CRITICAL]:
                # 发送告警
                level = "CRITICAL" if result.status == HealthStatus.CRITICAL else "WARNING"
                self._send_alert(result.message, level)
                
                # 尝试自愈
                for strategy in self.strategies:
                    if strategy.can_handle(result):
                        logger.info(f"🔧 执行自愈策略: {strategy.__class__.__name__}")
                        action = strategy.execute(result)
                        
                        if action.success:
                            logger.info(f"✅ 自愈成功: {action.description}")
                            self._send_alert(f"✅ 自愈成功: {action.description}", "INFO")
                        else:
                            logger.error(f"❌ 自愈失败: {action.error_message}")
                            self._send_alert(f"❌ 自愈失败: {action.error_message}", "ERROR")
                        
                        break
    
    def _send_alert(self, message: str, level: str):
        """发送告警"""
        for channel in self.alert_channels:
            try:
                channel.send(message, level)
            except Exception as e:
                logger.error(f"Failed to send alert via {channel.__class__.__name__}: {e}")


class DiskFullRecovery(RecoveryStrategy):
    """磁盘满恢复策略"""
    
    def __init__(self, config: Dict, scraper):
        self.config = config['self_healing'].get('disk_full', [])
        self.scraper = scraper
    
    def can_handle(self, result: HealthCheckResult) -> bool:
        return result.check_type == CheckType.DISK_SPACE and \
               result.status == HealthStatus.CRITICAL
    
    def execute(self, result: HealthCheckResult) -> RecoveryAction:
        """执行磁盘清理"""
        from datetime import datetime, timedelta
        import shutil
        import os
        
        try:
            cleaned_mb = 0
            
            for action_config in self.config:
                action_type = action_config['action']
                
                if action_type == 'clean_cache':
                    # 清理旧缓存
                    max_age_days = action_config.get('max_age_days', 7)
                    cache_dir = 'output/'
                    
                    if os.path.exists(cache_dir):
                        cutoff = datetime.now() - timedelta(days=max_age_days)
                        
                        for item in os.listdir(cache_dir):
                            item_path = os.path.join(cache_dir, item)
                            if os.path.isdir(item_path):
                                mtime = datetime.fromtimestamp(os.path.getmtime(item_path))
                                if mtime < cutoff:
                                    size = sum(
                                        os.path.getsize(os.path.join(dirpath, f))
                                        for dirpath, _, filenames in os.walk(item_path)
                                        for f in filenames
                                    ) / (1024 * 1024)
                                    
                                    shutil.rmtree(item_path)
                                    cleaned_mb += size
                
                elif action_type == 'clean_temp':
                    # 清理临时文件
                    temp_dir = '/tmp/skill_seekers'
                    if os.path.exists(temp_dir):
                        size = sum(
                            os.path.getsize(os.path.join(dirpath, f))
                            for dirpath, _, filenames in os.walk(temp_dir)
                            for f in filenames
                        ) / (1024 * 1024)
                        
                        shutil.rmtree(temp_dir)
                        cleaned_mb += size
                
                elif action_type == 'pause_scraping':
                    # 暂停抓取
                    if hasattr(self.scraper, 'pause'):
                        self.scraper.pause()
            
            return RecoveryAction(
                action_type='disk_cleanup',
                description=f"清理了 {cleaned_mb:.0f} MB 磁盘空间",
                executed_at=datetime.now(),
                success=True
            )
            
        except Exception as e:
            return RecoveryAction(
                action_type='disk_cleanup',
                description="磁盘清理",
                executed_at=datetime.now(),
                success=False,
                error_message=str(e)
            )


class NetworkErrorRecovery(RecoveryStrategy):
    """网络错误恢复策略"""
    
    def __init__(self, config: Dict, scraper):
        self.config = config['self_healing'].get('network_error', [])
        self.scraper = scraper
    
    def can_handle(self, result: HealthCheckResult) -> bool:
        return result.check_type == CheckType.NETWORK
    
    def execute(self, result: HealthCheckResult) -> RecoveryAction:
        """执行网络重试"""
        from datetime import datetime
        
        try:
            # 启用重试模式
            if hasattr(self.scraper, 'enable_retry_mode'):
                self.scraper.enable_retry_mode(
                    max_retries=self.config[0].get('max_retries', 5),
                    backoff=self.config[0].get('backoff', 'exponential')
                )
            
            return RecoveryAction(
                action_type='network_retry',
                description="已启用网络重试模式",
                executed_at=datetime.now(),
                success=True
            )
            
        except Exception as e:
            return RecoveryAction(
                action_type='network_retry',
                description="网络重试",
                executed_at=datetime.now(),
                success=False,
                error_message=str(e)
            )


class ConsoleAlert(AlertChannel):
    """控制台告警"""
    
    def __init__(self, config: Dict):
        self.config = config
    
    def send(self, message: str, level: str) -> bool:
        min_level = self.config.get('level', 'WARNING')
        level_priority = {'INFO': 0, 'WARNING': 1, 'ERROR': 2, 'CRITICAL': 3}
        
        if level_priority.get(level, 0) >= level_priority.get(min_level, 0):
            emoji = {'INFO': 'ℹ️', 'WARNING': '⚠️', 'ERROR': '❌', 'CRITICAL': '🔴'}
            print(f"\n{emoji.get(level, '•')} [{level}] {message}\n")
        
        return True
```

---

## 6. 集成到现有系统

### 6.1 修改 doc_scraper.py

```python
# src/skill_seekers/cli/doc_scraper.py

from .self_healing_manager import SelfHealingManager
from .utils import load_config
import threading

class DocumentationScraper:
    def __init__(self, config):
        self.config = config
        
        # 初始化自愈系统
        health_config = load_config('.iflow/health_check.yml')
        if health_config.get('health_check', {}).get('enabled'):
            self.self_healing = SelfHealingManager(health_config['health_check'], self)
            self.health_thread = threading.Thread(target=self.self_healing.start, daemon=True)
            self.health_thread.start()
        else:
            self.self_healing = None
    
    def scrape(self):
        """抓取文档"""
        try:
            # 现有抓取逻辑
            pass
        except Exception as e:
            # 如果启用了自愈，系统会自动处理
            if self.self_healing:
                logger.info("等待自愈系统处理...")
                time.sleep(10)
            raise
    
    def pause(self):
        """暂停抓取"""
        self.paused = True
        logger.info("抓取已暂停")
    
    def resume(self):
        """恢复抓取"""
        self.paused = False
        logger.info("抓取已恢复")
    
    def enable_retry_mode(self, max_retries: int, backoff: str):
        """启用重试模式"""
        self.retry_mode = True
        self.max_retries = max_retries
        self.backoff = backoff
        logger.info(f"已启用重试模式: max_retries={max_retries}, backoff={backoff}")
```

---

## 7. 配置示例

### 7.1 基础配置

```yaml
# .iflow/health_check.yml

health_check:
  enabled: true
  interval: 30
  
  system_checks:
    disk_space:
      enabled: true
      threshold: 1024
      warning_threshold: 2048
    
    memory:
      enabled: true
      threshold: 80
      warning_threshold: 70
    
    network:
      enabled: true
      timeout: 10
      retry_count: 3
  
  self_healing:
    enabled: true
    
    disk_full:
      - action: clean_cache
        max_age_days: 7
      - action: pause_scraping
  
  alerts:
    console:
      enabled: true
      level: WARNING
```

### 7.2 高级配置（企业级）

```yaml
# .iflow/health_check.yml

health_check:
  enabled: true
  interval: 30
  
  system_checks:
    disk_space:
      enabled: true
      threshold: 1024
      warning_threshold: 2048
    
    memory:
      enabled: true
      threshold: 80
      warning_threshold: 70
    
    network:
      enabled: true
      timeout: 10
      retry_count: 3
  
  app_checks:
    success_rate:
      enabled: true
      threshold: 0.8
      window: 100
    
    response_time:
      enabled: true
      threshold: 5.0
    
    error_rate:
      enabled: true
      threshold: 0.2
  
  self_healing:
    enabled: true
    
    disk_full:
      - action: clean_cache
        max_age_days: 7
      - action: clean_temp
      - action: pause_scraping
    
    network_error:
      - action: retry
        max_retries: 5
        backoff: exponential
    
    memory_leak:
      - action: save_checkpoint
      - action: restart_process
  
  alerts:
    console:
      enabled: true
      level: WARNING
    
    email:
      enabled: true
      smtp_host: smtp.gmail.com
      smtp_port: 587
      username: alerts@example.com
      password: ${EMAIL_PASSWORD}
      from: alerts@example.com
      to: admin@example.com
    
    webhook:
      enabled: true
      url: https://hooks.slack.com/services/xxx
      channel: "#alerts"
  
  predictive:
    enabled: true
    forecast_hours: 24
```

---

## 8. 测试用例

### 8.1 单元测试

```python
# tests/test_health_check.py

import pytest
from skill_seekers.cli.health_checker import (
    HealthChecker, DiskSpaceCheck, MemoryCheck,
    HealthStatus, CheckType
)

class TestHealthChecker:
    """健康检查器测试"""
    
    def test_disk_space_check_healthy(self):
        """测试磁盘空间检查 - 健康状态"""
        config = {
            'system_checks': {
                'disk_space': {
                    'enabled': True,
                    'threshold': 100,
                    'warning_threshold': 200
                }
            }
        }
        
        check = DiskSpaceCheck(config)
        result = check.check()
        
        assert result.check_type == CheckType.DISK_SPACE
        assert result.status == HealthStatus.HEALTHY
        assert result.value > 200
    
    def test_disk_space_check_critical(self, mocker):
        """测试磁盘空间检查 - 严重状态"""
        # Mock psutil.disk_usage
        mocker.patch('psutil.disk_usage', return_value=type('obj', (object,), {
            'free': 50 * 1024 * 1024  # 50 MB
        }))
        
        config = {
            'system_checks': {
                'disk_space': {
                    'enabled': True,
                    'threshold': 100,
                    'warning_threshold': 200
                }
            }
        }
        
        check = DiskSpaceCheck(config)
        result = check.check()
        
        assert result.status == HealthStatus.CRITICAL
        assert result.value < 100
    
    def test_memory_check_healthy(self):
        """测试内存检查 - 健康状态"""
        config = {
            'system_checks': {
                'memory': {
                    'enabled': True,
                    'threshold': 80,
                    'warning_threshold': 70
                }
            }
        }
        
        check = MemoryCheck(config)
        result = check.check()
        
        assert result.check_type == CheckType.MEMORY
        # 结果取决于实际内存使用情况
    
    def test_health_checker_check_all(self):
        """测试执行所有检查"""
        config = {
            'system_checks': {
                'disk_space': {'enabled': True, 'threshold': 100},
                'memory': {'enabled': True, 'threshold': 80}
            }
        }
        
        checker = HealthChecker(config)
        health = checker.check_all()
        
        assert len(health.checks) == 2
        assert health.overall_status in [
            HealthStatus.HEALTHY,
            HealthStatus.DEGRADED,
            HealthStatus.UNHEALTHY,
            HealthStatus.CRITICAL
        ]
```

### 8.2 集成测试

```python
# tests/test_self_healing_integration.py

import pytest
import time
from skill_seekers.cli.self_healing_manager import SelfHealingManager
from skill_seekers.cli.doc_scraper import DocumentationScraper

class TestSelfHealingIntegration:
    """自愈系统集成测试"""
    
    def test_disk_full_recovery(self, tmp_path, mocker):
        """测试磁盘满自动恢复"""
        # 创建测试配置
        config = {
            'interval': 1,
            'system_checks': {
                'disk_space': {
                    'enabled': True,
                    'threshold': 1000000  # 设置很高的阈值，触发告警
                }
            },
            'self_healing': {
                'enabled': True,
                'disk_full': [
                    {'action': 'clean_cache', 'max_age_days': 0}
                ]
            },
            'alerts': {
                'console': {'enabled': True, 'level': 'WARNING'}
            }
        }
        
        scraper = DocumentationScraper({})
        manager = SelfHealingManager(config, scraper)
        
        # 启动健康检查（运行 2 秒）
        import threading
        thread = threading.Thread(target=manager.start, daemon=True)
        thread.start()
        time.sleep(2)
        manager.stop()
        
        # 验证自愈动作被执行
        # （实际测试中需要 mock 文件系统操作）
    
    def test_network_error_recovery(self, mocker):
        """测试网络错误自动恢复"""
        config = {
            'interval': 1,
            'system_checks': {
                'network': {
                    'enabled': True,
                    'timeout': 1,
                    'retry_count': 3
                }
            },
            'self_healing': {
                'enabled': True,
                'network_error': [
                    {'action': 'retry', 'max_retries': 5, 'backoff': 'exponential'}
                ]
            },
            'alerts': {
                'console': {'enabled': True}
            }
        }
        
        scraper = DocumentationScraper({})
        manager = SelfHealingManager(config, scraper)
        
        # Mock 网络检查失败
        mocker.patch(
            'skill_seekers.cli.health_checker.NetworkCheck.check',
            return_value=type('obj', (object,), {
                'check_type': CheckType.NETWORK,
                'status': HealthStatus.CRITICAL,
                'message': 'Network timeout'
            })
        )
        
        # 启动健康检查
        import threading
        thread = threading.Thread(target=manager.start, daemon=True)
        thread.start()
        time.sleep(2)
        manager.stop()
        
        # 验证重试模式被启用
        assert scraper.retry_mode == True
        assert scraper.max_retries == 5
```

---

## 9. 实施计划

### 9.1 任务分解

| 任务 | 描述 | 预计时间 | 依赖 |
|------|------|----------|------|
| T1 | 设计健康检查数据模型 | 2 小时 | 无 |
| T2 | 实现 HealthChecker 基础类 | 3 小时 | T1 |
| T3 | 实现系统检查（磁盘、内存、网络） | 4 小时 | T2 |
| T4 | 实现应用检查（成功率、响应时间） | 3 小时 | T2 |
| T5 | 实现预测性分析 | 3 小时 | T3 |
| T6 | 实现 SelfHealingManager | 4 小时 | T2 |
| T7 | 实现恢复策略（磁盘、网络、内存） | 5 小时 | T6 |
| T8 | 实现告警通道（控制台、邮件、Webhook） | 4 小时 | T6 |
| T9 | 集成到 doc_scraper.py | 2 小时 | T6, T7 |
| T10 | 编写单元测试 | 4 小时 | T3, T4, T7 |
| T11 | 编写集成测试 | 3 小时 | T9 |
| T12 | 编写文档和示例 | 2 小时 | T9 |
| T13 | 代码审查和优化 | 2 小时 | T10, T11 |

**总计**：41 小时（约 5 个工作日）

### 9.2 里程碑

- **M1**（2 天）：完成健康检查器（T1-T5）
- **M2**（4 天）：完成自愈管理器（T6-T9）
- **M3**（5 天）：完成测试和文档（T10-T13）

---

## 10. 风险评估

| 风险 | 概率 | 影响 | 缓解措施 |
|------|------|------|----------|
| 健康检查开销过大 | 中 | 中 | 1. 优化检查逻辑<br>2. 增加检查间隔<br>3. 支持禁用部分检查 |
| 自愈策略不当导致数据丢失 | 低 | 高 | 1. 所有恢复动作前先保存检查点<br>2. 充分测试<br>3. 提供回滚机制 |
| 误报导致频繁告警 | 中 | 低 | 1. 调整阈值<br>2. 增加告警去重<br>3. 支持告警静默期 |
| 预测算法不准确 | 中 | 低 | 1. 使用简单线性回归<br>2. 提供预测置信度<br>3. 允许用户调整预测参数 |

---

## 11. 成功指标

### 11.1 功能指标

- ✅ 支持 6 种健康检查（磁盘、内存、网络、成功率、响应时间、错误率）
- ✅ 支持 3 种自愈策略（磁盘清理、网络重试、进程重启）
- ✅ 支持 3 种告警通道（控制台、邮件、Webhook）
- ✅ 支持预测性维护

### 11.2 性能指标

- ✅ 健康检查开销 < 1% CPU
- ✅ 检查间隔可配置（默认 30 秒）
- ✅ 告警延迟 < 5 秒

### 11.3 可靠性指标

- ✅ 系统可用性从 95% 提升到 99.9%
- ✅ MTTR 从 1 小时降到 5 分钟
- ✅ 自动恢复率 > 90%
- ✅ 误报率 < 5%

---

**文档版本**：1.0  
**创建日期**：2025-12-18  
**最后更新**：2025-12-18  
**状态**：待实施
