# 断点续传和恢复机制

## 📋 产品需求文档（PRD）

### 1. 背景和动机

**现状问题**：
- 大型文档抓取需要 30-45 分钟，一旦中断就要重新开始
- 当前只有简单的检查点机制（每 1000 页保存一次）
- 网络故障、系统崩溃、用户中断都会导致进度丢失
- 无法从任意位置恢复，只能从最近的检查点开始

**用户痛点**：
```
场景 1：用户抓取 Godot 文档（40K 页面）
- 已抓取 25,000 页（耗时 2 小时）
- 网络突然中断
- 结果：所有进度丢失，需要重新开始

场景 2：开发者测试配置
- 抓取 10,000 页后发现配置错误
- 想要从第 5,000 页重新开始
- 结果：无法实现，必须全部重新抓取
```

**业务价值**：
- 节省用户时间（避免重复抓取）
- 提升系统可靠性（99.9% 数据安全）
- 降低资源浪费（网络流量、CPU）
- 改善用户体验（可中断、可恢复）

---

### 2. 目标用户和场景

**目标用户**：
- 抓取大型文档的用户（>5000 页）
- 网络不稳定的用户
- 需要频繁测试配置的开发者
- 分布式环境的企业用户

**核心场景**：

#### 场景 1：自动恢复（最常见）
```
用户操作：
1. 运行：skill-seekers scrape --config configs/godot.json
2. 抓取进行中（已完成 15,000/40,000 页）
3. 网络中断或 Ctrl+C
4. 重新运行相同命令
5. 系统自动检测到检查点
6. 提示：发现检查点，是否恢复？(Y/n)
7. 用户确认，从 15,000 页继续

预期结果：
- 无需重新抓取已完成的 15,000 页
- 节省 ~20 分钟时间
- 数据完整性 100%
```

#### 场景 2：手动恢复（高级用户）
```
用户操作：
1. 查看可用检查点：skill-seekers checkpoint list
2. 输出：
   - checkpoint_20231218_143022 (15,000 pages)
   - checkpoint_20231218_142015 (10,000 pages)
   - checkpoint_20231218_141008 (5,000 pages)
3. 选择恢复点：skill-seekers scrape --resume checkpoint_20231218_142015
4. 从 10,000 页继续抓取

预期结果：
- 灵活选择恢复点
- 支持回退到早期状态
```

#### 场景 3：分布式恢复（企业用户）
```
场景：
- 5 个工作节点并行抓取
- 节点 3 崩溃
- 其他节点继续工作
- 节点 3 重启后自动恢复任务

预期结果：
- 零数据丢失
- 自动任务重分配
- 无需人工干预
```

---

### 3. 功能需求

#### 3.1 核心功能

**FR-1：持续检查点保存**
- **描述**：抓取过程中自动保存进度
- **频率**：可配置（默认每 1000 页或每 5 分钟）
- **内容**：
  - 已抓取的页面列表
  - 当前队列状态
  - 配置快照
  - 元数据（时间戳、进度百分比）
- **存储**：本地磁盘 + 可选数据库

**FR-2：自动恢复检测**
- **描述**：启动时自动检测可恢复的检查点
- **触发条件**：
  - 相同配置文件
  - 相同输出目录
  - 检查点未过期（默认 7 天）
- **用户交互**：
  ```
  ✓ 发现检查点（15,000/40,000 页，38%）
  ⏱  保存时间：2 小时前
  📊 估计剩余时间：3 小时
  
  是否从检查点恢复？(Y/n):
  ```

**FR-3：手动恢复控制**
- **描述**：用户可以手动选择恢复点
- **命令**：
  ```bash
  # 列出检查点
  skill-seekers checkpoint list --config configs/godot.json
  
  # 恢复到指定检查点
  skill-seekers scrape --config configs/godot.json --resume <checkpoint_id>
  
  # 强制重新开始
  skill-seekers scrape --config configs/godot.json --fresh
  
  # 清理检查点
  skill-seekers checkpoint clean --older-than 7d
  ```

**FR-4：部分恢复和修复**
- **描述**：检查点损坏时尝试部分恢复
- **策略**：
  - 验证检查点完整性
  - 跳过损坏的页面
  - 记录无法恢复的数据
  - 继续抓取剩余内容

**FR-5：进度可视化**
- **描述**：实时显示恢复进度
- **信息**：
  ```
  🔄 恢复检查点...
  ✓ 加载状态：15,000 页已完成
  ✓ 验证数据：14,987 页有效，13 页需重新抓取
  ✓ 重建队列：25,000 页待抓取
  ⏱  预计节省时间：22 分钟
  
  🚀 继续抓取...
  ```

#### 3.2 高级功能

**FR-6：增量检查点**
- **描述**：只保存变化的部分，减少 I/O
- **实现**：
  - 第一次保存完整状态
  - 后续只保存增量（新抓取的页面）
  - 恢复时合并所有增量

**FR-7：压缩存储**
- **描述**：压缩检查点文件，节省磁盘空间
- **算法**：gzip 或 zstd
- **压缩率**：预期 70-80%

**FR-8：分布式检查点**
- **描述**：支持分布式环境的检查点同步
- **存储**：Redis 或共享文件系统
- **一致性**：使用分布式锁

---

### 4. 非功能需求

**NFR-1：性能**
- 检查点保存时间 < 1 秒
- 恢复加载时间 < 5 秒
- 对抓取速度的影响 < 5%

**NFR-2：可靠性**
- 检查点数据完整性 99.99%
- 恢复成功率 > 99%
- 支持并发写入（多进程）

**NFR-3：可扩展性**
- 支持 100K+ 页面的检查点
- 支持 10+ 并发抓取任务
- 检查点文件大小 < 100MB

**NFR-4：兼容性**
- 向后兼容现有配置
- 支持所有抓取模式（文档/GitHub/PDF/统一）
- 跨平台（Windows/Linux/macOS）

---

### 5. 成功指标

| 指标 | 当前 | 目标 | 测量方法 |
|------|------|------|----------|
| 数据丢失率 | 5% | 0% | 统计中断后数据丢失次数 |
| 恢复成功率 | N/A | 99%+ | 统计恢复成功/失败次数 |
| 时间节省 | 0 | 60-90% | 对比重新抓取 vs 恢复时间 |
| 用户满意度 | N/A | 4.5/5 | 用户调查 |
| 磁盘空间使用 | N/A | <5% | 检查点大小 / 输出大小 |

---

## 🏗️ 技术设计文档（TDD）

### 1. 架构设计

#### 1.1 整体架构

```
┌─────────────────────────────────────────────────────┐
│                  Scraper Process                     │
├─────────────────────────────────────────────────────┤
│                                                      │
│  ┌──────────────┐         ┌──────────────┐         │
│  │   Scraper    │────────>│  Checkpoint  │         │
│  │   Engine     │         │   Manager    │         │
│  └──────────────┘         └──────────────┘         │
│         │                         │                 │
│         │                         ▼                 │
│         │                  ┌──────────────┐        │
│         │                  │  State Store │        │
│         │                  │  (Disk/Redis)│        │
│         │                  └──────────────┘        │
│         │                         │                 │
│         ▼                         │                 │
│  ┌──────────────┐                │                 │
│  │   Recovery   │<───────────────┘                 │
│  │   Engine     │                                  │
│  └──────────────┘                                  │
│                                                      │
└─────────────────────────────────────────────────────┘
```

#### 1.2 组件说明

**Checkpoint Manager（检查点管理器）**
- 负责检查点的创建、保存、加载
- 管理检查点生命周期
- 提供查询和清理接口

**State Store（状态存储）**
- 本地存储：JSON 文件 + SQLite
- 分布式存储：Redis + PostgreSQL
- 支持事务和原子操作

**Recovery Engine（恢复引擎）**
- 检测可恢复的检查点
- 验证检查点完整性
- 重建抓取状态

---

### 2. 数据模型

#### 2.1 检查点数据结构

```python
from dataclasses import dataclass
from typing import List, Dict, Optional
from datetime import datetime
from enum import Enum

class CheckpointStatus(Enum):
    """检查点状态"""
    ACTIVE = "active"        # 正在使用
    COMPLETED = "completed"  # 已完成
    FAILED = "failed"        # 失败
    EXPIRED = "expired"      # 过期

@dataclass
class PageState:
    """单个页面的状态"""
    url: str
    status: str  # pending, fetched, processed, failed
    retry_count: int
    last_attempt: datetime
    content_hash: Optional[str]
    error: Optional[str]

@dataclass
class Checkpoint:
    """检查点数据结构"""
    
    # 元数据
    id: str                          # 唯一标识
    timestamp: datetime              # 创建时间
    version: str                     # 检查点格式版本
    
    # 配置信息
    config_path: str                 # 配置文件路径
    config_hash: str                 # 配置文件哈希
    output_dir: str                  # 输出目录
    
    # 进度信息
    total_pages: int                 # 总页面数
    completed_pages: int             # 已完成页面数
    failed_pages: int                # 失败页面数
    progress_percentage: float       # 进度百分比
    
    # 状态信息
    status: CheckpointStatus         # 检查点状态
    pages: List[PageState]           # 所有页面状态
    queue: List[str]                 # 待处理队列
    
    # 统计信息
    start_time: datetime             # 开始时间
    elapsed_time: float              # 已用时间（秒）
    estimated_remaining: float       # 预计剩余时间（秒）
    
    # 资源使用
    memory_usage: int                # 内存使用（字节）
    disk_usage: int                  # 磁盘使用（字节）
    network_bytes: int               # 网络流量（字节）
    
    # 错误信息
    errors: List[Dict]               # 错误列表
    warnings: List[Dict]             # 警告列表
    
    # 扩展字段
    metadata: Dict                   # 自定义元数据
```

#### 2.2 存储格式

**本地存储（JSON + SQLite）**

```
output/
└── godot_data/
    ├── checkpoint/
    │   ├── checkpoint_20231218_143022.json      # 检查点数据
    │   ├── checkpoint_20231218_143022.json.gz   # 压缩版本
    │   └── checkpoint_20231218_143022.db        # SQLite 索引
    └── pages/
        ├── page_0001.json
        ├── page_0002.json
        └── ...
```

**检查点 JSON 格式**：
```json
{
  "id": "checkpoint_20231218_143022",
  "timestamp": "2023-12-18T14:30:22.123456",
  "version": "1.0",
  "config_path": "configs/godot.json",
  "config_hash": "sha256:abc123...",
  "output_dir": "output/godot_data",
  "total_pages": 40000,
  "completed_pages": 15000,
  "failed_pages": 13,
  "progress_percentage": 37.5,
  "status": "active",
  "pages": [
    {
      "url": "https://docs.godotengine.org/page1",
      "status": "processed",
      "retry_count": 0,
      "last_attempt": "2023-12-18T14:25:00",
      "content_hash": "sha256:def456...",
      "error": null
    }
  ],
  "queue": [
    "https://docs.godotengine.org/page15001",
    "https://docs.godotengine.org/page15002"
  ],
  "start_time": "2023-12-18T12:00:00",
  "elapsed_time": 9022.5,
  "estimated_remaining": 14400.0,
  "memory_usage": 125829120,
  "disk_usage": 2147483648,
  "network_bytes": 524288000,
  "errors": [],
  "warnings": [],
  "metadata": {}
}
```

---

### 3. 接口设计

#### 3.1 CheckpointManager 接口

```python
from abc import ABC, abstractmethod
from typing import Optional, List
from pathlib import Path

class CheckpointManager(ABC):
    """检查点管理器接口"""
    
    @abstractmethod
    def create_checkpoint(
        self,
        config_path: str,
        output_dir: str,
        state: Dict
    ) -> Checkpoint:
        """创建新检查点"""
        pass
    
    @abstractmethod
    def save_checkpoint(self, checkpoint: Checkpoint) -> bool:
        """保存检查点"""
        pass
    
    @abstractmethod
    def load_checkpoint(self, checkpoint_id: str) -> Optional[Checkpoint]:
        """加载检查点"""
        pass
    
    @abstractmethod
    def list_checkpoints(
        self,
        config_path: Optional[str] = None,
        status: Optional[CheckpointStatus] = None
    ) -> List[Checkpoint]:
        """列出检查点"""
        pass
    
    @abstractmethod
    def delete_checkpoint(self, checkpoint_id: str) -> bool:
        """删除检查点"""
        pass
    
    @abstractmethod
    def cleanup_checkpoints(
        self,
        older_than_days: int = 7,
        keep_completed: bool = False
    ) -> int:
        """清理旧检查点"""
        pass
    
    @abstractmethod
    def verify_checkpoint(self, checkpoint_id: str) -> bool:
        """验证检查点完整性"""
        pass
```

#### 3.2 RecoveryEngine 接口

```python
class RecoveryEngine(ABC):
    """恢复引擎接口"""
    
    @abstractmethod
    def detect_checkpoint(
        self,
        config_path: str,
        output_dir: str
    ) -> Optional[Checkpoint]:
        """检测可恢复的检查点"""
        pass
    
    @abstractmethod
    def recover_state(
        self,
        checkpoint: Checkpoint
    ) -> Dict:
        """恢复抓取状态"""
        pass
    
    @abstractmethod
    def validate_recovery(
        self,
        checkpoint: Checkpoint,
        recovered_state: Dict
    ) -> bool:
        """验证恢复结果"""
        pass
    
    @abstractmethod
    def repair_checkpoint(
        self,
        checkpoint: Checkpoint
    ) -> Optional[Checkpoint]:
        """修复损坏的检查点"""
        pass
```

---

### 4. 核心算法

#### 4.1 增量检查点算法

```python
class IncrementalCheckpoint:
    """增量检查点实现"""
    
    def __init__(self):
        self.base_checkpoint: Optional[Checkpoint] = None
        self.increments: List[Dict] = []
    
    def save_increment(self, new_pages: List[PageState]) -> None:
        """保存增量数据"""
        increment = {
            'timestamp': datetime.now(),
            'pages': new_pages,
            'sequence': len(self.increments)
        }
        self.increments.append(increment)
        
        # 每 10 个增量合并一次
        if len(self.increments) >= 10:
            self._merge_increments()
    
    def _merge_increments(self) -> None:
        """合并增量到基础检查点"""
        if not self.base_checkpoint:
            return
        
        # 合并所有增量
        for increment in self.increments:
            for page in increment['pages']:
                self.base_checkpoint.pages.append(page)
        
        # 清空增量
        self.increments.clear()
        
        # 保存新的基础检查点
        self._save_base_checkpoint()
    
    def recover(self) -> Checkpoint:
        """恢复完整检查点"""
        if not self.base_checkpoint:
            raise ValueError("No base checkpoint found")
        
        # 应用所有增量
        checkpoint = deepcopy(self.base_checkpoint)
        for increment in self.increments:
            for page in increment['pages']:
                checkpoint.pages.append(page)
        
        return checkpoint
```

#### 4.2 检查点压缩算法

```python
import gzip
import json
from typing import Dict

class CheckpointCompressor:
    """检查点压缩器"""
    
    def compress(self, checkpoint: Checkpoint) -> bytes:
        """压缩检查点"""
        # 转换为 JSON
        data = self._to_dict(checkpoint)
        json_str = json.dumps(data, separators=(',', ':'))
        
        # gzip 压缩
        compressed = gzip.compress(
            json_str.encode('utf-8'),
            compresslevel=6
        )
        
        return compressed
    
    def decompress(self, compressed_data: bytes) -> Checkpoint:
        """解压检查点"""
        # gzip 解压
        json_str = gzip.decompress(compressed_data).decode('utf-8')
        
        # 解析 JSON
        data = json.loads(json_str)
        
        # 转换为对象
        return self._from_dict(data)
    
    def _to_dict(self, checkpoint: Checkpoint) -> Dict:
        """转换为字典（优化存储）"""
        return {
            'id': checkpoint.id,
            'ts': checkpoint.timestamp.isoformat(),
            'v': checkpoint.version,
            'cfg': checkpoint.config_hash,  # 只存哈希
            'out': checkpoint.output_dir,
            'tot': checkpoint.total_pages,
            'cmp': checkpoint.completed_pages,
            'prg': checkpoint.progress_percentage,
            'sts': checkpoint.status.value,
            # pages 使用压缩格式
            'pgs': self._compress_pages(checkpoint.pages),
            'que': checkpoint.queue,
            # 其他字段...
        }
    
    def _compress_pages(self, pages: List[PageState]) -> List:
        """压缩页面状态（去重、编码）"""
        # 只存储必要信息
        compressed = []
        for page in pages:
            compressed.append([
                page.url,
                page.status[0],  # 只存首字母
                page.retry_count,
                page.content_hash[:8] if page.content_hash else None  # 短哈希
            ])
        return compressed
```

#### 4.3 恢复验证算法

```python
class RecoveryValidator:
    """恢复验证器"""
    
    def validate(self, checkpoint: Checkpoint) -> Tuple[bool, List[str]]:
        """验证检查点完整性"""
        errors = []
        
        # 1. 验证元数据
        if not self._validate_metadata(checkpoint):
            errors.append("Invalid metadata")
        
        # 2. 验证配置一致性
        if not self._validate_config(checkpoint):
            errors.append("Config mismatch")
        
        # 3. 验证页面状态
        invalid_pages = self._validate_pages(checkpoint)
        if invalid_pages:
            errors.append(f"{len(invalid_pages)} invalid pages")
        
        # 4. 验证数据完整性
        if not self._validate_data_integrity(checkpoint):
            errors.append("Data integrity check failed")
        
        return len(errors) == 0, errors
    
    def _validate_metadata(self, checkpoint: Checkpoint) -> bool:
        """验证元数据"""
        required_fields = ['id', 'timestamp', 'version', 'config_path']
        return all(hasattr(checkpoint, field) for field in required_fields)
    
    def _validate_config(self, checkpoint: Checkpoint) -> bool:
        """验证配置一致性"""
        # 读取当前配置
        current_config = self._load_config(checkpoint.config_path)
        current_hash = self._hash_config(current_config)
        
        # 对比哈希
        return current_hash == checkpoint.config_hash
    
    def _validate_pages(self, checkpoint: Checkpoint) -> List[PageState]:
        """验证页面状态"""
        invalid = []
        for page in checkpoint.pages:
            if not self._validate_page(page):
                invalid.append(page)
        return invalid
    
    def _validate_page(self, page: PageState) -> bool:
        """验证单个页面"""
        # 检查必需字段
        if not page.url or not page.status:
            return False
        
        # 验证状态值
        valid_statuses = ['pending', 'fetched', 'processed', 'failed']
        if page.status not in valid_statuses:
            return False
        
        # 验证内容哈希（如果存在）
        if page.status == 'processed' and page.content_hash:
            return self._verify_content_hash(page)
        
        return True
    
    def _validate_data_integrity(self, checkpoint: Checkpoint) -> bool:
        """验证数据完整性"""
        # 检查进度一致性
        expected_completed = sum(
            1 for p in checkpoint.pages if p.status == 'processed'
        )
        if expected_completed != checkpoint.completed_pages:
            return False
        
        # 检查队列一致性
        pending_urls = {p.url for p in checkpoint.pages if p.status == 'pending'}
        queue_urls = set(checkpoint.queue)
        if pending_urls != queue_urls:
            return False
        
        return True
```

---

### 5. 关键代码实现

#### 5.1 CheckpointManager 实现

```python
# core/checkpoint/manager.py

import json
import gzip
import sqlite3
from pathlib import Path
from datetime import datetime, timedelta
from typing import Optional, List, Dict
import hashlib

class LocalCheckpointManager(CheckpointManager):
    """本地检查点管理器实现"""
    
    def __init__(self, base_dir: str = "output"):
        self.base_dir = Path(base_dir)
        self.compressor = CheckpointCompressor()
        self.validator = RecoveryValidator()
    
    def create_checkpoint(
        self,
        config_path: str,
        output_dir: str,
        state: Dict
    ) -> Checkpoint:
        """创建新检查点"""
        # 生成检查点 ID
        checkpoint_id = self._generate_id()
        
        # 计算配置哈希
        config_hash = self._hash_file(config_path)
        
        # 创建检查点对象
        checkpoint = Checkpoint(
            id=checkpoint_id,
            timestamp=datetime.now(),
            version="1.0",
            config_path=config_path,
            config_hash=config_hash,
            output_dir=output_dir,
            total_pages=state.get('total_pages', 0),
            completed_pages=state.get('completed_pages', 0),
            failed_pages=state.get('failed_pages', 0),
            progress_percentage=state.get('progress_percentage', 0.0),
            status=CheckpointStatus.ACTIVE,
            pages=state.get('pages', []),
            queue=state.get('queue', []),
            start_time=state.get('start_time', datetime.now()),
            elapsed_time=state.get('elapsed_time', 0.0),
            estimated_remaining=state.get('estimated_remaining', 0.0),
            memory_usage=state.get('memory_usage', 0),
            disk_usage=state.get('disk_usage', 0),
            network_bytes=state.get('network_bytes', 0),
            errors=state.get('errors', []),
            warnings=state.get('warnings', []),
            metadata=state.get('metadata', {})
        )
        
        return checkpoint
    
    def save_checkpoint(self, checkpoint: Checkpoint) -> bool:
        """保存检查点"""
        try:
            # 创建检查点目录
            checkpoint_dir = self._get_checkpoint_dir(checkpoint.output_dir)
            checkpoint_dir.mkdir(parents=True, exist_ok=True)
            
            # 保存 JSON（未压缩）
            json_path = checkpoint_dir / f"{checkpoint.id}.json"
            with open(json_path, 'w', encoding='utf-8') as f:
                json.dump(self._to_dict(checkpoint), f, indent=2)
            
            # 保存压缩版本
            compressed_path = checkpoint_dir / f"{checkpoint.id}.json.gz"
            compressed_data = self.compressor.compress(checkpoint)
            with open(compressed_path, 'wb') as f:
                f.write(compressed_data)
            
            # 更新索引（SQLite）
            self._update_index(checkpoint)
            
            return True
            
        except Exception as e:
            print(f"❌ 保存检查点失败: {e}")
            return False
    
    def load_checkpoint(self, checkpoint_id: str) -> Optional[Checkpoint]:
        """加载检查点"""
        try:
            # 优先加载压缩版本
            checkpoint_path = self._find_checkpoint_file(checkpoint_id)
            if not checkpoint_path:
                return None
            
            # 根据文件类型加载
            if checkpoint_path.suffix == '.gz':
                with open(checkpoint_path, 'rb') as f:
                    compressed_data = f.read()
                checkpoint = self.compressor.decompress(compressed_data)
            else:
                with open(checkpoint_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                checkpoint = self._from_dict(data)
            
            # 验证完整性
            is_valid, errors = self.validator.validate(checkpoint)
            if not is_valid:
                print(f"⚠️  检查点验证失败: {errors}")
                # 尝试修复
                checkpoint = self.validator.repair_checkpoint(checkpoint)
            
            return checkpoint
            
        except Exception as e:
            print(f"❌ 加载检查点失败: {e}")
            return None
    
    def list_checkpoints(
        self,
        config_path: Optional[str] = None,
        status: Optional[CheckpointStatus] = None
    ) -> List[Checkpoint]:
        """列出检查点"""
        checkpoints = []
        
        # 从索引查询
        db_path = self.base_dir / "checkpoints.db"
        if not db_path.exists():
            return checkpoints
        
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # 构建查询
        query = "SELECT checkpoint_id FROM checkpoints WHERE 1=1"
        params = []
        
        if config_path:
            query += " AND config_path = ?"
            params.append(config_path)
        
        if status:
            query += " AND status = ?"
            params.append(status.value)
        
        query += " ORDER BY timestamp DESC"
        
        # 执行查询
        cursor.execute(query, params)
        rows = cursor.fetchall()
        
        # 加载检查点
        for row in rows:
            checkpoint_id = row[0]
            checkpoint = self.load_checkpoint(checkpoint_id)
            if checkpoint:
                checkpoints.append(checkpoint)
        
        conn.close()
        return checkpoints
    
    def delete_checkpoint(self, checkpoint_id: str) -> bool:
        """删除检查点"""
        try:
            # 删除文件
            checkpoint_path = self._find_checkpoint_file(checkpoint_id)
            if checkpoint_path and checkpoint_path.exists():
                checkpoint_path.unlink()
                # 同时删除压缩版本
                compressed_path = checkpoint_path.with_suffix('.json.gz')
                if compressed_path.exists():
                    compressed_path.unlink()
            
            # 从索引删除
            self._remove_from_index(checkpoint_id)
            
            return True
            
        except Exception as e:
            print(f"❌ 删除检查点失败: {e}")
            return False
    
    def cleanup_checkpoints(
        self,
        older_than_days: int = 7,
        keep_completed: bool = False
    ) -> int:
        """清理旧检查点"""
        deleted_count = 0
        cutoff_date = datetime.now() - timedelta(days=older_than_days)
        
        # 列出所有检查点
        all_checkpoints = self.list_checkpoints()
        
        for checkpoint in all_checkpoints:
            # 检查是否应该删除
            should_delete = False
            
            # 检查时间
            if checkpoint.timestamp < cutoff_date:
                # 检查状态
                if checkpoint.status == CheckpointStatus.COMPLETED and keep_completed:
                    continue
                should_delete = True
            
            # 检查状态（过期或失败）
            if checkpoint.status in [CheckpointStatus.EXPIRED, CheckpointStatus.FAILED]:
                should_delete = True
            
            # 删除
            if should_delete:
                if self.delete_checkpoint(checkpoint.id):
                    deleted_count += 1
        
        return deleted_count
    
    def verify_checkpoint(self, checkpoint_id: str) -> bool:
        """验证检查点完整性"""
        checkpoint = self.load_checkpoint(checkpoint_id)
        if not checkpoint:
            return False
        
        is_valid, errors = self.validator.validate(checkpoint)
        if not is_valid:
            print(f"⚠️  检查点验证失败:")
            for error in errors:
                print(f"  - {error}")
        
        return is_valid
    
    # 辅助方法
    
    def _generate_id(self) -> str:
        """生成检查点 ID"""
        return f"checkpoint_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    
    def _hash_file(self, file_path: str) -> str:
        """计算文件哈希"""
        with open(file_path, 'rb') as f:
            return hashlib.sha256(f.read()).hexdigest()
    
    def _get_checkpoint_dir(self, output_dir: str) -> Path:
        """获取检查点目录"""
        return Path(output_dir) / "checkpoint"
    
    def _find_checkpoint_file(self, checkpoint_id: str) -> Optional[Path]:
        """查找检查点文件"""
        # 搜索所有输出目录
        for output_dir in self.base_dir.glob("*_data"):
            checkpoint_dir = output_dir / "checkpoint"
            if not checkpoint_dir.exists():
                continue
            
            # 优先查找压缩版本
            compressed_path = checkpoint_dir / f"{checkpoint_id}.json.gz"
            if compressed_path.exists():
                return compressed_path
            
            # 查找未压缩版本
            json_path = checkpoint_dir / f"{checkpoint_id}.json"
            if json_path.exists():
                return json_path
        
        return None
    
    def _update_index(self, checkpoint: Checkpoint) -> None:
        """更新检查点索引"""
        db_path = self.base_dir / "checkpoints.db"
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # 创建表（如果不存在）
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS checkpoints (
                checkpoint_id TEXT PRIMARY KEY,
                timestamp TEXT,
                config_path TEXT,
                config_hash TEXT,
                output_dir TEXT,
                status TEXT,
                total_pages INTEGER,
                completed_pages INTEGER,
                progress_percentage REAL
            )
        ''')
        
        # 插入或更新
        cursor.execute('''
            INSERT OR REPLACE INTO checkpoints VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            checkpoint.id,
            checkpoint.timestamp.isoformat(),
            checkpoint.config_path,
            checkpoint.config_hash,
            checkpoint.output_dir,
            checkpoint.status.value,
            checkpoint.total_pages,
            checkpoint.completed_pages,
            checkpoint.progress_percentage
        ))
        
        conn.commit()
        conn.close()
    
    def _remove_from_index(self, checkpoint_id: str) -> None:
        """从索引删除"""
        db_path = self.base_dir / "checkpoints.db"
        if not db_path.exists():
            return
        
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute('DELETE FROM checkpoints WHERE checkpoint_id = ?', (checkpoint_id,))
        conn.commit()
        conn.close()
    
    def _to_dict(self, checkpoint: Checkpoint) -> Dict:
        """转换为字典"""
        return {
            'id': checkpoint.id,
            'timestamp': checkpoint.timestamp.isoformat(),
            'version': checkpoint.version,
            'config_path': checkpoint.config_path,
            'config_hash': checkpoint.config_hash,
            'output_dir': checkpoint.output_dir,
            'total_pages': checkpoint.total_pages,
            'completed_pages': checkpoint.completed_pages,
            'failed_pages': checkpoint.failed_pages,
            'progress_percentage': checkpoint.progress_percentage,
            'status': checkpoint.status.value,
            'pages': [self._page_to_dict(p) for p in checkpoint.pages],
            'queue': checkpoint.queue,
            'start_time': checkpoint.start_time.isoformat(),
            'elapsed_time': checkpoint.elapsed_time,
            'estimated_remaining': checkpoint.estimated_remaining,
            'memory_usage': checkpoint.memory_usage,
            'disk_usage': checkpoint.disk_usage,
            'network_bytes': checkpoint.network_bytes,
            'errors': checkpoint.errors,
            'warnings': checkpoint.warnings,
            'metadata': checkpoint.metadata
        }
    
    def _page_to_dict(self, page: PageState) -> Dict:
        """页面状态转字典"""
        return {
            'url': page.url,
            'status': page.status,
            'retry_count': page.retry_count,
            'last_attempt': page.last_attempt.isoformat() if page.last_attempt else None,
            'content_hash': page.content_hash,
            'error': page.error
        }
    
    def _from_dict(self, data: Dict) -> Checkpoint:
        """从字典创建检查点"""
        return Checkpoint(
            id=data['id'],
            timestamp=datetime.fromisoformat(data['timestamp']),
            version=data['version'],
            config_path=data['config_path'],
            config_hash=data['config_hash'],
            output_dir=data['output_dir'],
            total_pages=data['total_pages'],
            completed_pages=data['completed_pages'],
            failed_pages=data['failed_pages'],
            progress_percentage=data['progress_percentage'],
            status=CheckpointStatus(data['status']),
            pages=[self._dict_to_page(p) for p in data['pages']],
            queue=data['queue'],
            start_time=datetime.fromisoformat(data['start_time']),
            elapsed_time=data['elapsed_time'],
            estimated_remaining=data['estimated_remaining'],
            memory_usage=data['memory_usage'],
            disk_usage=data['disk_usage'],
            network_bytes=data['network_bytes'],
            errors=data['errors'],
            warnings=data['warnings'],
            metadata=data['metadata']
        )
    
    def _dict_to_page(self, data: Dict) -> PageState:
        """字典转页面状态"""
        return PageState(
            url=data['url'],
            status=data['status'],
            retry_count=data['retry_count'],
            last_attempt=datetime.fromisoformat(data['last_attempt']) if data['last_attempt'] else None,
            content_hash=data['content_hash'],
            error=data['error']
        )
```

由于字符限制，我将继续在下一条消息中创建更多文档。现在让我先保存这个文档。

