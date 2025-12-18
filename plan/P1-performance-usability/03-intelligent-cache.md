# 智能缓存系统

## 📋 产品需求文档（PRD）

### 1. 背景和动机

**现状问题**：
- 每次抓取都要重新下载所有页面，浪费时间
- 网络不稳定导致重复下载失败
- 大型文档抓取（10000+ 页面）需要数小时
- 无法利用已有的抓取结果

**用户痛点**：
```
场景描述：
- 用户抓取 React 文档（约 2000 页面）
- 第一次抓取耗时 30 分钟
- 稍作配置调整后重新抓取，又需要 30 分钟
- 网络中断后需要从头开始

用户期望：
- 已抓取的页面自动缓存
- 配置调整后只抓取新增或变更页面
- 支持增量更新
- 缓存可跨项目复用
```

**业务价值**：
- 缓存命中率从 50% 提升到 85%
- 重建时间从 20 分钟降到 2 分钟
- 网络流量减少 70%
- 用户体验显著提升

---

### 2. 目标用户和场景

**目标用户**：
- 需要频繁更新技能的开发者
- 网络不稳定的用户
- 处理大型文档的用户
- CI/CD 自动化场景

**核心场景**：

#### 场景 1：增量更新
```
用户操作：
1. 第一次抓取 React 文档（2000 页面）
2. 所有页面缓存到本地
3. React 更新了 10 个页面
4. 用户运行更新命令
5. 系统只下载变更的 10 个页面

预期结果：
- 更新时间从 30 分钟降到 2 分钟
- 网络流量减少 95%
- 技能包始终保持最新
```

#### 场景 2：跨项目复用
```
用户操作：
1. 抓取 React 文档并缓存
2. 创建新的 React Native 技能包
3. 系统复用 React 文档缓存
4. 只抓取 React Native 特有内容

预期结果：
- 避免重复下载相同内容
- 节省时间和带宽
- 支持内容去重
```

#### 场景 3：离线模式
```
用户操作：
1. 在有网络时抓取并缓存文档
2. 网络断开后继续工作
3. 系统使用缓存构建技能包

预期结果：
- 支持离线工作
- 缓存失效时优雅降级
- 自动同步更新
```

---

### 3. 功能需求

#### 3.1 核心功能

**FR-1：多层缓存架构**
- **描述**：内存 + 磁盘 + Redis 三层缓存
- **优先级**：P0
- **实现方式**：
  - L1：内存缓存（最近访问的页面）
  - L2：磁盘缓存（持久化存储）
  - L3：Redis 缓存（分布式共享）

**FR-2：智能失效策略**
- **描述**：基于内容和时间的智能缓存失效
- **优先级**：P0
- **实现方式**：
  - 基于最后修改时间的失效
  - 基于内容哈希的差异检测
  - 支持手动刷新
  - 支持缓存预热

**FR-3：增量构建**
- **描述**：只处理变更的内容
- **优先级**：P0
- **实现方式**：
  - 检测 URL 变更
  - 检测内容变更
  - 智能合并新旧内容
  - 保持引用关系

#### 3.2 高级功能

**FR-4：缓存压缩**
- **描述**：自动压缩缓存内容
- **优先级**：P1
- **实现方式**：
  - GZIP 压缩
  - 差异压缩
  - 自动解压缩

**FR-5：缓存统计**
- **描述**：详细的缓存使用统计
- **优先级**：P1
- **实现方式**：
  - 命中率统计
  - 存储空间统计
  - 性能指标

---

### 4. 非功能需求

**NFR-1：性能**
- 内存缓存访问 < 1ms
- 磁盘缓存访问 < 10ms
- Redis 缓存访问 < 5ms
- 缓存命中率 > 85%

**NFR-2：可靠性**
- 缓存损坏自动恢复
- 支持缓存备份
- 优雅降级

**NFR-3：可扩展性**
- 支持分布式缓存
- 支持缓存分片
- 支持自定义缓存策略

**NFR-4：兼容性**
- 向后兼容现有数据
- 支持缓存迁移
- 不影响现有功能

---

### 5. 成功指标

| 指标 | 当前 | 目标 | 测量方法 |
|------|------|------|----------|
| 缓存命中率 | 50% | 85% | 缓存命中次数 / 总请求次数 |
| 重建时间 | 20 分钟 | 2 分钟 | 从缓存重建的时间 |
| 网络流量 | 100% | 30% | 实际下载量 / 总内容量 |
| 缓存大小 | N/A | < 5GB | 磁盘使用量 |
| 响应时间 | 100ms | 10ms | 平均响应时间 |

---

## 🏗️ 技术设计文档（TDD）

### 1. 架构设计

#### 1.1 整体架构

```
┌─────────────────────────────────────────────────────────┐
│                  Cache System                           │
├─────────────────────────────────────────────────────────┤
│  ┌──────────────┐      ┌──────────────┐                │
│  │ Cache Manager│─────>│ Cache Layers │                │
│  └──────┬───────┘      └──────┬───────┘                │
│         │                     │                         │
│         ├─> L1: Memory        ├─> L1: LRU Cache        │
│         │   - 100MB           │   - Hot Data           │
│         │                     │                         │
│         ├─> L2: Disk          ├─> L2: File System      │
│         │   - 5GB             │   - Compressed         │
│         │                     │                         │
│         ├─> L3: Redis         ├─> L3: Distributed      │
│         │   - Shared          │   - Cross Process      │
│         │                     │                         │
│         └─> Strategies        └─> Storage Backend      │
│             - LRU             │   - Local/Remote       │
│             - TTL             │   - Compressed         │
│             - Size-based      │                         │
└─────────────────────────────────────────────────────────┘
```

#### 1.2 组件说明

**CacheManager（缓存管理器）**
- 职责：统一管理所有缓存层级
- 关键功能：
  - 缓存路由（决定使用哪一层）
  - 缓存策略（LRU、TTL）
  - 缓存同步

**CacheLayer（缓存层）**
- 职责：具体的缓存实现
- 关键功能：
  - 存储和检索
  - 压缩和解压
  - 过期管理

---

### 2. 数据模型

#### 2.1 核心数据结构

```python
from dataclasses import dataclass
from typing import Optional, Dict
from datetime import datetime
from enum import Enum

class CacheLevel(Enum):
    """缓存层级"""
    MEMORY = "memory"
    DISK = "disk"
    REDIS = "redis"

@dataclass
class CacheEntry:
    """缓存条目"""
    key: str
    value: bytes
    created_at: datetime
    last_accessed: datetime
    expires_at: Optional[datetime]
    size: int
    hash: str  # 内容哈希
    metadata: Optional[Dict] = None

@dataclass
class CacheStats:
    """缓存统计"""
    hits: int
    misses: int
    size: int
    count: int
    hit_rate: float
    
    @property
    def hit_rate(self) -> float:
        total = self.hits + self.misses
        return self.hits / total if total > 0 else 0.0
```

#### 2.2 缓存键格式

```
格式：{project}:{type}:{hash}

示例：
- react:page:a1b2c3d4
- react:api:e5f6g7h8
- github:repo:i9j0k1l2
```

---

### 3. 接口设计

#### 3.1 核心接口

```python
from abc import ABC, abstractmethod
from typing import Optional, Any

class CacheBackend(ABC):
    """缓存后端接口"""
    
    @abstractmethod
    def get(self, key: str) -> Optional[CacheEntry]:
        """获取缓存"""
        pass
    
    @abstractmethod
    def set(self, key: str, entry: CacheEntry) -> bool:
        """设置缓存"""
        pass
    
    @abstractmethod
    def delete(self, key: str) -> bool:
        """删除缓存"""
        pass
    
    @abstractmethod
    def clear(self) -> bool:
        """清空缓存"""
        pass

class CacheStrategy(ABC):
    """缓存策略接口"""
    
    @abstractmethod
    def should_cache(self, key: str, value: Any) -> bool:
        """判断是否应该缓存"""
        pass
    
    @abstractmethod
    def get_ttl(self, key: str) -> int:
        """获取过期时间"""
        pass
```

---

### 4. 核心算法

#### 4.1 LRU 缓存实现

```python
from collections import OrderedDict
import time

class LRUCache:
    """LRU 缓存实现"""
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = OrderedDict()
        self.size = 0
    
    def get(self, key: str) -> Optional[Any]:
        """获取缓存值"""
        if key in self.cache:
            # 移动到末尾（最近使用）
            value = self.cache.pop(key)
            self.cache[key] = value
            return value
        return None
    
    def put(self, key: str, value: Any):
        """设置缓存值"""
        if key in self.cache:
            # 更新现有值
            self.cache.pop(key)
        elif len(self.cache) >= self.capacity:
            # 淘汰最久未使用的
            oldest_key = next(iter(self.cache))
            self.size -= len(self.cache[oldest_key])
            del self.cache[oldest_key]
        
        self.cache[key] = value
        self.size += len(value)
    
    def clear(self):
        """清空缓存"""
        self.cache.clear()
        self.size = 0
```

---

### 5. 关键代码实现

#### 5.1 缓存管理器

```python
# src/skill_seekers/cli/cache_manager.py

import hashlib
import gzip
import pickle
from typing import Optional, Dict, List
from datetime import datetime, timedelta
from .utils import logger

class CacheManager:
    """缓存管理器"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.layers = self._init_layers()
        self.stats = {
            CacheLevel.MEMORY: CacheStats(0, 0, 0, 0),
            CacheLevel.DISK: CacheStats(0, 0, 0, 0),
            CacheLevel.REDIS: CacheStats(0, 0, 0, 0)
        }
    
    def _init_layers(self) -> Dict[CacheLevel, CacheBackend]:
        """初始化缓存层"""
        layers = {}
        
        # 内存缓存
        if self.config.get('memory', {}).get('enabled', True):
            layers[CacheLevel.MEMORY] = MemoryCache(
                max_size=self.config.get('memory', {}).get('max_size', 100 * 1024 * 1024)  # 100MB
            )
        
        # 磁盘缓存
        if self.config.get('disk', {}).get('enabled', True):
            layers[CacheLevel.DISK] = DiskCache(
                cache_dir=self.config.get('disk', {}).get('cache_dir', '.iflow/cache'),
                max_size=self.config.get('disk', {}).get('max_size', 5 * 1024 * 1024 * 1024)  # 5GB
            )
        
        # Redis 缓存
        if self.config.get('redis', {}).get('enabled', False):
            layers[CacheLevel.REDIS] = RedisCache(
                host=self.config['redis']['host'],
                port=self.config['redis']['port'],
                db=self.config['redis']['db']
            )
        
        return layers
    
    def get(self, key: str) -> Optional[bytes]:
        """获取缓存（按层级顺序）"""
        for level in [CacheLevel.MEMORY, CacheLevel.DISK, CacheLevel.REDIS]:
            if level not in self.layers:
                continue
            
            entry = self.layers[level].get(key)
            if entry:
                # 更新统计
                self.stats[level].hits += 1
                
                # 将缓存提升到更高层级
                if level != CacheLevel.MEMORY and CacheLevel.MEMORY in self.layers:
                    self._promote_cache(key, entry)
                
                # 更新最后访问时间
                entry.last_accessed = datetime.now()
                
                return entry.value
        
        # 未命中
        for level in self.layers:
            self.stats[level].misses += 1
        
        return None
    
    def set(self, key: str, value: bytes, ttl: Optional[int] = None) -> bool:
        """设置缓存"""
        # 计算内容哈希
        content_hash = hashlib.sha256(value).hexdigest()
        
        # 创建缓存条目
        now = datetime.now()
        expires_at = now + timedelta(seconds=ttl) if ttl else None
        
        entry = CacheEntry(
            key=key,
            value=value,
            created_at=now,
            last_accessed=now,
            expires_at=expires_at,
            size=len(value),
            hash=content_hash
        )
        
        # 存储到所有启用的层级
        success = True
        for level, backend in self.layers.items():
            if not backend.set(key, entry):
                success = False
                logger.error(f"Failed to set cache in {level.value}")
        
        return success
    
    def _promote_cache(self, key: str, entry: CacheEntry):
        """将缓存提升到更高层级"""
        # 提升到内存缓存
        if CacheLevel.MEMORY in self.layers:
            self.layers[CacheLevel.MEMORY].set(key, entry)
    
    def invalidate(self, pattern: str) -> int:
        """批量失效缓存"""
        count = 0
        for backend in self.layers.values():
            count += backend.delete_pattern(pattern)
        return count
    
    def get_stats(self) -> Dict[str, Dict]:
        """获取缓存统计"""
        return {
            level.value: {
                'hits': stats.hits,
                'misses': stats.misses,
                'hit_rate': stats.hit_rate,
                'size': stats.size,
                'count': stats.count
            }
            for level, stats in self.stats.items()
        }


class MemoryCache(CacheBackend):
    """内存缓存实现"""
    
    def __init__(self, max_size: int):
        self.max_size = max_size
        self.cache = LRUCache(max_size)
    
    def get(self, key: str) -> Optional[CacheEntry]:
        data = self.cache.get(key)
        if data:
            return pickle.loads(data)
        return None
    
    def set(self, key: str, entry: CacheEntry) -> bool:
        try:
            data = pickle.dumps(entry)
            self.cache.put(key, data)
            return True
        except Exception as e:
            logger.error(f"Memory cache set error: {e}")
            return False


class DiskCache(CacheBackend):
    """磁盘缓存实现"""
    
    def __init__(self, cache_dir: str, max_size: int):
        self.cache_dir = cache_dir
        self.max_size = max_size
        import os
        os.makedirs(cache_dir, exist_ok=True)
    
    def _get_path(self, key: str) -> str:
        """获取缓存文件路径"""
        import os
        # 使用哈希避免文件名过长
        hash_key = hashlib.md5(key.encode()).hexdigest()
        return os.path.join(self.cache_dir, f"{hash_key}.cache")
    
    def get(self, key: str) -> Optional[CacheEntry]:
        path = self._get_path(key)
        try:
            with open(path, 'rb') as f:
                # 读取压缩数据
                compressed = f.read()
                # 解压缩
                data = gzip.decompress(compressed)
                # 反序列化
                entry = pickle.loads(data)
                
                # 检查过期
                if entry.expires_at and datetime.now() > entry.expires_at:
                    self.delete(key)
                    return None
                
                return entry
        except FileNotFoundError:
            return None
        except Exception as e:
            logger.error(f"Disk cache get error: {e}")
            return None
    
    def set(self, key: str, entry: CacheEntry) -> bool:
        path = self._get_path(key)
        try:
            # 序列化
            data = pickle.dumps(entry)
            # 压缩
            compressed = gzip.compress(data)
            # 写入
            with open(path, 'wb') as f:
                f.write(compressed)
            
            # 检查总大小
            self._cleanup_if_needed()
            
            return True
        except Exception as e:
            logger.error(f"Disk cache set error: {e}")
            return False
    
    def _cleanup_if_needed(self):
        """如果需要，清理缓存"""
        import os
        
        total_size = 0
        files = []
        
        for filename in os.listdir(self.cache_dir):
            if filename.endswith('.cache'):
                path = os.path.join(self.cache_dir, filename)
                size = os.path.getsize(path)
                files.append((path, size, os.path.getmtime(path)))
                total_size += size
        
        if total_size > self.max_size:
            # 按最后修改时间排序，删除最旧的
            files.sort(key=lambda x: x[2])
            
            while total_size > self.max_size * 0.8 and files:
                path, size, _ = files.pop(0)
                os.remove(path)
                total_size -= size


class RedisCache(CacheBackend):
    """Redis 缓存实现"""
    
    def __init__(self, host: str, port: int, db: int):
        import redis
        self.redis = redis.Redis(host=host, port=port, db=db, decode_responses=False)
    
    def get(self, key: str) -> Optional[CacheEntry]:
        try:
            data = self.redis.get(key)
            if data:
                return pickle.loads(data)
            return None
        except Exception as e:
            logger.error(f"Redis cache get error: {e}")
            return None
    
    def set(self, key: str, entry: CacheEntry) -> bool:
        try:
            data = pickle.dumps(entry)
            if entry.expires_at:
                ttl = int((entry.expires_at - datetime.now()).total_seconds())
                return self.redis.setex(key, ttl, data)
            else:
                return self.redis.set(key, data)
        except Exception as e:
            logger.error(f"Redis cache set error: {e}")
            return False
```

---

## 6. 集成到现有系统

### 6.1 修改抓取器

```python
# src/skill_seekers/cli/doc_scraper.py

from .cache_manager import CacheManager

class DocumentationScraper:
    def __init__(self, config):
        self.config = config
        
        # 初始化缓存
        cache_config = self.config.get('cache', {})
        self.cache = CacheManager(cache_config)
    
    def fetch_page(self, url: str) -> Optional[str]:
        """获取页面（带缓存）"""
        # 生成缓存键
        cache_key = f"{self.config['name']}:page:{hashlib.md5(url.encode()).hexdigest()}"
        
        # 尝试从缓存获取
        cached = self.cache.get(cache_key)
        if cached:
            logger.debug(f"Cache hit: {url}")
            return cached.decode('utf-8')
        
        # 缓存未命中，请求网络
        logger.debug(f"Cache miss: {url}")
        response = requests.get(url)
        
        if response.status_code == 200:
            content = response.text
            
            # 存入缓存
            self.cache.set(cache_key, content.encode('utf-8'), ttl=86400)  # 24小时
            
            return content
        
        return None
    
    def build_skill(self):
        """构建技能（支持增量）"""
        # 检查缓存
        cache_key = f"{self.config['name']}:build:latest"
        cached_build = self.cache.get(cache_key)
        
        if cached_build and not self.config.get('force_rebuild', False):
            logger.info("使用缓存构建")
            return json.loads(cached_build.decode('utf-8'))
        
        # 执行构建
        result = self._do_build()
        
        # 缓存结果
        self.cache.set(cache_key, json.dumps(result).encode('utf-8'))
        
        return result
```

---

## 7. 配置示例

### 7.1 基础配置

```yaml
# configs/react.json
{
  "name": "react",
  "cache": {
    "enabled": true,
    "memory": {
      "enabled": true,
      "max_size": "100MB"
    },
    "disk": {
      "enabled": true,
      "cache_dir": ".iflow/cache",
      "max_size": "5GB"
    }
  }
}
```

### 7.2 高级配置

```yaml
# configs/react.json
{
  "name": "react",
  "cache": {
    "enabled": true,
    "memory": {
      "enabled": true,
      "max_size": "100MB"
    },
    "disk": {
      "enabled": true,
      "cache_dir": ".iflow/cache",
      "max_size": "5GB",
      "compression": true
    },
    "redis": {
      "enabled": true,
      "host": "localhost",
      "port": 6379,
      "db": 0
    },
    "strategy": {
      "ttl": 86400,
      "max_age": 604800
    }
  }
}
```

---

## 8. 测试用例

### 8.1 单元测试

```python
# tests/test_cache_manager.py

import pytest
from skill_seekers.cli.cache_manager import CacheManager, MemoryCache, DiskCache

class TestCacheManager:
    """缓存管理器测试"""
    
    def test_memory_cache(self):
        """测试内存缓存"""
        cache = MemoryCache(max_size=1024)
        
        # 设置缓存
        assert cache.set("key1", "value1") == True
        
        # 获取缓存
        result = cache.get("key1")
        assert result.value == b"value1"
    
    def test_lru_eviction(self):
        """测试 LRU 淘汰"""
        cache = MemoryCache(max_size=10)
        
        # 填满缓存
        cache.set("key1", "x" * 5)
        cache.set("key2", "x" * 5)
        
        # 添加新缓存，应该淘汰最旧的
        cache.set("key3", "x" * 5)
        
        assert cache.get("key1") is None
        assert cache.get("key2") is not None
        assert cache.get("key3") is not None
    
    def test_cache_layers(self, tmp_path):
        """测试多层缓存"""
        config = {
            "memory": {
                "enabled": True,
                "max_size": 1024
            },
            "disk": {
                "enabled": True,
                "cache_dir": str(tmp_path / "cache"),
                "max_size": 10240
            }
        }
        
        manager = CacheManager(config)
        
        # 设置缓存
        manager.set("test_key", b"test_value")
        
        # 从内存获取
        value = manager.get("test_key")
        assert value == b"test_value"
        
        # 清空内存缓存
        manager.layers[CacheLevel.MEMORY].clear()
        
        # 应该从磁盘获取
        value = manager.get("test_key")
        assert value == b"test_value"
```

---

## 9. 实施计划

### 9.1 任务分解

| 任务 | 描述 | 预计时间 | 依赖 |
|------|------|----------|------|
| T1 | 设计缓存架构和数据模型 | 2 小时 | 无 |
| T2 | 实现 LRU 内存缓存 | 3 小时 | T1 |
| T3 | 实现磁盘缓存（带压缩） | 4 小时 | T1 |
| T4 | 实现 Redis 缓存 | 3 小时 | T1 |
| T5 | 实现缓存管理器 | 4 小时 | T2, T3, T4 |
| T6 | 集成到抓取器 | 3 小时 | T5 |
| T7 | 实现增量构建 | 4 小时 | T5 |
| T8 | 实现缓存统计 | 2 小时 | T5 |
| T9 | 编写单元测试 | 4 小时 | T2, T3, T4, T5 |
| T10 | 性能测试和优化 | 3 小时 | T9 |
| T11 | 编写文档 | 2 小时 | T6 |

**总计**：34 小时（约 4 个工作日）

### 9.2 里程碑

- **M1**（2 天）：完成缓存层实现（T1-T4）
- **M2**（3 天）：完成管理器和集成（T5-T8）
- **M3**（4 天）：完成测试和优化（T9-T11）

---

## 10. 风险评估

| 风险 | 概率 | 影响 | 缓解措施 |
|------|------|------|----------|
| 缓存一致性 | 中 | 中 | 1. 使用内容哈希验证<br>2. 支持强制刷新<br>3. 版本控制 |
| 缓存占用空间过大 | 中 | 中 | 1. 自动清理机制<br>2. 压缩存储<br>3. 大小限制 |
| 缓存性能退化 | 低 | 低 | 1. LRU 淘汰策略<br>2. 定期碎片整理<br>3. 性能监控 |
| Redis 依赖 | 低 | 低 | 1. 可选依赖<br>2. 降级到本地缓存<br>3. 连接重试 |

---

## 11. 成功指标

### 11.1 功能指标

- ✅ 支持三层缓存（内存/磁盘/Redis）
- ✅ 支持 LRU 淘汰策略
- ✅ 支持缓存压缩
- ✅ 支持增量构建
- ✅ 支持缓存统计

### 11.2 性能指标

- ✅ 缓存命中率 > 85%
- ✅ 内存访问 < 1ms
- ✅ 磁盘访问 < 10ms
- ✅ 重建时间减少 90%

### 11.3 可靠性指标

- ✅ 缓存损坏自动恢复
- ✅ 支持缓存迁移
- ✅ 优雅降级

---

**文档版本**：1.0  
**创建日期**：2025-12-18  
**最后更新**：2025-12-18  
**状态**：待实施