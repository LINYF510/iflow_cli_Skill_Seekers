# 细粒度权限控制

## 📋 产品需求文档（PRD）

### 1. 背景和动机

**现状问题**：
- 所有用户拥有相同权限
- 无法限制敏感操作
- 缺乏操作审计
- 不支持多团队协作

**用户痛点**：
```
场景描述：
- 企业环境多团队使用
- 需要限制某些用户只能查看
- 需要管理员权限管理配置
- 无法追踪谁做了什么操作

用户期望：
- 基于角色的权限控制
- 细粒度的操作权限
- 完整的操作审计
- 支持单点登录
```

**业务价值**：
- 企业级安全
- 满足合规要求
- 支持多团队协作
- 完整的审计追踪

---

### 2. 目标用户和场景

**目标用户**：
- 企业用户
- 多团队组织
- 需要权限控制的系统
- 合规要求高的组织

**核心场景**：

#### 场景 1：角色权限管理
```
用户操作：
1. 管理员创建角色
2. 分配权限到角色
3. 分配角色给用户
4. 用户获得相应权限

预期结果：
- 权限与角色分离
- 灵活的权限组合
- 易于管理
```

#### 场景 2：操作审计
```
用户操作：
1. 用户执行操作
2. 系统记录审计日志
3. 管理员查看操作历史
4. 追踪问题原因

预期结果：
- 完整的操作记录
- 可追溯的审计链
- 合规性支持
```

#### 场景 3：单点登录
```
用户操作：
1. 用户通过企业 SSO 登录
2. 系统自动获取用户信息
3. 映射到内部角色
4. 获得相应权限

预期结果：
- 无缝登录体验
- 统一身份管理
- 减少密码管理
```

---

### 3. 功能需求

#### 3.1 核心功能

**FR-1：RBAC 模型**
- **描述**：基于角色的访问控制
- **优先级**：P0
- **实现方式**：
  - 用户、角色、权限三层模型
  - 权限继承
  - 动态权限检查

**FR-2：权限管理**
- **描述**：细粒度的权限控制
- **优先级**：P0
- **实现方式**：
  - 资源级权限
  - 操作级权限
  - 权限组合

**FR-3：认证系统**
- **描述**：用户身份认证
- **优先级**：P0
- **实现方式**：
  - 本地认证
  - SSO 集成
  - JWT Token

#### 3.2 高级功能

**FR-4：审计日志**
- **描述**：完整的操作审计
- **优先级**：P1
- **实现方式**：
  - 操作记录
  - 查询接口
  - 报告生成

**FR-5：权限缓存**
- **描述**：高性能权限检查
- **优先级**：P1
- **实现方式**：
  - Redis 缓存
  - 权限预计算
  - 失效策略

---

### 4. 非功能需求

**NFR-1：安全性**
- 权限检查不能绕过
- 安全的会话管理
- 防止权限提升

**NFR-2：性能**
- 权限检查 < 10ms
- 支持高并发
- 缓存命中率 > 95%

**NFR-3：可扩展性**
- 支持动态权限
- 支持权限继承
- 支持自定义权限

**NFR-4：兼容性**
- 向后兼容
- 不影响现有功能
- 可选启用

---

### 5. 成功指标

| 指标 | 当前 | 目标 | 测量方法 |
|------|------|------|----------|
| 安全性 | 无 | 企业级 | 权限覆盖率 |
| 权限检查延迟 | N/A | < 10ms | 平均响应时间 |
| 审计完整性 | 0% | 100% | 操作记录率 |
| 管理效率 | 低 | 提升 300% | 权限管理时间 |
| 合规性 | 不支持 | 通过 | 审计要求满足度 |

---

## 🏗️ 技术设计文档（TDD）

### 1. 架构设计

#### 1.1 整体架构

```
┌─────────────────────────────────────────────────────────┐
│                    RBAC System                           │
├─────────────────────────────────────────────────────────┤
│  ┌──────────────┐      ┌──────────────┐                │
│  │ Auth         │─────>│ Permission   │                │
│  │ Service      │      │ Manager      │                │
│  └──────┬───────┘      └──────┬───────┘                │
│         │                     │                         │
│         ├─> Authentication   ├─> RBAC Engine         │
│         │   - Local/SSO      │   - Role Check         │
│         │   - JWT Token      │   - Permission Cache   │
│         │                     │                       │
│         ├─> Authorization    ├─> Policy Engine       │
│         │   - Access Control │   - Rule Evaluation   │
│         │   - Permission     │   - Dynamic Rules      │
│         │                     │                       │
│         └─> Audit Logger     └─> Audit Store         │
│             - Operation Log      │   - Query            │
│             - Access Log         │   - Retention        │
└─────────────────────────────────────────────────────────┘
```

#### 1.2 组件说明

**AuthService（认证服务）**
- 职责：用户身份认证
- 关键功能：
  - 用户登录
  - Token 管理
  - SSO 集成

**PermissionManager（权限管理器）**
- 职责：权限检查和管理
- 关键功能：
  - 权限验证
  - 角色管理
  - 权限缓存

---

### 2. 数据模型

#### 2.1 核心数据结构

```python
from dataclasses import dataclass
from typing import List, Dict, Optional, Set
from datetime import datetime
from enum import Enum

class Permission(Enum):
    """权限枚举"""
    # 抓取权限
    SCRAPE_READ = "scrape:read"
    SCRAPE_WRITE = "scrape:write"
    SCRAPE_DELETE = "scrape:delete"
    
    # 配置权限
    CONFIG_READ = "config:read"
    CONFIG_WRITE = "config:write"
    
    # 管理权限
    USER_MANAGE = "user:manage"
    ROLE_MANAGE = "role:manage"
    SYSTEM_ADMIN = "system:admin"

@dataclass
class User:
    """用户"""
    id: str
    username: str
    email: str
    roles: List[str]
    created_at: datetime
    last_login: Optional[datetime] = None
    active: bool = True
    attributes: Dict[str, str] = None

@dataclass
class Role:
    """角色"""
    id: str
    name: str
    description: str
    permissions: Set[Permission]
    created_at: datetime
    updated_at: datetime
    parent_roles: List[str] = None  # 角色继承

@dataclass
class AuditLog:
    """审计日志"""
    id: str
    user_id: str
    action: str
    resource: str
    result: str  # success, failure
    timestamp: datetime
    ip_address: str
    user_agent: str
    details: Dict[str, str] = None

@dataclass
class Policy:
    """权限策略"""
    id: str
    name: str
    description: str
    rules: List[str]  # 规则表达式
    effect: str  # allow, deny
    priority: int
```

#### 2.2 权限配置

```yaml
# .iflow/rbac.yml

rbac:
  enabled: true
  
  # 默认角色
  default_roles:
    - viewer
    - operator
    - admin
  
  # 角色定义
  roles:
    viewer:
      name: "查看者"
      description: "只读权限"
      permissions:
        - "scrape:read"
        - "config:read"
    
    operator:
      name: "操作员"
      description: "操作权限"
      permissions:
        - "scrape:read"
        - "scrape:write"
        - "config:read"
      inherits:
        - viewer
    
    admin:
      name: "管理员"
      description: "管理权限"
      permissions:
        - "user:manage"
        - "role:manage"
        - "system:admin"
      inherits:
        - operator
  
  # 权限策略
  policies:
    - name: "时间限制"
      rules:
        - "time.hour >= 9"
        - "time.hour <= 18"
      effect: "allow"
      priority: 1
    
    - name: "IP 白名单"
      rules:
        - "ip.address in ['192.168.1.0/24', '10.0.0.0/8']"
      effect: "allow"
      priority: 2
```

---

### 3. 接口设计

#### 3.1 核心接口

```python
from abc import ABC, abstractmethod
from typing import Optional, List

class AuthProvider(ABC):
    """认证提供者接口"""
    
    @abstractmethod
    def authenticate(self, username: str, password: str) -> Optional[User]:
        """用户认证"""
        pass
    
    @abstractmethod
    def get_user(self, user_id: str) -> Optional[User]:
        """获取用户信息"""
        pass

class PermissionChecker(ABC):
    """权限检查器接口"""
    
    @abstractmethod
    def has_permission(self, user: User, permission: Permission) -> bool:
        """检查权限"""
        pass
    
    @abstractmethod
    def has_any_permission(self, user: User, permissions: List[Permission]) -> bool:
        """检查任意权限"""
        pass

class AuditLogger(ABC):
    """审计日志接口"""
    
    @abstractmethod
    def log(self, audit_log: AuditLog) -> None:
        """记录审计日志"""
        pass
    
    @abstractmethod
    def query(self, filters: Dict) -> List[AuditLog]:
        """查询审计日志"""
        pass
```

---

### 4. 核心算法

#### 4.1 权限检查算法

```python
from typing import Set, List
from functools import lru_cache

class RBACEngine:
    """RBAC 引擎"""
    
    def __init__(self, role_store: 'RoleStore', policy_engine: 'PolicyEngine'):
        self.role_store = role_store
        self.policy_engine = policy_engine
        self._permission_cache = {}
    
    def has_permission(self, user: User, permission: Permission, 
                      context: Dict = None) -> bool:
        """检查用户权限"""
        # 1. 检查用户是否激活
        if not user.active:
            return False
        
        # 2. 获取用户所有权限
        permissions = self._get_user_permissions(user)
        
        # 3. 直接权限检查
        if permission in permissions:
            # 4. 策略评估
            return self.policy_engine.evaluate(user, permission, context)
        
        return False
    
    @lru_cache(maxsize=1000)
    def _get_user_permissions(self, user: User) -> Set[Permission]:
        """获取用户所有权限（带缓存）"""
        permissions = set()
        visited_roles = set()
        
        # 递归获取角色权限
        for role_id in user.roles:
            self._collect_role_permissions(
                role_id, permissions, visited_roles
            )
        
        return permissions
    
    def _collect_role_permissions(self, role_id: str, 
                                 permissions: Set[Permission],
                                 visited_roles: Set[str]):
        """递归收集角色权限"""
        if role_id in visited_roles:
            return
        
        visited_roles.add(role_id)
        role = self.role_store.get_role(role_id)
        
        if not role:
            return
        
        # 添加角色权限
        permissions.update(role.permissions)
        
        # 递归处理继承的角色
        for parent_role_id in role.parent_roles or []:
            self._collect_role_permissions(
                parent_role_id, permissions, visited_roles
            )

class PolicyEngine:
    """策略引擎"""
    
    def __init__(self, policies: List[Policy]):
        self.policies = sorted(policies, key=lambda p: p.priority)
    
    def evaluate(self, user: User, permission: Permission, 
                 context: Dict = None) -> bool:
        """评估策略"""
        context = context or {}
        context.update({
            'user': user,
            'permission': permission,
            'time': datetime.now()
        })
        
        # 默认允许
        result = True
        
        for policy in self.policies:
            if self._match_rules(policy.rules, context):
                result = policy.effect == 'allow'
                # 高优先级策略覆盖低优先级
                break
        
        return result
    
    def _match_rules(self, rules: List[str], context: Dict) -> bool:
        """匹配规则"""
        import re
        
        for rule in rules:
            if not self._evaluate_rule(rule, context):
                return False
        
        return True
    
    def _evaluate_rule(self, rule: str, context: Dict) -> bool:
        """评估单个规则"""
        # 简单的规则评估器
        # 实际实现应该使用更强大的表达式引擎
        
        # 时间规则
        if rule.startswith("time.hour"):
            import re
            match = re.match(r"time\.hour\s*([><=]+)\s*(\d+)", rule)
            if match:
                op, value = match.groups()
                hour = context['time'].hour
                if op == '>=':
                    return hour >= int(value)
                elif op == '<=':
                    return hour <= int(value)
        
        # IP 规则
        if rule.startswith("ip.address"):
            import ipaddress
            match = re.match(r"ip\.address\s+in\s+\[(.+)\]", rule)
            if match:
                networks = [n.strip() for n in match.group(1).split(',')]
                user_ip = context.get('ip_address', '')
                for network in networks:
                    try:
                        if ipaddress.ip_address(user_ip) in ipaddress.ip_network(network):
                            return True
                    except:
                        pass
                return False
        
        return True
```

---

### 5. 关键代码实现

#### 5.1 认证服务

```python
# src/skill_seekers/rbac/auth_service.py

import jwt
import bcrypt
from datetime import datetime, timedelta
from typing import Optional, Dict

class AuthService:
    """认证服务"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.secret_key = config['jwt']['secret_key']
        self.token_expiry = config['jwt'].get('expiry_hours', 24)
        self.user_store = UserStore(config['database'])
    
    def login(self, username: str, password: str) -> Optional[Dict]:
        """用户登录"""
        # 获取用户
        user = self.user_store.get_user_by_username(username)
        if not user or not user.active:
            return None
        
        # 验证密码
        if not self._verify_password(password, user.password_hash):
            return None
        
        # 生成 Token
        token = self._generate_token(user)
        
        # 更新最后登录时间
        self.user_store.update_last_login(user.id)
        
        return {
            'access_token': token,
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'roles': user.roles
            }
        }
    
    def verify_token(self, token: str) -> Optional[User]:
        """验证 Token"""
        try:
            payload = jwt.decode(
                token,
                self.secret_key,
                algorithms=['HS256']
            )
            
            user_id = payload.get('user_id')
            if not user_id:
                return None
            
            user = self.user_store.get_user(user_id)
            return user if user and user.active else None
            
        except jwt.InvalidTokenError:
            return None
    
    def _generate_token(self, user: User) -> str:
        """生成 JWT Token"""
        payload = {
            'user_id': user.id,
            'username': user.username,
            'roles': user.roles,
            'exp': datetime.utcnow() + timedelta(hours=self.token_expiry),
            'iat': datetime.utcnow()
        }
        
        return jwt.encode(payload, self.secret_key, algorithm='HS256')
    
    def _verify_password(self, password: str, password_hash: str) -> bool:
        """验证密码"""
        return bcrypt.checkpw(password.encode('utf-8'), password_hash.encode('utf-8'))
    
    def hash_password(self, password: str) -> str:
        """哈希密码"""
        salt = bcrypt.gensalt()
        return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')

class SSOProvider:
    """SSO 提供者"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.provider_type = config.get('type', 'saml')
    
    def authenticate(self, sso_response: Dict) -> Optional[User]:
        """SSO 认证"""
        if self.provider_type == 'saml':
            return self._saml_authenticate(sso_response)
        elif self.provider_type == 'oidc':
            return self._oidc_authenticate(sso_response)
        
        return None
    
    def _saml_authenticate(self, response: Dict) -> Optional[User]:
        """SAML 认证"""
        # 实现 SAML 认证逻辑
        pass
    
    def _oidc_authenticate(self, response: Dict) -> Optional[User]:
        """OIDC 认证"""
        # 实现 OIDC 认证逻辑
        pass
```

#### 5.2 权限装饰器

```python
# src/skill_seekers/rbac/decorators.py

import functools
from typing import List, Optional
from fastapi import HTTPException, Depends
from .auth_service import AuthService
from .permission_manager import PermissionManager

def require_permission(permission: Permission):
    """权限装饰器"""
    def decorator(func):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            # 获取当前用户
            current_user = kwargs.get('current_user')
            if not current_user:
                raise HTTPException(status_code=401, detail="未认证")
            
            # 检查权限
            permission_manager = PermissionManager()
            if not permission_manager.has_permission(current_user, permission):
                raise HTTPException(status_code=403, detail="权限不足")
            
            return await func(*args, **kwargs)
        return wrapper
    return decorator

def require_any_permission(permissions: List[Permission]):
    """需要任意权限装饰器"""
    def decorator(func):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            current_user = kwargs.get('current_user')
            if not current_user:
                raise HTTPException(status_code=401, detail="未认证")
            
            permission_manager = PermissionManager()
            if not permission_manager.has_any_permission(current_user, permissions):
                raise HTTPException(status_code=403, detail="权限不足")
            
            return await func(*args, **kwargs)
        return wrapper
    return decorator

def get_current_user(auth_service: AuthService = Depends()):
    """获取当前用户依赖"""
    from fastapi import Request
    
    async def dependency(request: Request):
        token = request.headers.get('Authorization')
        if not token:
            raise HTTPException(status_code=401, detail="缺少认证信息")
        
        # 移除 Bearer 前缀
        if token.startswith('Bearer '):
            token = token[7:]
        
        user = auth_service.verify_token(token)
        if not user:
            raise HTTPException(status_code=401, detail="无效的认证信息")
        
        return user
    
    return dependency
```

---

## 6. 集成到现有系统

### 6.1 修改 CLI 命令

```python
# src/skill_seekers/cli/main.py

from .rbac.auth_service import AuthService
from .rbac.decorators import require_permission, get_current_user

# 认证依赖
auth_service = AuthService(load_config('.iflow/rbac.yml'))
get_user = get_current_user(auth_service)

@cli.command()
@click.option('--username', prompt=True, help='用户名')
@click.option('--password', prompt=True, hide_input=True, help='密码')
def login(username, password):
    """用户登录"""
    result = auth_service.login(username, password)
    
    if result:
        print(f"✅ 登录成功")
        print(f"Token: {result['access_token']}")
        print(f"用户: {result['user']['username']}")
        print(f"角色: {', '.join(result['user']['roles'])}")
    else:
        print("❌ 登录失败")

@cli.command()
@click.option('--config', required=True, help='配置文件路径')
@require_permission(Permission.SCRAPE_WRITE)
def scrape(config):
    """抓取文档（需要权限）"""
    # 原有抓取逻辑
    pass

@cli.command()
@require_permission(Permission.USER_MANAGE)
def users():
    """用户管理（需要权限）"""
    # 用户管理逻辑
    pass
```

### 6.2 FastAPI 集成

```python
# src/skill_seekers/api/server.py

from fastapi import FastAPI, Depends, HTTPException
from .rbac.decorators import require_permission, get_current_user
from .rbac.models import User, Permission

app = FastAPI()

@app.post("/api/v1/scrape")
@require_permission(Permission.SCRAPE_WRITE)
async def start_scraping(
    config: dict,
    current_user: User = Depends(get_current_user)
):
    """开始抓取"""
    # 实现抓取逻辑
    pass

@app.get("/api/v1/users")
@require_permission(Permission.USER_MANAGE)
async def list_users(
    current_user: User = Depends(get_current_user)
):
    """列出用户"""
    # 实现用户列表逻辑
    pass

@app.get("/api/v1/me")
async def get_current_user_info(
    current_user: User = Depends(get_current_user)
):
    """获取当前用户信息"""
    return {
        "id": current_user.id,
        "username": current_user.username,
        "email": current_user.email,
        "roles": current_user.roles
    }
```

---

## 7. 配置示例

### 7.1 基础配置

```yaml
# .iflow/rbac.yml

rbac:
  enabled: true
  
  # JWT 配置
  jwt:
    secret_key: "${JWT_SECRET_KEY}"  # 环境变量
    expiry_hours: 24
    algorithm: "HS256"
  
  # 数据库配置
  database:
    type: "sqlite"  # sqlite, postgresql, mysql
    connection_string: "sqlite:///rbac.db"
  
  # SSO 配置
  sso:
    enabled: false
    type: "saml"  # saml, oidc
    config:
      # SSO 提供者配置
```

### 7.2 生产配置

```yaml
# .iflow/rbac.yml

rbac:
  enabled: true
  
  jwt:
    secret_key: "${JWT_SECRET_KEY}"
    expiry_hours: 8
    algorithm: "HS256"
  
  database:
    type: "postgresql"
    connection_string: "${DATABASE_URL}"
  
  sso:
    enabled: true
    type: "oidc"
    config:
      issuer: "https://sso.company.com"
      client_id: "${SSO_CLIENT_ID}"
      client_secret: "${SSO_CLIENT_SECRET}"
  
  # 权限缓存
  cache:
    enabled: true
    type: "redis"
    redis:
      host: "localhost"
      port: 6379
      db: 2
    ttl: 300  # 5 分钟
```

---

## 8. 测试用例

### 8.1 单元测试

```python
# tests/test_rbac.py

import pytest
from skill_seekers.rbac.rbac_engine import RBACEngine
from skill_seekers.rbac.models import User, Role, Permission

class TestRBAC:
    """RBAC 测试"""
    
    def test_permission_check(self):
        """测试权限检查"""
        # 创建角色
        viewer_role = Role(
            id="viewer",
            name="Viewer",
            description="Read only",
            permissions={Permission.SCRAPE_READ}
        )
        
        # 创建用户
        user = User(
            id="user1",
            username="testuser",
            email="test@example.com",
            roles=["viewer"]
        )
        
        # 创建 RBAC 引擎
        role_store = MockRoleStore({"viewer": viewer_role})
        engine = RBACEngine(role_store, MockPolicyEngine())
        
        # 测试权限
        assert engine.has_permission(user, Permission.SCRAPE_READ) == True
        assert engine.has_permission(user, Permission.SCRAPE_WRITE) == False
    
    def test_role_inheritance(self):
        """测试角色继承"""
        # 创建角色
        viewer_role = Role(
            id="viewer",
            name="Viewer",
            permissions={Permission.SCRAPE_READ}
        )
        
        operator_role = Role(
            id="operator",
            name="Operator",
            permissions={Permission.SCRAPE_WRITE},
            parent_roles=["viewer"]
        )
        
        # 创建用户
        user = User(
            id="user1",
            username="operator",
            email="op@example.com",
            roles=["operator"]
        )
        
        # 测试继承权限
        role_store = MockRoleStore({
            "viewer": viewer_role,
            "operator": operator_role
        })
        engine = RBACEngine(role_store, MockPolicyEngine())
        
        assert engine.has_permission(user, Permission.SCRAPE_READ) == True
        assert engine.has_permission(user, Permission.SCRAPE_WRITE) == True
    
    def test_policy_evaluation(self):
        """测试策略评估"""
        from skill_seekers.rbac.policy_engine import Policy, PolicyEngine
        
        # 创建策略
        policy = Policy(
            id="time_limit",
            name="Time Limit",
            rules=["time.hour >= 9"],
            effect="allow",
            priority=1
        )
        
        engine = PolicyEngine([policy])
        
        # 测试时间在范围内
        user = User(id="user1", username="test", email="test@example.com", roles=[])
        context = {"time": datetime(2023, 1, 1, 10, 0)}  # 10:00
        
        assert engine.evaluate(user, Permission.SCRAPE_READ, context) == True
        
        # 测试时间超出范围
        context = {"time": datetime(2023, 1, 1, 8, 0)}  # 8:00
        assert engine.evaluate(user, Permission.SCRAPE_READ, context) == False
```

---

## 9. 实施计划

### 9.1 任务分解

| 任务 | 描述 | 预计时间 | 依赖 |
|------|------|----------|------|
| T1 | 设计 RBAC 架构 | 2 小时 | 无 |
| T2 | 实现认证服务 | 4 小时 | T1 |
| T3 | 实现 RBAC 引擎 | 4 小时 | T1 |
| T4 | 实现权限管理器 | 3 小时 | T3 |
| T5 | 实现策略引擎 | 3 小时 | T1 |
| T6 | 实现审计日志 | 3 小时 | T1 |
| T7 | 集成到 CLI | 2 小时 | T2, T4 |
| T8 | 集成到 API | 3 小时 | T2, T4 |
| T9 | 实现 SSO 支持 | 4 小时 | T2 |
| T10 | 编写测试 | 4 小时 | T2, T3, T4 |
| T11 | 编写文档 | 2 小时 | T7, T8 |

**总计**：34 小时（约 4 个工作日）

### 9.2 里程碑

- **M1**（2 天）：完成核心功能（T1-T4）
- **M2**（3 天）：完成策略和审计（T5-T7）
- **M3**（4 天）：完成集成和测试（T8-T11）

---

## 10. 风险评估

| 风险 | 概率 | 影响 | 缓解措施 |
|------|------|------|----------|
| 权限绕过 | 低 | 高 | 1. 严格的权限检查<br>2. 代码审查<br>3. 安全测试 |
| 性能影响 | 中 | 中 | 1. 权限缓存<br>2. 优化查询<br>3. 异步检查 |
| 配置复杂 | 中 | 低 | 1. 清晰的文档<br>2. 配置验证<br>3. 默认配置 |
| SSO 集成困难 | 中 | 低 | 1. 标准协议<br>2. 详细文档<br>3. 测试环境 |

---

## 11. 成功指标

### 11.1 功能指标

- ✅ 支持 RBAC 模型
- ✅ 支持细粒度权限
- ✅ 支持角色继承
- ✅ 支持策略引擎
- ✅ 支持 SSO 集成

### 11.2 性能指标

- ✅ 权限检查 < 10ms
- ✅ 缓存命中率 > 95%
- ✅ 支持高并发
- ✅ 审计完整性 100%

### 11.3 安全指标

- ✅ 企业级安全
- ✅ 权限覆盖率 100%
- ✅ 合规性通过
- ✅ 审计追踪完整

---

**文档版本**：1.0  
**创建日期**：2025-12-18  
**最后更新**：2025-12-18  
**状态**：待实施