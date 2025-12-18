# 分布式抓取架构

## 📋 产品需求文档（PRD）

### 1. 背景和动机

**现状问题**：
- 单机抓取速度受限（最快 ~55 页/秒）
- 大型文档需要 30-45 分钟
- CPU 和网络资源利用率低（单线程瓶颈）
- 无法水平扩展

**性能瓶颈分析**：
```
当前架构（单机异步）：
- 网络 I/O：60% 时间等待响应
- CPU 处理：30% 时间解析内容
- 磁盘 I/O：10% 时间写入文件

单机资源利用率：
- CPU：30-40%（单核）
- 网络：20-30%（受限于串行）
- 内存：40 MB（优化后）

问题：其他 CPU 核心和网络带宽闲置
```

**业务价值**：
- **速度提升**：5-10 倍（从 30 分钟到 3-5 分钟）
- **成本降低**：更高的资源利用率
- **用户体验**：大幅减少等待时间
- **竞争优势**：业界领先的抓取速度

---

### 2. 目标用户和场景

**目标用户**：
- 需要抓取大型文档的用户（>5000 页）
- 企业用户（多团队并发使用）
- 开发者（频繁测试和迭代）
- CI/CD 流水线集成

**核心场景**：

#### 场景 1：大型文档快速抓取
```
用户需求：
- 抓取 Godot 文档（40,000 页）
- 要求：30 分钟内完成

当前方案：
- 单机异步：~45 分钟
- 结果：不满足需求

分布式方案：
- 5 个工作节点并行
- 每个节点处理 8,000 页
- 总时间：~8 分钟
- 结果：✅ 满足需求，速度提升 5.6 倍
```

#### 场景 2：多项目并发抓取
```
企业场景：
- 团队 A 抓取 React 文档
- 团队 B 抓取 Django 文档
- 团队 C 抓取 Vue 文档
- 要求：同时进行，互不影响

当前方案：
- 串行执行，总时间 60 分钟
- 团队需要排队等待

分布式方案：
- 动态分配资源
- 并行执行 3 个项目
- 总时间：~20 分钟
- 结果：✅ 效率提升 3 倍
```

#### 场景 3：弹性扩缩容
```
动态负载场景：
- 白天：10 个并发抓取任务
- 夜间：2 个并发抓取任务

当前方案：
- 固定资源，白天不足，夜间浪费

分布式方案：
- 自动扩容：白天启动 10 个节点
- 自动缩容：夜间保留 2 个节点
- 结果：✅ 资源利用率提升 80%
```

---

### 3. 功能需求

#### 3.1 核心功能

**FR-1：任务分发**
- **描述**：将抓取任务分发到多个工作节点
- **策略**：
  - 均匀分配（默认）
  - 权重分配（根据节点性能）
  - 动态分配（根据实时负载）
- **实现**：
  ```python
  coordinator.distribute_tasks(
      tasks=url_list,
      strategy='dynamic',
      workers=5
  )
  ```

**FR-2：负载均衡**
- **描述**：动态调整任务分配，避免节点过载
- **指标**：
  - CPU 使用率
  - 内存使用率
  - 网络延迟
  - 任务完成速度
- **算法**：加权轮询 + 动态调整

**FR-3：故障转移**
- **描述**：工作节点故障时自动转移任务
- **检测**：心跳机制（每 30 秒）
- **恢复**：
  - 重新分配未完成任务
  - 标记失败任务
  - 通知管理员

**FR-4：结果聚合**
- **描述**：收集所有节点的结果并合并
- **策略**：
  - 实时聚合（流式）
  - 批量聚合（定期）
  - 最终聚合（完成时）

**FR-5：进度监控**
- **描述**：实时监控所有节点的进度
- **信息**：
  ```
  📊 分布式抓取进度
  
  节点 1: ████████░░ 80% (8,000/10,000)
  节点 2: ██████░░░░ 60% (6,000/10,000)
  节点 3: ██████████ 100% (10,000/10,000) ✓
  节点 4: ████░░░░░░ 40% (4,000/10,000)
  节点 5: ██████░░░░ 60% (6,000/10,000)
  
  总进度: ██████░░░░ 68% (34,000/50,000)
  预计完成: 5 分钟
  ```

#### 3.2 高级功能

**FR-6：自动扩缩容**
- **描述**：根据负载自动增减工作节点
- **触发条件**：
  - 队列积压 > 1000 → 扩容
  - 队列积压 < 100 → 缩容
  - CPU 使用率 > 80% → 扩容
  - CPU 使用率 < 20% → 缩容

**FR-7：优先级队列**
- **描述**：支持任务优先级
- **级别**：
  - 高优先级：交互式任务
  - 中优先级：定时任务
  - 低优先级：批量任务

**FR-8：资源配额**
- **描述**：限制每个租户的资源使用
- **配额**：
  - 最大并发任务数
  - 最大工作节点数
  - 最大网络带宽

---

### 4. 非功能需求

**NFR-1：性能**
- 抓取速度提升 5-10 倍
- 资源利用率 > 80%
- 任务分发延迟 < 100ms

**NFR-2：可靠性**
- 节点故障自动恢复
- 数据零丢失
- 可用性 > 99.9%

**NFR-3：可扩展性**
- 支持 100+ 工作节点
- 支持 10,000+ 并发任务
- 支持 1M+ 页面抓取

**NFR-4：兼容性**
- 向后兼容单机模式
- 支持混合模式（单机 + 分布式）
- 跨平台（Docker/K8s）

---

## 🏗️ 技术设计文档（TDD）

### 1. 架构设计

#### 1.1 整体架构

```
┌─────────────────────────────────────────────────────────┐
│                   Client (CLI/MCP)                       │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│                  Coordinator                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐ │
│  │ Task Queue   │  │Load Balancer │  │Health Check  │ │
│  └──────────────┘  └──────────────┘  └──────────────┘ │
└────────┬────────────────┬────────────────┬─────────────┘
         │                │                │
         ▼                ▼                ▼
┌────────────────┐ ┌────────────────┐ ┌────────────────┐
│   Worker 1     │ │   Worker 2     │ │   Worker N     │
│ ┌────────────┐ │ │ ┌────────────┐ │ │ ┌────────────┐ │
│ │  Scraper   │ │ │ │  Scraper   │ │ │ │  Scraper   │ │
│ └────────────┘ │ │ └────────────┘ │ │ └────────────┘ │
└────────┬───────┘ └────────┬───────┘ └────────┬───────┘
         │                  │                  │
         └──────────────────┴──────────────────┘
                            │
                            ▼
                   ┌────────────────┐
                   │  Result Store  │
                   │  (Redis/S3)    │
                   └────────────────┘
```

#### 1.2 组件职责

**Coordinator（协调器）**
- 任务分发和调度
- 负载均衡
- 健康检查
- 结果聚合

**Worker（工作节点）**
- 执行抓取任务
- 上报进度
- 处理错误

**Task Queue（任务队列）**
- 存储待处理任务
- 支持优先级
- 持久化（Redis）

**Result Store（结果存储）**
- 存储抓取结果
- 支持分布式访问
- 高可用

---

### 2. 数据模型

#### 2.1 任务模型

```python
from dataclasses import dataclass
from typing import Optional, Dict
from enum import Enum
from datetime import datetime

class TaskStatus(Enum):
    """任务状态"""
    PENDING = "pending"
    ASSIGNED = "assigned"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    RETRY = "retry"

class TaskPriority(Enum):
    """任务优先级"""
    HIGH = 3
    MEDIUM = 2
    LOW = 1

@dataclass
class ScrapingTask:
    """抓取任务"""
    
    # 标识
    task_id: str                     # 唯一 ID
    job_id: str                      # 所属作业 ID
    
    # 任务信息
    url: str                         # 目标 URL
    config: Dict                     # 配置信息
    priority: TaskPriority           # 优先级
    
    # 状态
    status: TaskStatus               # 当前状态
    retry_count: int                 # 重试次数
    max_retries: int                 # 最大重试次数
    
    # 分配信息
    worker_id: Optional[str]         # 分配的工作节点
    assigned_at: Optional[datetime]  # 分配时间
    started_at: Optional[datetime]   # 开始时间
    completed_at: Optional[datetime] # 完成时间
    
    # 结果
    result: Optional[Dict]           # 抓取结果
    error: Optional[str]             # 错误信息
    
    # 元数据
    metadata: Dict                   # 自定义元数据

@dataclass
class WorkerNode:
    """工作节点"""
    
    # 标识
    worker_id: str                   # 节点 ID
    hostname: str                    # 主机名
    
    # 状态
    status: str                      # online, offline, busy
    last_heartbeat: datetime         # 最后心跳时间
    
    # 容量
    max_concurrent_tasks: int        # 最大并发任务数
    current_tasks: int               # 当前任务数
    
    # 性能指标
    cpu_usage: float                 # CPU 使用率
    memory_usage: float              # 内存使用率
    network_latency: float           # 网络延迟（ms）
    
    # 统计
    total_tasks: int                 # 总任务数
    completed_tasks: int             # 完成任务数
    failed_tasks: int                # 失败任务数
    avg_task_duration: float         # 平均任务时长
    
    # 元数据
    metadata: Dict

@dataclass
class DistributedJob:
    """分布式作业"""
    
    # 标识
    job_id: str                      # 作业 ID
    name: str                        # 作业名称
    
    # 配置
    config_path: str                 # 配置文件
    total_tasks: int                 # 总任务数
    
    # 状态
    status: str                      # pending, running, completed, failed
    created_at: datetime             # 创建时间
    started_at: Optional[datetime]   # 开始时间
    completed_at: Optional[datetime] # 完成时间
    
    # 进度
    pending_tasks: int               # 待处理
    running_tasks: int               # 执行中
    completed_tasks: int             # 已完成
    failed_tasks: int                # 失败
    
    # 工作节点
    workers: List[str]               # 参与的工作节点
    
    # 结果
    output_dir: str                  # 输出目录
    result_summary: Optional[Dict]   # 结果摘要
```

---

### 3. 核心接口

#### 3.1 Coordinator 接口

```python
from abc import ABC, abstractmethod
from typing import List, Optional, Callable

class DistributedCoordinator(ABC):
    """分布式协调器接口"""
    
    @abstractmethod
    def create_job(
        self,
        name: str,
        config_path: str,
        tasks: List[str]
    ) -> DistributedJob:
        """创建分布式作业"""
        pass
    
    @abstractmethod
    def submit_tasks(
        self,
        job_id: str,
        tasks: List[ScrapingTask]
    ) -> bool:
        """提交任务到队列"""
        pass
    
    @abstractmethod
    def assign_task(
        self,
        worker_id: str
    ) -> Optional[ScrapingTask]:
        """分配任务给工作节点"""
        pass
    
    @abstractmethod
    def report_progress(
        self,
        task_id: str,
        progress: Dict
    ) -> bool:
        """上报任务进度"""
        pass
    
    @abstractmethod
    def complete_task(
        self,
        task_id: str,
        result: Dict
    ) -> bool:
        """标记任务完成"""
        pass
    
    @abstractmethod
    def fail_task(
        self,
        task_id: str,
        error: str,
        retry: bool = True
    ) -> bool:
        """标记任务失败"""
        pass
    
    @abstractmethod
    def get_job_status(
        self,
        job_id: str
    ) -> Optional[DistributedJob]:
        """获取作业状态"""
        pass
    
    @abstractmethod
    def scale_workers(
        self,
        target_count: int
    ) -> bool:
        """扩缩容工作节点"""
        pass
```

#### 3.2 Worker 接口

```python
class DistributedWorker(ABC):
    """分布式工作节点接口"""
    
    @abstractmethod
    def start(self) -> bool:
        """启动工作节点"""
        pass
    
    @abstractmethod
    def stop(self) -> bool:
        """停止工作节点"""
        pass
    
    @abstractmethod
    def fetch_task(self) -> Optional[ScrapingTask]:
        """从协调器获取任务"""
        pass
    
    @abstractmethod
    def execute_task(self, task: ScrapingTask) -> Dict:
        """执行任务"""
        pass
    
    @abstractmethod
    def report_heartbeat(self) -> bool:
        """上报心跳"""
        pass
    
    @abstractmethod
    def get_status(self) -> WorkerNode:
        """获取节点状态"""
        pass
```

---

### 4. 核心算法

#### 4.1 动态负载均衡算法

```python
class DynamicLoadBalancer:
    """动态负载均衡器"""
    
    def __init__(self):
        self.workers: Dict[str, WorkerNode] = {}
        self.task_queue: List[ScrapingTask] = []
    
    def select_worker(self, task: ScrapingTask) -> Optional[str]:
        """
        选择最优工作节点
        
        算法：加权评分
        - CPU 权重：0.3
        - 内存权重：0.2
        - 网络权重：0.2
        - 负载权重：0.3
        
        时间复杂度：O(n)，n 为工作节点数
        """
        available_workers = [
            w for w in self.workers.values()
            if w.status == 'online' and w.current_tasks < w.max_concurrent_tasks
        ]
        
        if not available_workers:
            return None
        
        # 计算每个节点的得分
        scores = []
        for worker in available_workers:
            score = self._calculate_score(worker, task)
            scores.append((score, worker.worker_id))
        
        # 选择得分最高的节点
        scores.sort(reverse=True)
        return scores[0][1]
    
    def _calculate_score(self, worker: WorkerNode, task: ScrapingTask) -> float:
        """
        计算工作节点得分
        
        得分 = (1 - CPU使用率) * 0.3
             + (1 - 内存使用率) * 0.2
             + (1 - 网络延迟/1000) * 0.2
             + (1 - 当前负载/最大负载) * 0.3
        """
        cpu_score = (1 - worker.cpu_usage) * 0.3
        memory_score = (1 - worker.memory_usage) * 0.2
        network_score = (1 - min(worker.network_latency / 1000, 1.0)) * 0.2
        load_score = (1 - worker.current_tasks / worker.max_concurrent_tasks) * 0.3
        
        total_score = cpu_score + memory_score + network_score + load_score
        
        # 根据任务优先级调整
        if task.priority == TaskPriority.HIGH:
            total_score *= 1.2
        
        return total_score
```

#### 4.2 故障检测和恢复算法

```python
class FailureDetector:
    """故障检测器"""
    
    def __init__(self, heartbeat_interval: int = 30):
        self.heartbeat_interval = heartbeat_interval
        self.workers: Dict[str, WorkerNode] = {}
        self.failed_workers: List[str] = []
    
    def check_health(self) -> List[str]:
        """
        检查所有节点健康状态
        
        检测规则：
        1. 心跳超时（60 秒）→ 标记为离线
        2. 连续 3 次失败 → 标记为故障
        3. CPU 使用率 > 95% → 标记为过载
        
        返回：故障节点列表
        """
        failed = []
        now = datetime.now()
        
        for worker_id, worker in self.workers.items():
            # 检查心跳超时
            if (now - worker.last_heartbeat).seconds > 60:
                failed.append(worker_id)
                worker.status = 'offline'
                continue
            
            # 检查失败率
            if worker.total_tasks > 0:
                failure_rate = worker.failed_tasks / worker.total_tasks
                if failure_rate > 0.3:  # 30% 失败率
                    failed.append(worker_id)
                    worker.status = 'unhealthy'
                    continue
            
            # 检查资源使用
            if worker.cpu_usage > 0.95 or worker.memory_usage > 0.95:
                worker.status = 'overloaded'
                # 不标记为失败，但降低优先级
        
        return failed
    
    def recover_tasks(self, failed_worker_id: str) -> List[ScrapingTask]:
        """
        恢复故障节点的任务
        
        策略：
        1. 获取节点的所有运行中任务
        2. 标记任务为待重试
        3. 重新加入任务队列
        
        返回：需要重新分配的任务列表
        """
        # 查找该节点的所有任务
        tasks_to_recover = self._find_tasks_by_worker(failed_worker_id)
        
        # 重置任务状态
        for task in tasks_to_recover:
            task.status = TaskStatus.RETRY
            task.worker_id = None
            task.retry_count += 1
            
            # 如果超过最大重试次数，标记为失败
            if task.retry_count > task.max_retries:
                task.status = TaskStatus.FAILED
        
        # 返回可重试的任务
        return [t for t in tasks_to_recover if t.status == TaskStatus.RETRY]
```

#### 4.3 结果聚合算法

```python
class ResultAggregator:
    """结果聚合器"""
    
    def __init__(self):
        self.partial_results: Dict[str, List[Dict]] = {}
    
    def add_result(self, job_id: str, task_id: str, result: Dict) -> None:
        """
        添加部分结果
        
        策略：流式聚合，边收集边处理
        """
        if job_id not in self.partial_results:
            self.partial_results[job_id] = []
        
        self.partial_results[job_id].append({
            'task_id': task_id,
            'result': result,
            'timestamp': datetime.now()
        })
        
        # 达到批次大小时触发部分聚合
        if len(self.partial_results[job_id]) >= 100:
            self._flush_batch(job_id)
    
    def aggregate(self, job_id: str) -> Dict:
        """
        聚合所有结果
        
        步骤：
        1. 收集所有部分结果
        2. 去重和排序
        3. 合并内容
        4. 生成摘要
        
        时间复杂度：O(n log n)，n 为结果数
        """
        # 刷新剩余批次
        self._flush_batch(job_id)
        
        # 加载所有部分结果
        all_results = self._load_all_results(job_id)
        
        # 去重（基于 URL）
        unique_results = self._deduplicate(all_results)
        
        # 排序（按 URL）
        sorted_results = sorted(unique_results, key=lambda r: r['url'])
        
        # 生成摘要
        summary = {
            'total_pages': len(sorted_results),
            'categories': self._extract_categories(sorted_results),
            'code_samples': self._count_code_samples(sorted_results),
            'languages': self._detect_languages(sorted_results)
        }
        
        return {
            'results': sorted_results,
            'summary': summary
        }
    
    def _flush_batch(self, job_id: str) -> None:
        """刷新批次到持久化存储"""
        if job_id not in self.partial_results:
            return
        
        batch = self.partial_results[job_id]
        if not batch:
            return
        
        # 保存到 Redis/文件
        self._save_batch(job_id, batch)
        
        # 清空内存
        self.partial_results[job_id] = []
```

---

### 5. 关键代码实现

#### 5.1 Redis 任务队列实现

```python
# core/distributed/queue.py

import redis
import json
from typing import Optional, List
from datetime import datetime

class RedisTaskQueue:
    """基于 Redis 的任务队列"""
    
    def __init__(self, redis_url: str = "redis://localhost:6379/0"):
        self.redis = redis.from_url(redis_url)
        self.queue_key = "skill_seekers:tasks"
        self.processing_key = "skill_seekers:processing"
    
    def push(self, task: ScrapingTask) -> bool:
        """添加任务到队列"""
        try:
            # 序列化任务
            task_data = self._serialize_task(task)
            
            # 根据优先级选择队列
            if task.priority == TaskPriority.HIGH:
                # 高优先级：添加到队列头部
                self.redis.lpush(self.queue_key, task_data)
            else:
                # 普通优先级：添加到队列尾部
                self.redis.rpush(self.queue_key, task_data)
            
            return True
            
        except Exception as e:
            print(f"❌ 添加任务失败: {e}")
            return False
    
    def pop(self, worker_id: str, timeout: int = 5) -> Optional[ScrapingTask]:
        """从队列获取任务（阻塞）"""
        try:
            # 阻塞式弹出（支持超时）
            result = self.redis.blpop(self.queue_key, timeout=timeout)
            
            if not result:
                return None
            
            _, task_data = result
            task = self._deserialize_task(task_data)
            
            # 标记为处理中
            task.status = TaskStatus.ASSIGNED
            task.worker_id = worker_id
            task.assigned_at = datetime.now()
            
            # 添加到处理中集合（用于故障恢复）
            self.redis.hset(
                self.processing_key,
                task.task_id,
                self._serialize_task(task)
            )
            
            return task
            
        except Exception as e:
            print(f"❌ 获取任务失败: {e}")
            return None
    
    def complete(self, task_id: str) -> bool:
        """标记任务完成"""
        try:
            # 从处理中移除
            self.redis.hdel(self.processing_key, task_id)
            return True
        except Exception as e:
            print(f"❌ 标记完成失败: {e}")
            return False
    
    def fail(self, task_id: str, retry: bool = True) -> bool:
        """标记任务失败"""
        try:
            # 从处理中获取任务
            task_data = self.redis.hget(self.processing_key, task_id)
            if not task_data:
                return False
            
            task = self._deserialize_task(task_data)
            
            if retry and task.retry_count < task.max_retries:
                # 重新加入队列
                task.retry_count += 1
                task.status = TaskStatus.RETRY
                self.push(task)
            else:
                # 标记为最终失败
                task.status = TaskStatus.FAILED
            
            # 从处理中移除
            self.redis.hdel(self.processing_key, task_id)
            
            return True
            
        except Exception as e:
            print(f"❌ 标记失败失败: {e}")
            return False
    
    def size(self) -> int:
        """获取队列大小"""
        return self.redis.llen(self.queue_key)
    
    def processing_size(self) -> int:
        """获取处理中任务数"""
        return self.redis.hlen(self.processing_key)
    
    def recover_stale_tasks(self, timeout: int = 300) -> int:
        """
        恢复超时的任务
        
        规则：处理中超过 5 分钟的任务视为超时
        """
        recovered = 0
        now = datetime.now()
        
        # 获取所有处理中的任务
        processing_tasks = self.redis.hgetall(self.processing_key)
        
        for task_id, task_data in processing_tasks.items():
            task = self._deserialize_task(task_data)
            
            # 检查是否超时
            if task.assigned_at:
                elapsed = (now - task.assigned_at).seconds
                if elapsed > timeout:
                    # 重新加入队列
                    self.fail(task.task_id, retry=True)
                    recovered += 1
        
        return recovered
    
    # 辅助方法
    
    def _serialize_task(self, task: ScrapingTask) -> str:
        """序列化任务"""
        data = {
            'task_id': task.task_id,
            'job_id': task.job_id,
            'url': task.url,
            'config': task.config,
            'priority': task.priority.value,
            'status': task.status.value,
            'retry_count': task.retry_count,
            'max_retries': task.max_retries,
            'worker_id': task.worker_id,
            'assigned_at': task.assigned_at.isoformat() if task.assigned_at else None,
            'metadata': task.metadata
        }
        return json.dumps(data)
    
    def _deserialize_task(self, task_data: str) -> ScrapingTask:
        """反序列化任务"""
        data = json.loads(task_data)
        return ScrapingTask(
            task_id=data['task_id'],
            job_id=data['job_id'],
            url=data['url'],
            config=data['config'],
            priority=TaskPriority(data['priority']),
            status=TaskStatus(data['status']),
            retry_count=data['retry_count'],
            max_retries=data['max_retries'],
            worker_id=data['worker_id'],
            assigned_at=datetime.fromisoformat(data['assigned_at']) if data['assigned_at'] else None,
            started_at=None,
            completed_at=None,
            result=None,
            error=None,
            metadata=data['metadata']
        )
```

#### 5.2 Coordinator 实现

```python
# core/distributed/coordinator.py

import uuid
from typing import List, Optional, Dict
from datetime import datetime

class RedisCoordinator(DistributedCoordinator):
    """基于 Redis 的协调器实现"""
    
    def __init__(self, redis_url: str = "redis://localhost:6379/0"):
        self.task_queue = RedisTaskQueue(redis_url)
        self.load_balancer = DynamicLoadBalancer()
        self.failure_detector = FailureDetector()
        self.result_aggregator = ResultAggregator()
        
        self.redis = redis.from_url(redis_url)
        self.jobs_key = "skill_seekers:jobs"
        self.workers_key = "skill_seekers:workers"
    
    def create_job(
        self,
        name: str,
        config_path: str,
        tasks: List[str]
    ) -> DistributedJob:
        """创建分布式作业"""
        job_id = str(uuid.uuid4())
        
        job = DistributedJob(
            job_id=job_id,
            name=name,
            config_path=config_path,
            total_tasks=len(tasks),
            status='pending',
            created_at=datetime.now(),
            started_at=None,
            completed_at=None,
            pending_tasks=len(tasks),
            running_tasks=0,
            completed_tasks=0,
            failed_tasks=0,
            workers=[],
            output_dir=f"output/{name}_data",
            result_summary=None
        )
        
        # 保存作业信息
        self.redis.hset(
            self.jobs_key,
            job_id,
            json.dumps(self._job_to_dict(job))
        )
        
        return job
    
    def submit_tasks(
        self,
        job_id: str,
        tasks: List[ScrapingTask]
    ) -> bool:
        """提交任务到队列"""
        try:
            # 批量添加任务
            for task in tasks:
                self.task_queue.push(task)
            
            # 更新作业状态
            job = self.get_job_status(job_id)
            if job:
                job.status = 'running'
                job.started_at = datetime.now()
                self._update_job(job)
            
            return True
            
        except Exception as e:
            print(f"❌ 提交任务失败: {e}")
            return False
    
    def assign_task(self, worker_id: str) -> Optional[ScrapingTask]:
        """分配任务给工作节点"""
        # 从队列获取任务
        task = self.task_queue.pop(worker_id)
        
        if task:
            # 更新作业统计
            job = self.get_job_status(task.job_id)
            if job:
                job.pending_tasks -= 1
                job.running_tasks += 1
                
                # 记录工作节点
                if worker_id not in job.workers:
                    job.workers.append(worker_id)
                
                self._update_job(job)
        
        return task
    
    def report_progress(self, task_id: str, progress: Dict) -> bool:
        """上报任务进度"""
        # 更新任务状态（在 Redis 中）
        # 发布进度事件（用于监控）
        self.redis.publish(
            f"skill_seekers:progress:{task_id}",
            json.dumps(progress)
        )
        return True
    
    def complete_task(self, task_id: str, result: Dict) -> bool:
        """标记任务完成"""
        try:
            # 从队列标记完成
            self.task_queue.complete(task_id)
            
            # 获取任务信息
            task_data = self.redis.hget(self.task_queue.processing_key, task_id)
            if task_data:
                task = self.task_queue._deserialize_task(task_data)
                
                # 添加结果到聚合器
                self.result_aggregator.add_result(task.job_id, task_id, result)
                
                # 更新作业统计
                job = self.get_job_status(task.job_id)
                if job:
                    job.running_tasks -= 1
                    job.completed_tasks += 1
                    
                    # 检查是否全部完成
                    if job.completed_tasks + job.failed_tasks == job.total_tasks:
                        job.status = 'completed'
                        job.completed_at = datetime.now()
                        
                        # 聚合最终结果
                        job.result_summary = self.result_aggregator.aggregate(job.job_id)
                    
                    self._update_job(job)
            
            return True
            
        except Exception as e:
            print(f"❌ 标记完成失败: {e}")
            return False
    
    def fail_task(self, task_id: str, error: str, retry: bool = True) -> bool:
        """标记任务失败"""
        try:
            # 标记失败（可能重试）
            self.task_queue.fail(task_id, retry=retry)
            
            # 更新作业统计
            task_data = self.redis.hget(self.task_queue.processing_key, task_id)
            if task_data:
                task = self.task_queue._deserialize_task(task_data)
                
                job = self.get_job_status(task.job_id)
                if job:
                    job.running_tasks -= 1
                    
                    if not retry or task.retry_count >= task.max_retries:
                        job.failed_tasks += 1
                    else:
                        job.pending_tasks += 1  # 重新加入队列
                    
                    self._update_job(job)
            
            return True
            
        except Exception as e:
            print(f"❌ 标记失败失败: {e}")
            return False
    
    def get_job_status(self, job_id: str) -> Optional[DistributedJob]:
        """获取作业状态"""
        job_data = self.redis.hget(self.jobs_key, job_id)
        if not job_data:
            return None
        
        return self._dict_to_job(json.loads(job_data))
    
    def scale_workers(self, target_count: int) -> bool:
        """扩缩容工作节点"""
        current_workers = self._get_active_workers()
        current_count = len(current_workers)
        
        if target_count > current_count:
            # 扩容：启动新节点
            for i in range(target_count - current_count):
                self._start_worker()
        elif target_count < current_count:
            # 缩容：停止多余节点
            for i in range(current_count - target_count):
                self._stop_worker(current_workers[i])
        
        return True
    
    # 辅助方法
    
    def _update_job(self, job: DistributedJob) -> None:
        """更新作业信息"""
        self.redis.hset(
            self.jobs_key,
            job.job_id,
            json.dumps(self._job_to_dict(job))
        )
    
    def _job_to_dict(self, job: DistributedJob) -> Dict:
        """作业转字典"""
        return {
            'job_id': job.job_id,
            'name': job.name,
            'config_path': job.config_path,
            'total_tasks': job.total_tasks,
            'status': job.status,
            'created_at': job.created_at.isoformat(),
            'started_at': job.started_at.isoformat() if job.started_at else None,
            'completed_at': job.completed_at.isoformat() if job.completed_at else None,
            'pending_tasks': job.pending_tasks,
            'running_tasks': job.running_tasks,
            'completed_tasks': job.completed_tasks,
            'failed_tasks': job.failed_tasks,
            'workers': job.workers,
            'output_dir': job.output_dir,
            'result_summary': job.result_summary
        }
    
    def _dict_to_job(self, data: Dict) -> DistributedJob:
        """字典转作业"""
        return DistributedJob(
            job_id=data['job_id'],
            name=data['name'],
            config_path=data['config_path'],
            total_tasks=data['total_tasks'],
            status=data['status'],
            created_at=datetime.fromisoformat(data['created_at']),
            started_at=datetime.fromisoformat(data['started_at']) if data['started_at'] else None,
            completed_at=datetime.fromisoformat(data['completed_at']) if data['completed_at'] else None,
            pending_tasks=data['pending_tasks'],
            running_tasks=data['running_tasks'],
            completed_tasks=data['completed_tasks'],
            failed_tasks=data['failed_tasks'],
            workers=data['workers'],
            output_dir=data['output_dir'],
            result_summary=data['result_summary']
        )
```

#### 5.3 Worker 实现

```python
# core/distributed/worker.py

import time
import signal
import sys
from typing import Optional

class DistributedWorker:
    """分布式工作节点"""
    
    def __init__(
        self,
        worker_id: str,
        coordinator_url: str,
        max_concurrent_tasks: int = 4
    ):
        self.worker_id = worker_id
        self.coordinator = self._connect_coordinator(coordinator_url)
        self.max_concurrent_tasks = max_concurrent_tasks
        
        self.running = False
        self.current_tasks: Dict[str, ScrapingTask] = {}
        
        # 复用现有的抓取器
        from skill_seekers.cli.doc_scraper import DocumentScraper
        self.scraper = DocumentScraper
    
    def start(self) -> bool:
        """启动工作节点"""
        print(f"🚀 启动工作节点: {self.worker_id}")
        
        self.running = True
        
        # 注册信号处理
        signal.signal(signal.SIGINT, self._handle_shutdown)
        signal.signal(signal.SIGTERM, self._handle_shutdown)
        
        # 注册到协调器
        self._register()
        
        # 启动心跳线程
        self._start_heartbeat()
        
        # 主循环
        while self.running:
            try:
                # 检查是否可以接受新任务
                if len(self.current_tasks) < self.max_concurrent_tasks:
                    # 从协调器获取任务
                    task = self.coordinator.assign_task(self.worker_id)
                    
                    if task:
                        # 异步执行任务
                        self._execute_task_async(task)
                else:
                    # 等待任务完成
                    time.sleep(1)
                
            except Exception as e:
                print(f"❌ 工作节点错误: {e}")
                time.sleep(5)
        
        # 清理
        self._unregister()
        print(f"✓ 工作节点已停止: {self.worker_id}")
        
        return True
    
    def stop(self) -> bool:
        """停止工作节点"""
        self.running = False
        return True
    
    def _execute_task_async(self, task: ScrapingTask) -> None:
        """异步执行任务"""
        import threading
        
        def run():
            try:
                # 执行任务
                result = self.execute_task(task)
                
                # 上报完成
                self.coordinator.complete_task(task.task_id, result)
                
                # 移除任务
                del self.current_tasks[task.task_id]
                
            except Exception as e:
                # 上报失败
                self.coordinator.fail_task(task.task_id, str(e), retry=True)
                
                # 移除任务
                del self.current_tasks[task.task_id]
        
        # 添加到当前任务
        self.current_tasks[task.task_id] = task
        
        # 启动线程
        thread = threading.Thread(target=run)
        thread.daemon = True
        thread.start()
    
    def execute_task(self, task: ScrapingTask) -> Dict:
        """
        执行抓取任务
        
        ✅ 复用现有的 DocumentScraper 逻辑
        """
        # 创建抓取器实例（复用现有代码）
        scraper = self.scraper(task.config['config_path'])
        
        # 执行抓取（复用现有方法）
        page_data = scraper.fetch_page(task.url)
        
        # 处理内容（复用现有方法）
        processed = scraper.extract_content(page_data)
        
        return {
            'url': task.url,
            'content': processed,
            'timestamp': datetime.now().isoformat()
        }
    
    def _start_heartbeat(self) -> None:
        """启动心跳线程"""
        import threading
        
        def heartbeat_loop():
            while self.running:
                try:
                    self.report_heartbeat()
                    time.sleep(30)
                except Exception as e:
                    print(f"⚠️  心跳失败: {e}")
        
        thread = threading.Thread(target=heartbeat_loop)
        thread.daemon = True
        thread.start()
    
    def report_heartbeat(self) -> bool:
        """上报心跳"""
        node = WorkerNode(
            worker_id=self.worker_id,
            hostname=socket.gethostname(),
            status='online' if self.running else 'offline',
            last_heartbeat=datetime.now(),
            max_concurrent_tasks=self.max_concurrent_tasks,
            current_tasks=len(self.current_tasks),
            cpu_usage=psutil.cpu_percent() / 100.0,
            memory_usage=psutil.virtual_memory().percent / 100.0,
            network_latency=self._measure_latency(),
            total_tasks=0,  # 从历史统计
            completed_tasks=0,
            failed_tasks=0,
            avg_task_duration=0.0,
            metadata={}
        )
        
        # 保存到 Redis
        self.redis.hset(
            self.workers_key,
            self.worker_id,
            json.dumps(self._node_to_dict(node))
        )
        
        return True
    
    def _handle_shutdown(self, signum, frame):
        """处理关闭信号"""
        print(f"\n⚠️  收到关闭信号: {signum}")
        self.stop()
        sys.exit(0)
```

---

## 6. 集成到现有系统

### 6.1 修改 CLI 入口

```python
# src/skill_seekers/cli/main.py

@cli.command('scrape')
@click.option('--config', required=True)
@click.option('--distributed', is_flag=True, help='启用分布式模式')
@click.option('--workers', default=5, help='工作节点数')
def scrape(config, distributed, workers):
    """抓取文档"""
    
    if distributed:
        # 🌟 新增：分布式模式
        from core.distributed import RedisCoordinator
        
        coordinator = RedisCoordinator()
        
        # 创建作业
        scraper = DocumentScraper(config)
        urls = scraper.discover_urls()
        
        job = coordinator.create_job(
            name=scraper.config['name'],
            config_path=config,
            tasks=urls
        )
        
        # 提交任务
        tasks = [
            ScrapingTask(
                task_id=str(uuid.uuid4()),
                job_id=job.job_id,
                url=url,
                config={'config_path': config},
                priority=TaskPriority.MEDIUM,
                status=TaskStatus.PENDING,
                retry_count=0,
                max_retries=3,
                metadata={}
            )
            for url in urls
        ]
        
        coordinator.submit_tasks(job.job_id, tasks)
        
        # 监控进度
        monitor_job(coordinator, job.job_id)
        
    else:
        # ✅ 保持现有单机模式
        scraper = DocumentScraper(config)
        scraper.scrape_all()
```

---

## 7. 配置示例

### 7.1 启用分布式模式

```yaml
# .iflow/config.yml

distributed:
  enabled: true
  
  coordinator:
    type: redis
    url: redis://localhost:6379/0
  
  workers:
    min_workers: 2
    max_workers: 10
    auto_scale: true
    
    scale_policy:
      scale_up_threshold: 1000      # 队列 > 1000 扩容
      scale_down_threshold: 100     # 队列 < 100 缩容
      cpu_threshold: 80             # CPU > 80% 扩容
  
  task_queue:
    max_retries: 3
    retry_backoff: 2.0              # 指数退避
    timeout: 300                    # 5 分钟超时
  
  health_check:
    interval: 30                    # 30 秒心跳
    timeout: 60                     # 60 秒超时判定
```

### 7.2 单机模式（默认）

```yaml
# .iflow/config.yml

distributed:
  enabled: false  # 默认关闭，保持单机模式
```

---

## 8. 部署方案

### 8.1 Docker Compose 部署

```yaml
# docker-compose.yml

version: '3.8'

services:
  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
  
  coordinator:
    build: .
    command: skill-seekers coordinator start
    environment:
      - REDIS_URL=redis://redis:6379/0
    depends_on:
      - redis
    ports:
      - "5000:5000"
  
  worker:
    build: .
    command: skill-seekers worker start
    environment:
      - REDIS_URL=redis://redis:6379/0
      - COORDINATOR_URL=http://coordinator:5000
    depends_on:
      - coordinator
    deploy:
      replicas: 5  # 5 个工作节点
      resources:
        limits:
          cpus: '1'
          memory: 512M

volumes:
  redis_data:
```

### 8.2 Kubernetes 部署

```yaml
# k8s/deployment.yml

apiVersion: apps/v1
kind: Deployment
metadata:
  name: skill-seekers-worker
spec:
  replicas: 5
  selector:
    matchLabels:
      app: skill-seekers-worker
  template:
    metadata:
      labels:
        app: skill-seekers-worker
    spec:
      containers:
      - name: worker
        image: skill-seekers:latest
        command: ["skill-seekers", "worker", "start"]
        env:
        - name: REDIS_URL
          value: "redis://redis-service:6379/0"
        resources:
          limits:
            cpu: "1"
            memory: "512Mi"
          requests:
            cpu: "500m"
            memory: "256Mi"
---
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: skill-seekers-worker-hpa
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: skill-seekers-worker
  minReplicas: 2
  maxReplicas: 10
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 80
```

---

## 9. 测试用例

### 9.1 单元测试

```python
# tests/test_distributed.py

import pytest
from core.distributed import RedisCoordinator, DistributedWorker

class TestDistributedCoordinator:
    """协调器测试"""
    
    @pytest.fixture
    def coordinator(self):
        """创建测试协调器"""
        return RedisCoordinator("redis://localhost:6379/1")  # 测试数据库
    
    def test_create_job(self, coordinator):
        """测试创建作业"""
        job = coordinator.create_job(
            name="test",
            config_path="configs/test.json",
            tasks=["url1", "url2", "url3"]
        )
        
        assert job.job_id is not None
        assert job.total_tasks == 3
        assert job.status == 'pending'
    
    def test_submit_tasks(self, coordinator):
        """测试提交任务"""
        job = coordinator.create_job("test", "configs/test.json", ["url1"])
        
        tasks = [
            ScrapingTask(
                task_id="task1",
                job_id=job.job_id,
                url="url1",
                config={},
                priority=TaskPriority.MEDIUM,
                status=TaskStatus.PENDING,
                retry_count=0,
                max_retries=3,
                metadata={}
            )
        ]
        
        success = coordinator.submit_tasks(job.job_id, tasks)
        assert success
        
        # 验证作业状态
        job = coordinator.get_job_status(job.job_id)
        assert job.status == 'running'
    
    def test_task_assignment(self, coordinator):
        """测试任务分配"""
        # 创建并提交任务
        job = coordinator.create_job("test", "configs/test.json", ["url1"])
        tasks = [...]  # 创建任务
        coordinator.submit_tasks(job.job_id, tasks)
        
        # 分配任务
        task = coordinator.assign_task("worker1")
        
        assert task is not None
        assert task.worker_id == "worker1"
        assert task.status == TaskStatus.ASSIGNED
```

### 9.2 集成测试

```python
# tests/test_distributed_integration.py

class TestDistributedIntegration:
    """分布式集成测试"""
    
    def test_end_to_end_distributed_scraping(self):
        """端到端分布式抓取测试"""
        # 1. 启动协调器
        coordinator = RedisCoordinator()
        
        # 2. 启动 3 个工作节点
        workers = []
        for i in range(3):
            worker = DistributedWorker(f"worker{i}", coordinator_url)
            worker.start_async()
            workers.append(worker)
        
        # 3. 创建作业
        job = coordinator.create_job(
            name="test",
            config_path="configs/test.json",
            tasks=[f"http://example.com/page{i}" for i in range(100)]
        )
        
        # 4. 提交任务
        tasks = [...]  # 创建 100 个任务
        coordinator.submit_tasks(job.job_id, tasks)
        
        # 5. 等待完成
        while True:
            job = coordinator.get_job_status(job.job_id)
            if job.status == 'completed':
                break
            time.sleep(1)
        
        # 6. 验证结果
        assert job.completed_tasks == 100
        assert job.failed_tasks == 0
        
        # 7. 停止工作节点
        for worker in workers:
            worker.stop()
```

---

## 10. 性能基准测试

### 10.1 测试场景

| 场景 | 页面数 | 单机时间 | 分布式时间 | 节点数 | 提升倍数 |
|------|--------|----------|------------|--------|----------|
| 小型文档 | 200 | 3 分钟 | 1 分钟 | 3 | 3x |
| 中型文档 | 2,000 | 15 分钟 | 3 分钟 | 5 | 5x |
| 大型文档 | 10,000 | 45 分钟 | 6 分钟 | 8 | 7.5x |
| 超大文档 | 40,000 | 180 分钟 | 20 分钟 | 10 | 9x |

### 10.2 资源利用率

| 指标 | 单机模式 | 分布式模式 | 提升 |
|------|----------|------------|------|
| CPU 利用率 | 30-40% | 75-85% | +100% |
| 网络利用率 | 20-30% | 60-70% | +150% |
| 内存使用 | 40 MB | 200 MB (5节点) | 合理 |

---

## 11. 实施计划

### 11.1 任务分解

| 任务 | 描述 | 预计时间 | 依赖 |
|------|------|----------|------|
| T1 | 设计数据模型和接口 | 4 小时 | 无 |
| T2 | 实现 Redis 任务队列 | 6 小时 | T1 |
| T3 | 实现负载均衡器 | 4 小时 | T1 |
| T4 | 实现故障检测器 | 4 小时 | T1 |
| T5 | 实现协调器 | 8 小时 | T2, T3, T4 |
| T6 | 实现工作节点 | 6 小时 | T5 |
| T7 | 集成到现有系统 | 6 小时 | T6 |
| T8 | Docker/K8s 部署配置 | 4 小时 | T7 |
| T9 | 单元测试 | 6 小时 | T2-T7 |
| T10 | 集成测试 | 6 小时 | T7 |
| T11 | 性能测试 | 4 小时 | T10 |
| T12 | 文档和示例 | 4 小时 | T11 |

**总计**：62 小时（约 7-8 个工作日）

---

## 12. 风险评估

| 风险 | 概率 | 影响 | 缓解措施 |
|------|------|------|----------|
| Redis 单点故障 | 中 | 高 | Redis 集群 + 哨兵模式 |
| 网络分区 | 低 | 高 | 超时检测 + 自动重连 |
| 任务重复执行 | 中 | 中 | 幂等性设计 + 去重 |
| 结果丢失 | 低 | 高 | 持久化 + 备份 |
| 扩容延迟 | 中 | 中 | 预热节点池 |

---

**文档版本**：1.0  
**创建日期**：2025-12-18  
**最后更新**：2025-12-18  
**状态**：待实施
