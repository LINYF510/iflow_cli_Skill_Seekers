# 并行处理管道

## 📋 产品需求文档（PRD）

### 1. 背景和动机

**现状问题**：
- 抓取、分析、构建串行执行，总时间长
- CPU 和 I/O 资源利用率低
- 大型文档处理需要等待前一步完成才能开始下一步
- 内存峰值高，所有数据同时加载

**用户痛点**：
```
场景描述：
- 用户抓取 5000 页面的文档
- 串行执行：抓取 30 分钟 → 分析 10 分钟 → 构建 5 分钟
- 总耗时 45 分钟
- CPU 在抓取时闲置，I/O 在分析时闲置

用户期望：
- 边抓取边分析边构建
- 总时间减少到 20 分钟
- 资源利用率提升
- 内存使用更平滑
```

**业务价值**：
- 总处理时间减少 40-60%
- 资源利用率提升 100%
- 内存峰值降低 30%
- 支持更大规模文档

---

### 2. 目标用户和场景

**目标用户**：
- 处理大型文档的用户（1000+ 页面）
- 需要快速迭代更新的用户
- 资源受限的用户
- CI/CD 自动化场景

**核心场景**：

#### 场景 1：流式处理
```
用户操作：
1. 启动抓取任务（5000 页面）
2. 系统开始抓取前 100 页
3. 同时分析已抓取的页面
4. 构建部分技能包
5. 所有步骤并行进行

预期结果：
- 总时间从 45 分钟降到 20 分钟
- 资源利用率从 30% 提升到 80%
- 内存使用更平滑
```

#### 场景 2：增量更新
```
用户操作：
1. 文档更新了 100 页面
2. 系统并行抓取更新页面
3. 同时分析变更内容
4. 增量构建技能包
5. 快速完成更新

预期结果：
- 更新时间从 15 分钟降到 5 分钟
- 支持实时更新
- 资源高效利用
```

#### 场景 3：资源受限环境
```
用户操作：
1. 在低配置机器上运行
2. 系统自动调整并行度
3. 控制内存使用
4. 优先保证抓取进度

预期结果：
- 在 4GB 内存机器上正常运行
- 自动适应硬件配置
- 不会因资源不足崩溃
```

---

### 3. 功能需求

#### 3.1 核心功能

**FR-1：流式处理管道**
- **描述**：抓取、分析、构建并行执行
- **优先级**：P0
- **实现方式**：
  - 生产者-消费者模式
  - 队列缓冲
  - 流式数据传递

**FR-2：智能调度**
- **描述**：根据资源动态调整并行度
- **优先级**：P0
- **实现方式**：
  - CPU 和 I/O 监控
  - 动态线程池
  - 背压控制

**FR-3：内存管理**
- **描述**：控制内存使用，避免 OOM
- **优先级**：P0
- **实现方式**：
  - 批量处理
  - 内存池
  - 垃圾回收优化

#### 3.2 高级功能

**FR-4：可视化监控**
- **描述**：实时显示管道状态
- **优先级**：P1
- **实现方式**：
  - 进度条
  - 性能指标
  - 瓶颈识别

**FR-5：故障恢复**
- **描述**：单个阶段失败不影响整体
- **优先级**：P1
- **实现方式**：
  - 阶段隔离
  - 错误传播
  - 重试机制

---

### 4. 非功能需求

**NFR-1：性能**
- 总时间减少 40-60%
- CPU 利用率 > 70%
- 内存峰值降低 30%

**NFR-2：可靠性**
- 阶段故障隔离
- 数据不丢失
- 优雅降级

**NFR-3：可扩展性**
- 支持动态调整并行度
- 支持自定义管道
- 支持插件扩展

**NFR-4：兼容性**
- 向后兼容串行模式
- 不影响现有功能
- 可配置启用

---

### 5. 成功指标

| 指标 | 当前 | 目标 | 测量方法 |
|------|------|------|----------|
| 总处理时间 | 100% | 40-60% | 并行时间 / 串行时间 |
| CPU 利用率 | 30% | 70% | 平均 CPU 使用率 |
| 内存峰值 | 100% | 70% | 并行内存 / 串行内存 |
| 吞吐量 | 18 页/秒 | 30+ 页/秒 | 处理页面数 / 时间 |
| 资源利用率 | 30% | 80% | 综合资源使用率 |

---

## 🏗️ 技术设计文档（TDD）

### 1. 架构设计

#### 1.1 整体架构

```
┌─────────────────────────────────────────────────────────┐
│                Parallel Pipeline                        │
├─────────────────────────────────────────────────────────┤
│  ┌──────────┐   ┌──────────┐   ┌──────────┐           │
│  │ Scraper  │→  │ Analyzer │→  │ Builder  │           │
│  │ (I/O)    │   │ (CPU)    │   │ (I/O)    │           │
│  └────┬─────┘   └────┬─────┘   └────┬─────┘           │
│       │               │               │               │
│       ▼               ▼               ▼               │
│  ┌──────────┐   ┌──────────┐   ┌──────────┐           │
│  │ Queue 1  │   │ Queue 2  │   │ Queue 3  │           │
│  │ (Pages)  │   │ (Data)   │   │ (Result) │           │
│  └──────────┘   └──────────┘   └──────────┘           │
│       │               │               │               │
│       └───────────────┴───────────────┘               │
│                     │                               │
│              ┌─────────────┐                        │
│              │ Scheduler   │                        │
│              │ & Monitor   │                        │
│              └─────────────┘                        │
└─────────────────────────────────────────────────────────┘
```

#### 1.2 组件说明

**PipelineStage（管道阶段）**
- 职责：处理特定阶段任务
- 关键功能：
  - 并行执行
  - 错误处理
  - 进度报告

**Scheduler（调度器）**
- 职责：协调各阶段执行
- 关键功能：
  - 资源监控
  - 动态调整
  - 背压控制

---

### 2. 数据模型

#### 2.1 核心数据结构

```python
from dataclasses import dataclass
from typing import Any, Optional, List
from datetime import datetime
from enum import Enum

class StageType(Enum):
    """阶段类型"""
    SCRAPING = "scraping"
    ANALYZING = "analyzing"
    BUILDING = "building"

@dataclass
class PipelineTask:
    """管道任务"""
    id: str
    type: StageType
    data: Any
    created_at: datetime
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    error: Optional[str] = None

@dataclass
class PipelineMetrics:
    """管道指标"""
    stage: StageType
    completed: int
    failed: int
    in_progress: int
    throughput: float  # 任务/秒
    avg_duration: float  # 秒
```

#### 2.2 管道配置

```python
# 管道配置示例
PIPELINE_CONFIG = {
    "enabled": True,
    "stages": {
        "scraping": {
            "workers": 4,
            "batch_size": 50,
            "queue_size": 1000
        },
        "analyzing": {
            "workers": 2,
            "batch_size": 20,
            "queue_size": 500
        },
        "building": {
            "workers": 1,
            "batch_size": 10,
            "queue_size": 100
        }
    },
    "scheduler": {
        "backpressure_enabled": True,
        "max_memory_mb": 2048,
        "cpu_threshold": 80
    }
}
```

---

### 3. 接口设计

#### 3.1 核心接口

```python
from abc import ABC, abstractmethod
from typing import Iterator, Any

class PipelineStage(ABC):
    """管道阶段接口"""
    
    @abstractmethod
    def process(self, task: PipelineTask) -> Any:
        """处理任务"""
        pass
    
    @abstractmethod
    def can_process(self) -> bool:
        """检查是否可以处理新任务"""
        pass

class TaskQueue(ABC):
    """任务队列接口"""
    
    @abstractmethod
    def put(self, task: PipelineTask) -> bool:
        """添加任务"""
        pass
    
    @abstractmethod
    def get(self) -> Optional[PipelineTask]:
        """获取任务"""
        pass
    
    @abstractmethod
    def size(self) -> int:
        """队列大小"""
        pass
```

---

### 4. 核心算法

#### 4.1 动态调度算法

```python
import psutil
import threading
from typing import Dict

class DynamicScheduler:
    """动态调度器"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.metrics = {}
        self.running = True
        self.lock = threading.Lock()
    
    def start(self):
        """启动调度器"""
        self.monitor_thread = threading.Thread(target=self._monitor_loop, daemon=True)
        self.monitor_thread.start()
    
    def _monitor_loop(self):
        """监控循环"""
        while self.running:
            # 获取系统指标
            cpu_percent = psutil.cpu_percent(interval=1)
            memory_percent = psutil.virtual_memory().percent
            
            # 获取管道指标
            pipeline_metrics = self._get_pipeline_metrics()
            
            # 调整并行度
            self._adjust_workers(cpu_percent, memory_percent, pipeline_metrics)
            
            # 控制背压
            self._control_backpressure(pipeline_metrics)
            
            time.sleep(5)  # 5 秒调整一次
    
    def _adjust_workers(self, cpu: float, memory: float, metrics: Dict):
        """动态调整工作线程数"""
        with self.lock:
            for stage_name, stage_config in self.config['stages'].items():
                current_workers = stage_config['workers']
                
                # CPU 高时减少工作线程
                if cpu > 80:
                    new_workers = max(1, current_workers - 1)
                # CPU 低时增加工作线程
                elif cpu < 50 and memory < 70:
                    new_workers = min(
                        stage_config['max_workers'],
                        current_workers + 1
                    )
                else:
                    new_workers = current_workers
                
                if new_workers != current_workers:
                    logger.info(f"调整 {stage_name} 工作线程: {current_workers} → {new_workers}")
                    stage_config['workers'] = new_workers
                    # TODO: 实际调整线程池大小
    
    def _control_backpressure(self, metrics: Dict):
        """控制背压"""
        if not self.config['scheduler']['backpressure_enabled']:
            return
        
        for stage_name, stage_metrics in metrics.items():
            queue_size = stage_metrics['queue_size']
            max_queue_size = self.config['stages'][stage_name]['queue_size']
            
            # 队列积压时暂停上游
            if queue_size > max_queue_size * 0.8:
                self._pause_upstream(stage_name)
            # 队列空闲时恢复上游
            elif queue_size < max_queue_size * 0.3:
                self._resume_upstream(stage_name)
```

---

### 5. 关键代码实现

#### 5.1 并行管道

```python
# src/skill_seekers/cli/parallel_pipeline.py

import queue
import threading
import time
from typing import Dict, List, Optional, Callable
from concurrent.futures import ThreadPoolExecutor
from .utils import logger

class ParallelPipeline:
    """并行处理管道"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.stages = {}
        self.queues = {}
        self.workers = {}
        self.metrics = {}
        self.scheduler = DynamicScheduler(config)
        self.running = False
    
    def add_stage(self, name: str, processor: Callable, stage_type: StageType):
        """添加处理阶段"""
        self.stages[name] = {
            'processor': processor,
            'type': stage_type,
            'config': self.config['stages'].get(name, {})
        }
        
        # 创建输入队列
        self.queues[name] = queue.Queue(
            maxsize=self.stages[name]['config'].get('queue_size', 100)
        )
        
        # 初始化指标
        self.metrics[name] = PipelineMetrics(
            stage=stage_type,
            completed=0,
            failed=0,
            in_progress=0,
            throughput=0,
            avg_duration=0
        )
    
    def start(self):
        """启动管道"""
        self.running = True
        
        # 启动调度器
        self.scheduler.start()
        
        # 为每个阶段创建工作线程
        for name, stage in self.stages.items():
            self._start_stage_workers(name)
        
        logger.info("并行管道已启动")
    
    def _start_stage_workers(self, stage_name: str):
        """启动阶段工作线程"""
        stage = self.stages[stage_name]
        worker_count = stage['config'].get('workers', 1)
        
        self.workers[stage_name] = []
        
        for i in range(worker_count):
            worker = threading.Thread(
                target=self._worker_loop,
                args=(stage_name, i),
                daemon=True
            )
            worker.start()
            self.workers[stage_name].append(worker)
    
    def _worker_loop(self, stage_name: str, worker_id: int):
        """工作线程循环"""
        stage = self.stages[stage_name]
        input_queue = self.queues[stage_name]
        processor = stage['processor']
        
        logger.debug(f"Worker {worker_id} for stage {stage_name} started")
        
        while self.running:
            try:
                # 获取任务
                task = input_queue.get(timeout=1)
                
                if task is None:  # 停止信号
                    break
                
                # 处理任务
                start_time = time.time()
                
                try:
                    result = processor(task.data)
                    
                    # 传递到下一阶段
                    self._pass_to_next_stage(stage_name, result)
                    
                    # 更新指标
                    self._update_metrics(stage_name, True, time.time() - start_time)
                    
                except Exception as e:
                    logger.error(f"Stage {stage_name} worker {worker_id} error: {e}")
                    task.error = str(e)
                    self._update_metrics(stage_name, False, time.time() - start_time)
                
                finally:
                    input_queue.task_done()
                    
            except queue.Empty:
                continue
            except Exception as e:
                logger.error(f"Worker {worker_id} loop error: {e}")
    
    def _pass_to_next_stage(self, current_stage: str, result: Any):
        """传递结果到下一阶段"""
        stage_names = list(self.stages.keys())
        current_index = stage_names.index(current_stage)
        
        if current_index + 1 < len(stage_names):
            next_stage = stage_names[current_index + 1]
            
            # 创建新任务
            task = PipelineTask(
                id=f"{next_stage}_{int(time.time() * 1000)}",
                type=self.stages[next_stage]['type'],
                data=result,
                created_at=datetime.now()
            )
            
            # 添加到下一阶段队列
            try:
                self.queues[next_stage].put(task, timeout=1)
            except queue.Full:
                logger.warning(f"Next stage {next_stage} queue is full")
                # TODO: 实现背压处理
    
    def _update_metrics(self, stage_name: str, success: bool, duration: float):
        """更新阶段指标"""
        metrics = self.metrics[stage_name]
        
        if success:
            metrics.completed += 1
        else:
            metrics.failed += 1
        
        # 更新平均处理时间
        total_tasks = metrics.completed + metrics.failed
        if total_tasks > 0:
            metrics.avg_duration = (
                (metrics.avg_duration * (total_tasks - 1) + duration) / total_tasks
            )
        
        # 计算吞吐量（最近 10 秒）
        # TODO: 实现滑动窗口计算
    
    def add_task(self, stage_name: str, data: Any) -> bool:
        """添加任务到指定阶段"""
        if stage_name not in self.queues:
            logger.error(f"Unknown stage: {stage_name}")
            return False
        
        task = PipelineTask(
            id=f"{stage_name}_{int(time.time() * 1000)}",
            type=self.stages[stage_name]['type'],
            data=data,
            created_at=datetime.now()
        )
        
        try:
            self.queues[stage_name].put(task, timeout=1)
            return True
        except queue.Full:
            logger.error(f"Stage {stage_name} queue is full")
            return False
    
    def stop(self):
        """停止管道"""
        self.running = False
        
        # 发送停止信号
        for queue in self.queues.values():
            for _ in range(len(self.workers.get('default', [1]))):
                queue.put(None)
        
        # 等待工作线程结束
        for workers in self.workers.values():
            for worker in workers:
                worker.join(timeout=5)
        
        logger.info("并行管道已停止")
    
    def get_metrics(self) -> Dict[str, PipelineMetrics]:
        """获取所有阶段指标"""
        return self.metrics.copy()
    
    def get_progress(self) -> Dict:
        """获取整体进度"""
        total_completed = sum(m.completed for m in self.metrics.values())
        total_failed = sum(m.failed for m in self.metrics.values())
        total_in_progress = sum(m.in_progress for m in self.metrics.values())
        
        return {
            'completed': total_completed,
            'failed': total_failed,
            'in_progress': total_in_progress,
            'stages': {
                name: {
                    'completed': m.completed,
                    'failed': m.failed,
                    'in_progress': m.in_progress,
                    'queue_size': self.queues[name].qsize()
                }
                for name, m in self.metrics.items()
            }
        }


class ParallelScraper:
    """并行抓取器"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.pipeline = ParallelPipeline(config.get('pipeline', {}))
        self._setup_pipeline()
    
    def _setup_pipeline(self):
        """设置管道"""
        # 添加抓取阶段
        self.pipeline.add_stage(
            'scraping',
            self._scrape_pages,
            StageType.SCRAPING
        )
        
        # 添加分析阶段
        self.pipeline.add_stage(
            'analyzing',
            self._analyze_pages,
            StageType.ANALYZING
        )
        
        # 添加构建阶段
        self.pipeline.add_stage(
            'building',
            self._build_skill,
            StageType.BUILDING
        )
    
    def _scrape_pages(self, urls: List[str]) -> List[Dict]:
        """抓取页面"""
        results = []
        
        for url in urls:
            try:
                response = requests.get(url, timeout=10)
                if response.status_code == 200:
                    results.append({
                        'url': url,
                        'content': response.text,
                        'status': 'success'
                    })
                else:
                    results.append({
                        'url': url,
                        'error': f"HTTP {response.status_code}",
                        'status': 'failed'
                    })
            except Exception as e:
                results.append({
                    'url': url,
                    'error': str(e),
                    'status': 'failed'
                })
        
        return results
    
    def _analyze_pages(self, pages: List[Dict]) -> List[Dict]:
        """分析页面"""
        analyzed = []
        
        for page in pages:
            if page['status'] == 'success':
                try:
                    # 解析内容
                    soup = BeautifulSoup(page['content'], 'html.parser')
                    
                    # 提取数据
                    data = {
                        'url': page['url'],
                        'title': soup.find('h1').get_text() if soup.find('h1') else '',
                        'content': soup.get_text(),
                        'links': [a.get('href') for a in soup.find_all('a', href=True)]
                    }
                    
                    analyzed.append(data)
                except Exception as e:
                    logger.error(f"Analysis failed for {page['url']}: {e}")
        
        return analyzed
    
    def _build_skill(self, analyzed_pages: List[Dict]) -> Dict:
        """构建技能"""
        # 批量处理页面
        skill_data = {
            'pages': analyzed_pages,
            'total': len(analyzed_pages),
            'categories': self._categorize_pages(analyzed_pages)
        }
        
        # 生成文件
        output_dir = f"output/{self.config['name']}"
        os.makedirs(output_dir, exist_ok=True)
        
        with open(f"{output_dir}/skill.json", 'w') as f:
            json.dump(skill_data, f, indent=2)
        
        return skill_data
    
    def _categorize_pages(self, pages: List[Dict]) -> Dict[str, List]:
        """分类页面"""
        categories = {
            'getting_started': [],
            'api': [],
            'guides': []
        }
        
        for page in pages:
            url = page['url']
            title = page['title'].lower()
            
            if any(keyword in title for keyword in ['intro', 'tutorial', 'quickstart']):
                categories['getting_started'].append(page)
            elif any(keyword in title for keyword in ['api', 'reference', 'method']):
                categories['api'].append(page)
            else:
                categories['guides'].append(page)
        
        return categories
    
    def run(self, urls: List[str]) -> Dict:
        """运行并行抓取"""
        # 启动管道
        self.pipeline.start()
        
        # 分批添加 URL
        batch_size = self.config['pipeline']['stages']['scraping']['batch_size']
        
        for i in range(0, len(urls), batch_size):
            batch = urls[i:i + batch_size]
            self.pipeline.add_task('scraping', batch)
            
            # 显示进度
            progress = self.pipeline.get_progress()
            logger.info(f"进度: {progress['completed']} 完成, "
                       f"{progress['failed']} 失败, "
                       f"{progress['in_progress']} 处理中")
        
        # 等待完成
        while True:
            progress = self.pipeline.get_progress()
            if progress['in_progress'] == 0:
                break
            time.sleep(1)
        
        # 停止管道
        self.pipeline.stop()
        
        # 返回结果
        return progress
```

---

## 6. 集成到现有系统

### 6.1 修改 CLI 命令

```python
# src/skill_seekers/cli/main.py

from .parallel_pipeline import ParallelScraper

@cli.command()
@click.option('--config', required=True, help='配置文件路径')
@click.option('--parallel', is_flag=True, help='启用并行处理')
def scrape(config, parallel):
    """抓取文档"""
    with open(config) as f:
        cfg = json.load(f)
    
    if parallel and cfg.get('pipeline', {}).get('enabled', False):
        # 并行模式
        scraper = ParallelScraper(cfg)
        urls = discover_urls(cfg)  # 发现所有 URL
        results = scraper.run(urls)
        print(f"并行抓取完成: {results}")
    else:
        # 串行模式（原有逻辑）
        scraper = DocumentationScraper(cfg)
        scraper.scrape()
```

---

## 7. 配置示例

### 7.1 基础配置

```json
{
  "name": "react",
  "pipeline": {
    "enabled": true,
    "stages": {
      "scraping": {
        "workers": 4,
        "batch_size": 50,
        "queue_size": 1000,
        "max_workers": 8
      },
      "analyzing": {
        "workers": 2,
        "batch_size": 20,
        "queue_size": 500,
        "max_workers": 4
      },
      "building": {
        "workers": 1,
        "batch_size": 10,
        "queue_size": 100,
        "max_workers": 2
      }
    },
    "scheduler": {
      "backpressure_enabled": true,
      "max_memory_mb": 2048,
      "cpu_threshold": 80
    }
  }
}
```

---

## 8. 测试用例

### 8.1 单元测试

```python
# tests/test_parallel_pipeline.py

import pytest
from skill_seekers.cli.parallel_pipeline import ParallelPipeline, StageType

class TestParallelPipeline:
    """并行管道测试"""
    
    def test_pipeline_creation(self):
        """测试管道创建"""
        config = {
            'stages': {
                'test': {
                    'workers': 2,
                    'queue_size': 10
                }
            }
        }
        
        pipeline = ParallelPipeline(config)
        pipeline.add_stage('test', lambda x: x, StageType.SCRAPING)
        
        assert 'test' in pipeline.stages
        assert 'test' in pipeline.queues
        assert 'test' in pipeline.metrics
    
    def test_task_processing(self):
        """测试任务处理"""
        config = {'stages': {'test': {'workers': 1, 'queue_size': 10}}}
        
        pipeline = ParallelPipeline(config)
        
        # 添加测试阶段
        results = []
        
        def test_processor(data):
            results.append(data)
            return data * 2
        
        pipeline.add_stage('test', test_processor, StageType.SCRAPING)
        pipeline.start()
        
        # 添加任务
        pipeline.add_task('test', 5)
        
        # 等待处理
        time.sleep(0.1)
        
        assert 5 in results
        pipeline.stop()
    
    def test_dynamic_scheduling(self):
        """测试动态调度"""
        config = {
            'stages': {
                'test': {
                    'workers': 2,
                    'max_workers': 4,
                    'queue_size': 10
                }
            },
            'scheduler': {
                'backpressure_enabled': True,
                'cpu_threshold': 80
            }
        }
        
        from skill_seekers.cli.parallel_pipeline import DynamicScheduler
        scheduler = DynamicScheduler(config)
        
        # 模拟高 CPU
        scheduler._adjust_workers(90, 50, {})
        
        assert config['stages']['test']['workers'] == 1
```

---

## 9. 实施计划

### 9.1 任务分解

| 任务 | 描述 | 预计时间 | 依赖 |
|------|------|----------|------|
| T1 | 设计管道架构 | 2 小时 | 无 |
| T2 | 实现基础管道框架 | 4 小时 | T1 |
| T3 | 实现任务队列 | 3 小时 | T2 |
| T4 | 实现动态调度器 | 4 小时 | T2 |
| T5 | 实现并行抓取器 | 4 小时 | T3, T4 |
| T6 | 实现背压控制 | 3 小时 | T4 |
| T7 | 集成到 CLI | 2 小时 | T5 |
| T8 | 实现进度监控 | 3 小时 | T4 |
| T9 | 编写单元测试 | 4 小时 | T2, T3, T4, T5 |
| T10 | 性能测试和优化 | 3 小时 | T9 |
| T11 | 编写文档 | 2 小时 | T7 |

**总计**：34 小时（约 4 个工作日）

### 9.2 里程碑

- **M1**（2 天）：完成管道框架（T1-T3）
- **M2**（3 天）：完成调度和控制（T4-T6）
- **M3**（4 天）：完成集成和测试（T7-T11）

---

## 10. 风险评估

| 风险 | 概率 | 影响 | 缓解措施 |
|------|------|------|----------|
| 死锁或竞态条件 | 中 | 高 | 1. 使用线程安全队列<br>2. 超时机制<br>3. 死锁检测 |
| 内存使用过高 | 中 | 中 | 1. 批量处理<br>2. 内存限制<br>3. GC 优化 |
| 性能不达预期 | 低 | 中 | 1. 基准测试<br>2. 性能分析<br>3. 参数调优 |
| 复杂度增加 | 中 | 低 | 1. 清晰的抽象<br>2. 完善的文档<br>3. 渐进式启用 |

---

## 11. 成功指标

### 11.1 功能指标

- ✅ 支持三阶段并行处理
- ✅ 支持动态调度
- ✅ 支持背压控制
- ✅ 支持进度监控
- ✅ 向后兼容串行模式

### 11.2 性能指标

- ✅ 总时间减少 40-60%
- ✅ CPU 利用率 > 70%
- ✅ 内存峰值降低 30%
- ✅ 吞吐量 > 30 页/秒

### 11.3 可靠性指标

- ✅ 阶段故障隔离
- ✅ 数据不丢失
- ✅ 优雅降级

---

**文档版本**：1.0  
**创建日期**：2025-12-18  
**最后更新**：2025-12-18  
**状态**：待实施