# 多租户支持

## 📋 产品需求文档（PRD）

### 1. 背景和动机

**现状问题**：
- 单租户架构，无法服务多客户
- 数据混杂，缺乏隔离
- 资源无法按需分配
- 无法提供定制化服务

**用户痛点**：
```
场景描述：
- SaaS 服务商需要为多个客户提供服务
- 每个客户需要独立的数据和配置
- 需要按使用量计费
- 客户要求品牌定制

用户期望：
- 完全的数据隔离
- 独立的配置管理
- 灵活的资源配额
- 白标解决方案
```

**业务价值**：
- 支持规模化运营
- 降低服务成本
- 提高客户满意度
- 开拓企业市场

---

### 2. 目标用户和场景

**目标用户**：
- SaaS 服务提供商
- 大型企业多部门
- MSP（管理服务提供商）
- 需要隔离的团队

**核心场景**：

#### 场景 1：SaaS 服务
```
用户操作：
1. 服务商创建新租户
2. 配置租户资源配额
3. 租户独立使用系统
4. 按使用量计费

预期结果：
- 租户完全隔离
- 资源可控
- 计费准确
```

#### 场景 2：企业多部门
```
用户操作：
1. IT 部门为各部门创建租户
2. 配置部门权限和资源
3. 部门独立管理数据
4. 总部统一监控

预期结果：
- 部门数据隔离
- 权限精细控制
- 统一管理视图
```

#### 场景 3：白标解决方案
```
用户操作：
1. 渠道合作伙伴注册
2. 自定义品牌信息
3. 配置专属域名
4. 独立服务客户

预期结果：
- 品牌完全定制
- 独立客户服务
- 渠道收益分成
```

---

### 3. 功能需求

#### 3.1 核心功能

**FR-1：租户管理**
- **描述**：创建、管理、删除租户
- **优先级**：P0
- **实现方式**：
  - 租户注册
  - 租户配置
  - 租户生命周期

**FR-2：数据隔离**
- **描述**：租户数据完全隔离
- **优先级**：P0
- **实现方式**：
  - 数据库隔离
  - 文件系统隔离
  - 缓存隔离

**FR-3：资源配额**
- **描述**：按租户限制资源使用
- **优先级**：P0
- **实现方式**：
  - 配额定义
  - 使用监控
  - 超限处理

#### 3.2 高级功能

**FR-4：自定义域名**
- **描述**：租户使用独立域名
- **优先级**：P1
- **实现方式**：
  - 域名映射
  - SSL 证书
  - 路由规则

**FR-5：品牌定制**
- **描述**：租户自定义界面品牌
- **优先级**：P1
- **实现方式**：
  - Logo 设置
  - 主题配置
  - 邮件模板

---

### 4. 非功能需求

**NFR-1：安全性**
- 租户数据 100% 隔离
- 防止数据泄露
- 安全的认证机制

**NFR-2：性能**
- 租户间性能隔离
- 支持大量并发租户
- 资源使用优化

**NFR-3：可扩展性**
- 支持 1000+ 租户
- 水平扩展能力
- 弹性资源分配

**NFR-4：可用性**
- 单租户故障不影响其他
- 高可用架构
- 快速故障恢复

---

### 5. 成功指标

| 指标 | 当前 | 目标 | 测量方法 |
|------|------|------|----------|
| 支持租户数 | 1 | 1000+ | 系统配置 |
| 数据隔离性 | 无 | 100% | 安全审计 |
| 资源利用率 | 低 | 提升 80% | 监控指标 |
| 租户满意度 | N/A | > 4.5/5 | 用户反馈 |
| 运营成本 | 高 | 降低 50% | 成本分析 |

---

## 🏗️ 技术设计文档（TDD）

### 1. 架构设计

#### 1.1 整体架构

```
┌─────────────────────────────────────────────────────────┐
│                Multi-Tenancy Architecture                 │
├─────────────────────────────────────────────────────────┤
│  ┌──────────────┐      ┌──────────────┐                │
│  │ Gateway      │─────>│ Tenant       │                │
│  │ (Load Balancer)│    │ Router       │                │
│  └──────┬───────┘      └──────┬───────┘                │
│         │                     │                         │
│         ├─> Tenant A         ├─> Tenant Manager       │
│         │   - Database       │   - Provisioning       │
│         │   - Storage        │   - Configuration     │
│         │   - Cache          │   - Billing           │
│         │                     │                       │
│         ├─> Tenant B         ├─> Resource Monitor     │
│         │   - Database       │   - Quota Tracking     │
│         │   - Storage        │   - Usage Analytics    │
│         │   - Cache          │                       │
│         │                     │                       │
│         └─> Tenant N         └─> Isolation Manager    │
│             - Resources          │   - Data Isolation   │
│             - Config            │   - Network Isolation│
└─────────────────────────────────────────────────────────┘
```

#### 1.2 组件说明

**TenantRouter（租户路由器）**
- 职责：识别和路由租户请求
- 关键功能：
  - 租户识别
  - 请求路由
  - 上下文注入

**TenantManager（租户管理器）**
- 职责：管理租户生命周期
- 关键功能：
  - 租户创建
  - 配置管理
  - 资源分配

---

### 2. 数据模型

#### 2.1 核心数据结构

```python
from dataclasses import dataclass
from typing import List, Dict, Optional, Any
from datetime import datetime
from enum import Enum

class TenantStatus(Enum):
    """租户状态"""
    ACTIVE = "active"
    SUSPENDED = "suspended"
    DELETED = "deleted"
    PENDING = "pending"

class TenantTier(Enum):
    """租户等级"""
    BASIC = "basic"
    PROFESSIONAL = "professional"
    ENTERPRISE = "enterprise"

@dataclass
class Tenant:
    """租户"""
    id: str
    name: str
    domain: str
    tier: TenantTier
    status: TenantStatus
    created_at: datetime
    updated_at: datetime
    
    # 配置信息
    config: Dict[str, Any]
    
    # 资源配额
    quotas: Dict[str, int]
    
    # 品牌定制
    branding: Dict[str, str]
    
    # 计费信息
    billing: Dict[str, Any]

@dataclass
class ResourceQuota:
    """资源配额"""
    tenant_id: str
    resource_type: str  # pages, storage, api_calls
    limit: int
    used: int
    reset_at: datetime

@dataclass
class TenantUsage:
    """租户使用统计"""
    tenant_id: str
    date: datetime
    metrics: Dict[str, int]  # pages_scraped, storage_used, api_calls
    cost: float

@dataclass
class TenantConfig:
    """租户配置"""
    tenant_id: str
    key: str
    value: Any
    category: str  # system, user, billing
```

#### 2.2 租户配置

```yaml
# tenants/example-tenant/config.yml

tenant:
  id: "tenant-123"
  name: "Example Company"
  domain: "example.skillseekers.com"
  tier: "professional"
  
  # 资源配额
  quotas:
    max_pages_per_month: 10000
    max_storage_gb: 100
    max_api_calls_per_day: 1000
    max_concurrent_jobs: 5
  
  # 品牌定制
  branding:
    logo_url: "https://example.com/logo.png"
    primary_color: "#007bff"
    company_name: "Example Company"
    support_email: "support@example.com"
  
  # 功能开关
  features:
    advanced_scraping: true
    api_access: true
    priority_support: true
    custom_selectors: false
  
  # 计费配置
  billing:
    plan: "professional"
    monthly_fee: 99.99
    overage_rate:
      pages: 0.01
      storage: 0.10
      api_calls: 0.001
```

---

### 3. 接口设计

#### 3.1 核心接口

```python
from abc import ABC, abstractmethod
from typing import List, Optional, Dict, Any

class TenantRepository(ABC):
    """租户仓库接口"""
    
    @abstractmethod
    def create_tenant(self, tenant: Tenant) -> bool:
        """创建租户"""
        pass
    
    @abstractmethod
    def get_tenant(self, tenant_id: str) -> Optional[Tenant]:
        """获取租户"""
        pass
    
    @abstractmethod
    def update_tenant(self, tenant: Tenant) -> bool:
        """更新租户"""
        pass
    
    @abstractmethod
    def delete_tenant(self, tenant_id: str) -> bool:
        """删除租户"""
        pass

class TenantRouter(ABC):
    """租户路由器接口"""
    
    @abstractmethod
    def resolve_tenant(self, request: Any) -> Optional[str]:
        """解析租户 ID"""
        pass
    
    @abstractmethod
    def route_request(self, tenant_id: str, request: Any) -> Any:
        """路由请求"""
        pass

class ResourceMonitor(ABC):
    """资源监控接口"""
    
    @abstractmethod
    def check_quota(self, tenant_id: str, resource: str, amount: int) -> bool:
        """检查配额"""
        pass
    
    @abstractmethod
    def record_usage(self, tenant_id: str, resource: str, amount: int) -> None:
        """记录使用量"""
        pass
```

---

### 4. 核心算法

#### 4.1 租户识别算法

```python
import re
from typing import Optional
from urllib.parse import urlparse

class TenantResolver:
    """租户解析器"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.domain_patterns = config.get('domain_patterns', [])
        self.header_name = config.get('header_name', 'X-Tenant-ID')
        self.subdomain_pattern = re.compile(r'^([a-zA-Z0-9-]+)\.' + 
                                          re.escape(config.get('base_domain', 'skillseekers.com')))
    
    def resolve_tenant(self, request) -> Optional[str]:
        """解析租户 ID"""
        # 方法 1：从 Host 头解析子域名
        tenant_id = self._resolve_from_subdomain(request)
        if tenant_id:
            return tenant_id
        
        # 方法 2：从自定义域名解析
        tenant_id = self._resolve_from_custom_domain(request)
        if tenant_id:
            return tenant_id
        
        # 方法 3：从 Header 解析
        tenant_id = self._resolve_from_header(request)
        if tenant_id:
            return tenant_id
        
        # 方法 4：从路径解析（API 路径）
        tenant_id = self._resolve_from_path(request)
        if tenant_id:
            return tenant_id
        
        return None
    
    def _resolve_from_subdomain(self, request) -> Optional[str]:
        """从子域名解析"""
        host = request.headers.get('Host', '')
        match = self.subdomain_pattern.match(host)
        
        if match:
            subdomain = match.group(1)
            # 验证子域名是否有效
            if self._is_valid_tenant_id(subdomain):
                return subdomain
        
        return None
    
    def _resolve_from_custom_domain(self, request) -> Optional[str]:
        """从自定义域名解析"""
        host = request.headers.get('Host', '')
        
        # 查询域名映射表
        from .tenant_repository import TenantRepository
        repo = TenantRepository()
        tenant = repo.get_by_domain(host)
        
        return tenant.id if tenant else None
    
    def _resolve_from_header(self, request) -> Optional[str]:
        """从 Header 解析"""
        tenant_id = request.headers.get(self.header_name)
        
        if tenant_id and self._is_valid_tenant_id(tenant_id):
            return tenant_id
        
        return None
    
    def _resolve_from_path(self, request) -> Optional[str]:
        """从路径解析"""
        path = request.path
        
        # 匹配 /tenant/{tenant_id}/... 模式
        match = re.match(r'^/tenant/([a-zA-Z0-9-]+)/', path)
        
        if match:
            tenant_id = match.group(1)
            if self._is_valid_tenant_id(tenant_id):
                return tenant_id
        
        return None
    
    def _is_valid_tenant_id(self, tenant_id: str) -> bool:
        """验证租户 ID 是否有效"""
        # 检查格式
        if not re.match(r'^[a-zA-Z0-9-]+$', tenant_id):
            return False
        
        # 检查长度
        if len(tenant_id) < 3 or len(tenant_id) > 50:
            return False
        
        # 检查是否为保留词
        reserved_words = ['www', 'api', 'admin', 'app', 'mail']
        if tenant_id.lower() in reserved_words:
            return False
        
        return True
```

---

### 5. 关键代码实现

#### 5.1 租户中间件

```python
# src/skill_seekers/multitenancy/middleware.py

from fastapi import Request, HTTPException
from starlette.middleware.base import BaseHTTPMiddleware
from typing import Optional

class TenantMiddleware(BaseHTTPMiddleware):
    """租户中间件"""
    
    def __init__(self, app, tenant_resolver, tenant_manager):
        super().__init__(app)
        self.tenant_resolver = tenant_resolver
        self.tenant_manager = tenant_manager
    
    async def dispatch(self, request: Request, call_next):
        # 解析租户 ID
        tenant_id = self.tenant_resolver.resolve_tenant(request)
        
        if not tenant_id:
            raise HTTPException(status_code=400, detail="无法识别租户")
        
        # 获取租户信息
        tenant = self.tenant_manager.get_tenant(tenant_id)
        
        if not tenant:
            raise HTTPException(status_code=404, detail="租户不存在")
        
        # 检查租户状态
        if tenant.status != TenantStatus.ACTIVE:
            raise HTTPException(status_code=403, detail="租户已停用")
        
        # 注入租户上下文
        request.state.tenant = tenant
        request.state.tenant_id = tenant_id
        
        # 设置数据库连接
        self._setup_tenant_db(request, tenant)
        
        # 设置缓存前缀
        self._setup_cache_prefix(request, tenant)
        
        # 处理请求
        response = await call_next(request)
        
        # 记录使用量
        self._record_usage(request, tenant)
        
        return response
    
    def _setup_tenant_db(self, request: Request, tenant: Tenant):
        """设置租户数据库连接"""
        # 根据租户配置设置数据库连接
        if tenant.config.get('database', {}).get('isolated', False):
            # 使用独立数据库
            db_url = tenant.config['database']['url']
            request.state.db = create_tenant_db_connection(db_url)
        else:
            # 使用共享数据库，添加租户过滤
            request.state.db = create_shared_db_connection()
            request.state.tenant_filter = tenant.id
    
    def _setup_cache_prefix(self, request: Request, tenant: Tenant):
        """设置缓存前缀"""
        request.state.cache_prefix = f"tenant:{tenant.id}:"
    
    def _record_usage(self, request: Request, tenant: Tenant):
        """记录使用量"""
        # 根据请求类型记录使用量
        if request.url.path.startswith('/api/v1/scrape'):
            # 记录抓取请求
            self.tenant_manager.record_usage(
                tenant.id,
                'api_calls',
                1
            )
```

#### 5.2 数据库隔离

```python
# src/skill_seekers/multitenancy/database.py

from sqlalchemy import create_engine, MetaData
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.ext.declarative import declarative_base
from typing import Optional
import threading

class TenantDatabaseManager:
    """租户数据库管理器"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.engines = {}
        self.session_factories = {}
        self._lock = threading.Lock()
    
    def get_engine(self, tenant_id: str) -> Engine:
        """获取租户数据库引擎"""
        with self._lock:
            if tenant_id not in self.engines:
                self.engines[tenant_id] = self._create_engine(tenant_id)
            
            return self.engines[tenant_id]
    
    def get_session(self, tenant_id: str) -> Session:
        """获取租户数据库会话"""
        if tenant_id not in self.session_factories:
            engine = self.get_engine(tenant_id)
            self.session_factories[tenant_id] = sessionmaker(
                bind=engine,
                autocommit=False,
                autoflush=False
            )
        
        return self.session_factories[tenant_id]()
    
    def _create_engine(self, tenant_id: str) -> Engine:
        """创建数据库引擎"""
        # 获取租户配置
        tenant = self._get_tenant(tenant_id)
        
        if tenant.config.get('database', {}).get('isolated', False):
            # 独立数据库
            db_url = tenant.config['database']['url']
        else:
            # 共享数据库，使用 schema 隔离
            base_url = self.config['database']['shared_url']
            schema_name = f"tenant_{tenant_id}"
            db_url = f"{base_url}?options=-csearch_path%3D{schema_name}"
        
        return create_engine(
            db_url,
            pool_pre_ping=True,
            pool_recycle=3600,
            echo=self.config.get('debug', False)
        )
    
    def create_tenant_schema(self, tenant_id: str):
        """创建租户 schema"""
        engine = self.get_engine(tenant_id)
        
        with engine.connect() as conn:
            if not self.config['database']['shared']:
                # 独立数据库，创建所有表
                Base.metadata.create_all(conn)
            else:
                # 共享数据库，创建 schema
                schema_name = f"tenant_{tenant_id}"
                conn.execute(f"CREATE SCHEMA IF NOT EXISTS {schema_name}")
                conn.execute(f"SET search_path TO {schema_name}")
                Base.metadata.create_all(conn)
    
    def drop_tenant_schema(self, tenant_id: str):
        """删除租户 schema"""
        if tenant_id in self.engines:
            engine = self.engines[tenant_id]
            
            with engine.connect() as conn:
                if not self.config['database']['shared']:
                    # 独立数据库，删除数据库
                    # 注意：这需要特殊权限
                    pass
                else:
                    # 共享数据库，删除 schema
                    schema_name = f"tenant_{tenant_id}"
                    conn.execute(f"DROP SCHEMA IF EXISTS {schema_name} CASCADE")
            
            # 清理缓存
            del self.engines[tenant_id]
            if tenant_id in self.session_factories:
                del self.session_factories[tenant_id]

# 租户感知的模型基类
class TenantBase:
    """租户感知的模型基类"""
    
    tenant_id = Column(String(50), nullable=False, index=True)
    
    @declared_attr
    def __table_args__(cls):
        return (
            Index(f'idx_{cls.__tablename__}_tenant', 'tenant_id'),
            {'schema': f"tenant_{current_tenant_id()}"}
        )

def current_tenant_id():
    """获取当前租户 ID"""
    # 从请求上下文获取
    try:
        from contextvars import ContextVar
        tenant_ctx: ContextVar[str] = ContextVar('tenant_id')
        return tenant_ctx.get()
    except:
        return 'default'
```

#### 5.3 资源配额管理

```python
# src/skill_seekers/multitenancy/quota.py

from typing import Dict, Optional
import redis
from datetime import datetime, timedelta

class QuotaManager:
    """配额管理器"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.redis_client = redis.Redis(
            host=config['redis']['host'],
            port=config['redis']['port'],
            db=config['redis'].get('db', 0)
        )
    
    def check_quota(self, tenant_id: str, resource: str, amount: int = 1) -> bool:
        """检查配额"""
        # 获取租户配额
        quota = self._get_quota(tenant_id, resource)
        if not quota:
            return True
        
        # 获取当前使用量
        current_usage = self._get_usage(tenant_id, resource)
        
        # 检查是否超限
        return current_usage + amount <= quota
    
    def consume_quota(self, tenant_id: str, resource: str, amount: int = 1) -> bool:
        """消费配额"""
        if not self.check_quota(tenant_id, resource, amount):
            return False
        
        # 记录使用量
        key = f"quota:{tenant_id}:{resource}"
        self.redis_client.incrby(key, amount)
        self.redis_client.expire(key, self._get_ttl(resource))
        
        return True
    
    def _get_quota(self, tenant_id: str, resource: str) -> Optional[int]:
        """获取配额限制"""
        # 从数据库或缓存获取
        tenant = self._get_tenant(tenant_id)
        if tenant and tenant.quotas:
            return tenant.quotas.get(f"max_{resource}")
        return None
    
    def _get_usage(self, tenant_id: str, resource: str) -> int:
        """获取当前使用量"""
        key = f"quota:{tenant_id}:{resource}"
        usage = self.redis_client.get(key)
        return int(usage) if usage else 0
    
    def _get_ttl(self, resource: str) -> int:
        """获取过期时间"""
        ttl_map = {
            'api_calls': 86400,  # 1 天
            'pages': 2592000,    # 30 天
            'storage': -1        # 永不过期
        }
        return ttl_map.get(resource, 86400)
    
    def reset_quota(self, tenant_id: str, resource: str):
        """重置配额"""
        key = f"quota:{tenant_id}:{resource}"
        self.redis_client.delete(key)
    
    def get_quota_status(self, tenant_id: str) -> Dict[str, Dict]:
        """获取配额状态"""
        quotas = {}
        
        # 获取所有资源类型
        resources = ['api_calls', 'pages', 'storage']
        
        for resource in resources:
            limit = self._get_quota(tenant_id, resource)
            used = self._get_usage(tenant_id, resource)
            
            quotas[resource] = {
                'limit': limit,
                'used': used,
                'remaining': (limit - used) if limit else None,
                'percentage': (used / limit * 100) if limit else None
            }
        
        return quotas

# 配额检查装饰器
def require_quota(resource: str, amount: int = 1):
    """配额检查装饰器"""
    def decorator(func):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            # 获取租户 ID
            request = kwargs.get('request')
            tenant_id = getattr(request.state, 'tenant_id', None)
            
            if not tenant_id:
                raise HTTPException(status_code=400, detail="缺少租户信息")
            
            # 检查配额
            quota_manager = QuotaManager(current_app.config)
            if not quota_manager.consume_quota(tenant_id, resource, amount):
                raise HTTPException(
                    status_code=429,
                    detail=f"配额不足: {resource}"
                )
            
            try:
                return await func(*args, **kwargs)
            except:
                # 发生异常，回滚配额
                quota_manager.redis_client.decrby(
                    f"quota:{tenant_id}:{resource}",
                    amount
                )
                raise
        
        return wrapper
    return decorator
```

---

## 6. 集成到现有系统

### 6.1 修改 CLI 命令

```python
# src/skill_seekers/cli/main.py

from .multitenancy.tenant_manager import TenantManager
from .multitenancy.middleware import TenantMiddleware

# 租户管理命令
@cli.group()
def tenant():
    """租户管理"""
    pass

@tenant.command()
@click.option('--name', required=True, help='租户名称')
@click.option('--domain', required=True, help='租户域名')
@click.option('--tier', default='basic', help='租户等级')
def create(name, domain, tier):
    """创建租户"""
    manager = TenantManager()
    
    tenant = manager.create_tenant({
        'name': name,
        'domain': domain,
        'tier': tier
    })
    
    if tenant:
        print(f"✅ 租户创建成功: {tenant.id}")
        print(f"域名: {tenant.domain}")
        print(f"等级: {tenant.tier.value}")
    else:
        print("❌ 租户创建失败")

@tenant.command()
@click.argument('tenant_id')
def info(tenant_id):
    """查看租户信息"""
    manager = TenantManager()
    tenant = manager.get_tenant(tenant_id)
    
    if tenant:
        print(f"租户 ID: {tenant.id}")
        print(f"名称: {tenant.name}")
        print(f"域名: {tenant.domain}")
        print(f"等级: {tenant.tier.value}")
        print(f"状态: {tenant.status.value}")
        print("\n资源配额:")
        for resource, quota in tenant.quotas.items():
            print(f"  {resource}: {quota}")
    else:
        print("❌ 租户不存在")

# 修改抓取命令支持租户
@cli.command()
@click.option('--config', required=True, help='配置文件路径')
@click.option('--tenant', help='租户 ID（多租户模式）')
def scrape(config, tenant):
    """抓取文档"""
    if tenant:
        # 多租户模式
        os.environ['TENANT_ID'] = tenant
        print(f"使用租户: {tenant}")
    
    # 原有抓取逻辑
    pass
```

---

## 7. 配置示例

### 7.1 基础配置

```yaml
# .iflow/multitenancy.yml

multitenancy:
  enabled: true
  
  # 域名配置
  base_domain: "skillseekers.com"
  domain_patterns:
    - "{tenant}.skillseekers.com"
    - "{tenant}.example.com"
  
  # 数据库配置
  database:
    mode: "shared"  # shared, isolated
    shared_url: "postgresql://user:pass@localhost/skillseekers"
    
    # 独立数据库模板
    isolated_template: "postgresql://user:pass@localhost/skillseekers_{tenant}"
  
  # Redis 配置
  redis:
    host: "localhost"
    port: 6379
    db: 0
  
  # 默认配额
  default_quotas:
    basic:
      max_pages_per_month: 1000
      max_storage_gb: 10
      max_api_calls_per_day: 100
      max_concurrent_jobs: 1
    
    professional:
      max_pages_per_month: 10000
      max_storage_gb: 100
      max_api_calls_per_day: 1000
      max_concurrent_jobs: 5
    
    enterprise:
      max_pages_per_month: 100000
      max_storage_gb: 1000
      max_api_calls_per_day: 10000
      max_concurrent_jobs: 20
```

---

## 8. 测试用例

### 8.1 单元测试

```python
# tests/test_multitenancy.py

import pytest
from skill_seekers.multitenancy.tenant_resolver import TenantResolver

class TestMultiTenancy:
    """多租户测试"""
    
    def test_tenant_resolution_from_subdomain(self):
        """测试从子域名解析租户"""
        config = {
            'base_domain': 'skillseekers.com',
            'domain_patterns': ['{tenant}.skillseekers.com']
        }
        
        resolver = TenantResolver(config)
        
        # 模拟请求
        class MockRequest:
            def __init__(self, host):
                self.headers = {'Host': host}
                self.path = '/'
        
        # 测试有效子域名
        request = MockRequest('acme.skillseekers.com')
        tenant_id = resolver.resolve_tenant(request)
        assert tenant_id == 'acme'
        
        # 测试无效子域名
        request = MockRequest('www.skillseekers.com')
        tenant_id = resolver.resolve_tenant(request)
        assert tenant_id is None
    
    def test_quota_checking(self):
        """测试配额检查"""
        from skill_seekers.multitenancy.quota import QuotaManager
        
        config = {
            'redis': {
                'host': 'localhost',
                'port': 6379,
                'db': 1
            }
        }
        
        manager = QuotaManager(config)
        
        # 设置配额
        manager._set_quota('tenant1', 'api_calls', 10)
        
        # 测试配额检查
        assert manager.check_quota('tenant1', 'api_calls', 5) == True
        
        # 消费配额
        assert manager.consume_quota('tenant1', 'api_calls', 5) == True
        assert manager._get_usage('tenant1', 'api_calls') == 5
        
        # 测试超限
        assert manager.consume_quota('tenant1', 'api_calls', 6) == False
```

---

## 9. 实施计划

### 9.1 任务分解

| 任务 | 描述 | 预计时间 | 依赖 |
|------|------|----------|------|
| T1 | 设计多租户架构 | 2 小时 | 无 |
| T2 | 实现租户管理器 | 4 小时 | T1 |
| T3 | 实现租户解析器 | 3 小时 | T1 |
| T4 | 实现数据库隔离 | 5 小时 | T1 |
| T5 | 实现配额管理 | 4 小时 | T1 |
| T6 | 实现中间件 | 3 小时 | T2, T3 |
| T7 | 集成到 CLI | 2 小时 | T6 |
| T8 | 实现品牌定制 | 3 小时 | T2 |
| T9 | 编写测试 | 4 小时 | T2, T3, T4 |
| T10 | 性能优化 | 3 小时 | T9 |
| T11 | 文档和部署 | 2 小时 | T10 |

**总计**：35 小时（约 4-5 个工作日）

### 9.2 里程碑

- **M1**（2 天）：完成核心功能（T1-T4）
- **M2**（3 天）：完成配额和中间件（T5-T7）
- **M3**（4-5 天）：完成优化和文档（T8-T11）

---

## 10. 风险评估

| 风险 | 概率 | 影响 | 缓解措施 |
|------|------|------|----------|
| 数据泄露 | 低 | 高 | 1. 严格隔离<br>2. 加密存储<br>3. 审计日志 |
| 性能影响 | 中 | 中 | 1. 连接池<br>2. 缓存优化<br>3. 资源监控 |
| 运维复杂 | 中 | 中 | 1. 自动化工具<br>2. 监控告警<br>3. 文档完善 |
| 租户迁移 | 低 | 低 | 1. 迁移工具<br>2. 数据备份<br>3. 回滚方案 |

---

## 11. 成功指标

### 11.1 功能指标

- ✅ 支持 1000+ 租户
- ✅ 数据 100% 隔离
- ✅ 资源配额管理
- ✅ 自定义域名
- ✅ 品牌定制

### 11.2 性能指标

- ✅ 租户间性能隔离
- ✅ 支持高并发
- ✅ 快速租户切换
- ✅ 资源利用率 > 80%

### 11.3 业务指标

- ✅ 运营成本降低 50%
- ✅ 租户满意度 > 4.5/5
- ✅ 快速租户开通
- ✅ 灵活的计费模式

---

**文档版本**：1.0  
**创建日期**：2025-12-18  
**最后更新**：2025-12-18  
**状态**：待实施