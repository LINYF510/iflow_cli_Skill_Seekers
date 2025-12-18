# 敏感信息保护

## 📋 产品需求文档（PRD）

### 1. 背景和动机

**现状问题**：
- API key 和 token 以明文形式存储在配置文件中
- 敏感信息可能被意外提交到 Git 仓库
- 日志中可能包含完整的 API key
- 缺乏密钥轮换机制，长期使用同一密钥存在风险

**用户痛点**：
```
场景描述：
- 用户在配置文件中填写 GitHub token
- 不小心将配置文件提交到公开仓库
- token 被泄露，导致账号被滥用
- 需要立即撤销 token 并更新所有配置

用户期望：
- 敏感信息自动加密存储
- 即使配置文件泄露也无法获取明文密钥
- 系统自动定期轮换密钥
- 日志中自动脱敏
```

**业务价值**：
- 敏感信息泄露风险从 100% 降到 0%
- 符合安全合规要求（GDPR、SOC 2）
- 增强用户信任
- 降低安全事故成本

---

### 2. 目标用户和场景

**目标用户**：
- 企业用户（需要符合安全合规）
- 多人协作团队（共享配置文件）
- 安全意识高的个人用户

**核心场景**：

#### 场景 1：首次配置加密存储
```
用户操作：
1. 运行 skill-seekers config --encrypt
2. 输入 GitHub token
3. 系统使用主密钥加密 token
4. 加密后的 token 存储在配置文件中
5. 主密钥存储在系统密钥环中

预期结果：
- 配置文件中只有加密后的密文
- 即使配置文件泄露，也无法获取明文
- 用户无需记住主密钥
```

#### 场景 2：自动密钥轮换
```
用户操作：
1. 系统检测到密钥已使用 90 天
2. 自动生成新的 GitHub token（如果 API 支持）
3. 更新配置文件中的加密密钥
4. 撤销旧密钥
5. 发送通知给用户

预期结果：
- 密钥定期轮换，降低泄露风险
- 用户无需手动操作
- 旧密钥自动失效
```

#### 场景 3：日志脱敏
```
用户操作：
1. 系统执行抓取任务
2. 日志记录 API 请求
3. 系统自动检测日志中的敏感信息
4. 将 API key 替换为 ***

预期结果：
- 日志文件中不包含明文密钥
- 调试信息仍然完整
- 符合安全审计要求
```

---

### 3. 功能需求

#### 3.1 核心功能

**FR-1：加密存储**
- **描述**：使用 AES-256 加密敏感信息
- **优先级**：P0
- **实现方式**：
  - 主密钥存储在系统密钥环（macOS Keychain、Windows Credential Manager、Linux Secret Service）
  - 配置文件中只存储加密后的密文
  - 支持多种加密算法（AES-256-GCM 默认）

**FR-2：自动密钥轮换**
- **描述**：定期自动轮换密钥
- **优先级**：P0
- **实现方式**：
  - 默认 90 天轮换一次
  - 支持自动生成新密钥（如果 API 支持）
  - 旧密钥自动撤销
  - 发送轮换通知

**FR-3：日志脱敏**
- **描述**：自动检测并脱敏日志中的敏感信息
- **优先级**：P0
- **实现方式**：
  - 正则表达式匹配 API key、token 等
  - 替换为 `***` 或部分显示（如 `sk-ant-***xyz`）
  - 支持自定义脱敏规则

#### 3.2 高级功能

**FR-4：访问审计**
- **描述**：记录所有密钥访问操作
- **优先级**：P1
- **实现方式**：
  - 记录访问时间、用户、操作类型
  - 支持审计日志导出
  - 异常访问告警

**FR-5：密钥导入导出**
- **描述**：支持安全地导入导出密钥
- **优先级**：P1
- **实现方式**：
  - 导出时使用密码保护
  - 支持多种格式（JSON、YAML）
  - 导入时验证完整性

---

### 4. 非功能需求

**NFR-1：安全性**
- 使用行业标准加密算法（AES-256-GCM）
- 主密钥不存储在文件系统中
- 支持密钥派生（PBKDF2）
- 防止时序攻击

**NFR-2：性能**
- 加密/解密开销 < 10ms
- 不影响正常抓取性能
- 支持批量加密

**NFR-3：兼容性**
- 向后兼容明文配置（自动迁移）
- 支持 Windows、macOS、Linux
- Python 3.10+ 兼容

**NFR-4：易用性**
- 一键加密现有配置
- 透明解密（用户无感知）
- 清晰的错误提示

---

### 5. 成功指标

| 指标 | 当前 | 目标 | 测量方法 |
|------|------|------|----------|
| 敏感信息泄露风险 | 100% | 0% | 配置文件中无明文密钥 |
| 密钥轮换频率 | 从不 | 90 天 | 自动轮换记录 |
| 日志脱敏率 | 0% | 100% | 日志中无明文密钥 |
| 加密开销 | N/A | < 10ms | 加密/解密时间 |
| 用户满意度 | N/A | > 4.5/5 | 用户反馈 |

---

## 🏗️ 技术设计文档（TDD）

### 1. 架构设计

#### 1.1 整体架构

```
┌─────────────────────────────────────────────────────────┐
│                  Secrets Management                      │
├─────────────────────────────────────────────────────────┤
│  ┌──────────────┐      ┌──────────────┐                │
│  │ Secrets      │─────>│ Encryptor    │                │
│  │ Manager      │      │              │                │
│  └──────┬───────┘      └──────┬───────┘                │
│         │                     │                         │
│         ├─> Store/Retrieve    ├─> Encrypt/Decrypt      │
│         │   - Keyring         │   - AES-256-GCM        │
│         │   - Config Files    │   - PBKDF2             │
│         │                     │                         │
│         ├─> Rotation          ├─> Log Sanitizer        │
│         │   - Auto Rotate     │   - Regex Match        │
│         │   - Revoke Old      │   - Replace with ***   │
│         │                     │                         │
│         └─> Audit Logger      └─> Key Derivation       │
│             - Access Log          - Master Key         │
│             - Export              - Derived Keys       │
└─────────────────────────────────────────────────────────┘
```

#### 1.2 组件说明

**SecretsManager（密钥管理器）**
- 职责：统一管理所有敏感信息
- 关键功能：
  - 密钥存储和检索
  - 自动轮换
  - 访问审计

**Encryptor（加密器）**
- 职责：加密和解密敏感信息
- 关键功能：
  - AES-256-GCM 加密
  - PBKDF2 密钥派生
  - 日志脱敏

---

### 2. 数据模型

#### 2.1 核心数据结构

```python
from dataclasses import dataclass
from typing import Optional
from datetime import datetime
from enum import Enum

class SecretType(Enum):
    """密钥类型"""
    API_KEY = "api_key"
    TOKEN = "token"
    PASSWORD = "password"
    PRIVATE_KEY = "private_key"

@dataclass
class EncryptedSecret:
    """加密的密钥"""
    name: str
    type: SecretType
    encrypted_value: str  # Base64 编码的密文
    iv: str  # 初始化向量
    salt: str  # 盐值
    created_at: datetime
    last_rotated: datetime
    rotation_days: int = 90
    
@dataclass
class AuditLog:
    """审计日志"""
    secret_name: str
    operation: str  # access, rotate, create, delete
    user: str
    timestamp: datetime
    success: bool
    error_message: Optional[str] = None
```

#### 2.2 配置格式

**加密前**：
```yaml
# configs/react.json
{
  "name": "react",
  "github_token": "ghp_1234567890abcdefghijklmnopqrstuvwxyz"
}
```

**加密后**：
```yaml
# configs/react.json
{
  "name": "react",
  "github_token": {
    "_encrypted": true,
    "_value": "U2FsdGVkX1+Q...",
    "_iv": "a1b2c3d4...",
    "_salt": "x9y8z7...",
    "_created_at": "2025-12-18T10:00:00Z",
    "_last_rotated": "2025-12-18T10:00:00Z"
  }
}
```

---

### 3. 接口设计

#### 3.1 核心接口

```python
from abc import ABC, abstractmethod
from typing import Optional

class SecretStore(ABC):
    """密钥存储接口"""
    
    @abstractmethod
    def store(self, key: str, value: str) -> bool:
        """存储密钥"""
        pass
    
    @abstractmethod
    def retrieve(self, key: str) -> Optional[str]:
        """检索密钥"""
        pass
    
    @abstractmethod
    def delete(self, key: str) -> bool:
        """删除密钥"""
        pass

class Encryptor(ABC):
    """加密器接口"""
    
    @abstractmethod
    def encrypt(self, plaintext: str, key: bytes) -> tuple[bytes, bytes, bytes]:
        """加密明文，返回 (密文, IV, salt)"""
        pass
    
    @abstractmethod
    def decrypt(self, ciphertext: bytes, key: bytes, iv: bytes, salt: bytes) -> str:
        """解密密文"""
        pass
```

---

### 4. 核心算法

#### 4.1 AES-256-GCM 加密

```python
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2
import os
import base64

def encrypt_secret(plaintext: str, master_key: str) -> tuple[str, str, str]:
    """
    使用 AES-256-GCM 加密密钥
    
    Args:
        plaintext: 明文
        master_key: 主密钥
    
    Returns:
        (密文, IV, salt) 的 Base64 编码
    
    时间复杂度：O(n)，n 为明文长度
    空间复杂度：O(n)
    """
    # 生成随机盐值
    salt = os.urandom(16)
    
    # 使用 PBKDF2 派生密钥
    kdf = PBKDF2(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000
    )
    key = kdf.derive(master_key.encode())
    
    # 生成随机 IV
    iv = os.urandom(12)
    
    # 加密
    aesgcm = AESGCM(key)
    ciphertext = aesgcm.encrypt(iv, plaintext.encode(), None)
    
    # Base64 编码
    return (
        base64.b64encode(ciphertext).decode(),
        base64.b64encode(iv).decode(),
        base64.b64encode(salt).decode()
    )

def decrypt_secret(ciphertext_b64: str, iv_b64: str, salt_b64: str, master_key: str) -> str:
    """
    解密密钥
    
    Args:
        ciphertext_b64: Base64 编码的密文
        iv_b64: Base64 编码的 IV
        salt_b64: Base64 编码的 salt
        master_key: 主密钥
    
    Returns:
        明文
    """
    # Base64 解码
    ciphertext = base64.b64decode(ciphertext_b64)
    iv = base64.b64decode(iv_b64)
    salt = base64.b64decode(salt_b64)
    
    # 派生密钥
    kdf = PBKDF2(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000
    )
    key = kdf.derive(master_key.encode())
    
    # 解密
    aesgcm = AESGCM(key)
    plaintext = aesgcm.decrypt(iv, ciphertext, None)
    
    return plaintext.decode()
```

---

### 5. 关键代码实现

#### 5.1 密钥管理器

```python
# src/skill_seekers/cli/secrets_manager.py

import keyring
import json
from typing import Optional, Dict
from datetime import datetime, timedelta
from .encryptor import encrypt_secret, decrypt_secret
from .utils import logger

class SecretsManager:
    """密钥管理器"""
    
    SERVICE_NAME = "skill_seekers"
    MASTER_KEY_NAME = "master_key"
    
    def __init__(self, config: Dict):
        self.config = config
        self.audit_logs = []
        self._ensure_master_key()
    
    def _ensure_master_key(self):
        """确保主密钥存在"""
        master_key = keyring.get_password(self.SERVICE_NAME, self.MASTER_KEY_NAME)
        
        if not master_key:
            # 生成新的主密钥
            import secrets
            master_key = secrets.token_urlsafe(32)
            keyring.set_password(self.SERVICE_NAME, self.MASTER_KEY_NAME, master_key)
            logger.info("✅ 已生成新的主密钥")
    
    def encrypt_config(self, config_path: str) -> bool:
        """加密配置文件中的敏感信息"""
        try:
            with open(config_path, 'r') as f:
                config = json.load(f)
            
            # 识别敏感字段
            sensitive_fields = [
                'github_token', 'api_key', 'password',
                'anthropic_api_key', 'openai_api_key'
            ]
            
            modified = False
            for field in sensitive_fields:
                if field in config and not self._is_encrypted(config[field]):
                    # 加密字段
                    plaintext = config[field]
                    master_key = keyring.get_password(self.SERVICE_NAME, self.MASTER_KEY_NAME)
                    
                    ciphertext, iv, salt = encrypt_secret(plaintext, master_key)
                    
                    config[field] = {
                        '_encrypted': True,
                        '_value': ciphertext,
                        '_iv': iv,
                        '_salt': salt,
                        '_created_at': datetime.now().isoformat(),
                        '_last_rotated': datetime.now().isoformat()
                    }
                    
                    modified = True
                    logger.info(f"🔒 已加密字段: {field}")
            
            if modified:
                with open(config_path, 'w') as f:
                    json.dump(config, f, indent=2)
                logger.info(f"✅ 配置文件已加密: {config_path}")
            
            return True
            
        except Exception as e:
            logger.error(f"加密配置文件失败: {e}")
            return False
    
    def decrypt_config(self, config: Dict) -> Dict:
        """解密配置文件中的敏感信息"""
        decrypted = config.copy()
        
        for key, value in config.items():
            if self._is_encrypted(value):
                try:
                    master_key = keyring.get_password(self.SERVICE_NAME, self.MASTER_KEY_NAME)
                    plaintext = decrypt_secret(
                        value['_value'],
                        value['_iv'],
                        value['_salt'],
                        master_key
                    )
                    decrypted[key] = plaintext
                    
                    # 记录审计日志
                    self._log_access(key, "decrypt", True)
                    
                except Exception as e:
                    logger.error(f"解密字段失败: {key}: {e}")
                    self._log_access(key, "decrypt", False, str(e))
        
        return decrypted
    
    def _is_encrypted(self, value) -> bool:
        """检查值是否已加密"""
        return isinstance(value, dict) and value.get('_encrypted') == True
    
    def rotate_secret(self, config_path: str, field: str, new_value: str) -> bool:
        """轮换密钥"""
        try:
            with open(config_path, 'r') as f:
                config = json.load(f)
            
            if field not in config:
                logger.error(f"字段不存在: {field}")
                return False
            
            # 加密新值
            master_key = keyring.get_password(self.SERVICE_NAME, self.MASTER_KEY_NAME)
            ciphertext, iv, salt = encrypt_secret(new_value, master_key)
            
            # 更新配置
            old_value = config[field]
            config[field] = {
                '_encrypted': True,
                '_value': ciphertext,
                '_iv': iv,
                '_salt': salt,
                '_created_at': old_value.get('_created_at', datetime.now().isoformat()),
                '_last_rotated': datetime.now().isoformat()
            }
            
            with open(config_path, 'w') as f:
                json.dump(config, f, indent=2)
            
            logger.info(f"🔄 已轮换密钥: {field}")
            self._log_access(field, "rotate", True)
            
            return True
            
        except Exception as e:
            logger.error(f"轮换密钥失败: {e}")
            self._log_access(field, "rotate", False, str(e))
            return False
    
    def check_rotation_needed(self, config_path: str) -> list[str]:
        """检查哪些密钥需要轮换"""
        try:
            with open(config_path, 'r') as f:
                config = json.load(f)
            
            needs_rotation = []
            rotation_days = self.config.get('rotation_days', 90)
            
            for key, value in config.items():
                if self._is_encrypted(value):
                    last_rotated = datetime.fromisoformat(value['_last_rotated'])
                    days_since = (datetime.now() - last_rotated).days
                    
                    if days_since >= rotation_days:
                        needs_rotation.append(key)
                        logger.warning(f"⚠️ 密钥需要轮换: {key} (已 {days_since} 天)")
            
            return needs_rotation
            
        except Exception as e:
            logger.error(f"检查轮换失败: {e}")
            return []
    
    def _log_access(self, secret_name: str, operation: str, success: bool, error_msg: Optional[str] = None):
        """记录审计日志"""
        import getpass
        
        log = AuditLog(
            secret_name=secret_name,
            operation=operation,
            user=getpass.getuser(),
            timestamp=datetime.now(),
            success=success,
            error_message=error_msg
        )
        
        self.audit_logs.append(log)
        
        # 持久化审计日志
        if self.config.get('audit', {}).get('enabled'):
            self._persist_audit_log(log)
    
    def _persist_audit_log(self, log: AuditLog):
        """持久化审计日志"""
        audit_file = self.config.get('audit', {}).get('file', '.iflow/audit.log')
        
        try:
            import os
            os.makedirs(os.path.dirname(audit_file), exist_ok=True)
            
            with open(audit_file, 'a') as f:
                f.write(json.dumps({
                    'secret_name': log.secret_name,
                    'operation': log.operation,
                    'user': log.user,
                    'timestamp': log.timestamp.isoformat(),
                    'success': log.success,
                    'error_message': log.error_message
                }) + '\n')
        except Exception as e:
            logger.error(f"持久化审计日志失败: {e}")


class LogSanitizer:
    """日志脱敏器"""
    
    # 常见的 API key 模式
    PATTERNS = [
        r'ghp_[a-zA-Z0-9]{36}',  # GitHub token
        r'sk-ant-[a-zA-Z0-9\-]{95}',  # Anthropic API key
        r'sk-[a-zA-Z0-9]{48}',  # OpenAI API key
        r'Bearer [a-zA-Z0-9\-._~+/]+=*',  # Bearer token
    ]
    
    @staticmethod
    def sanitize(text: str) -> str:
        """脱敏文本中的敏感信息"""
        import re
        
        sanitized = text
        
        for pattern in LogSanitizer.PATTERNS:
            # 保留前后各 4 个字符
            def replace_match(match):
                matched = match.group(0)
                if len(matched) <= 8:
                    return '***'
                return matched[:4] + '***' + matched[-4:]
            
            sanitized = re.sub(pattern, replace_match, sanitized)
        
        return sanitized
```

---

## 6. 集成到现有系统

### 6.1 修改 CLI 入口

```python
# src/skill_seekers/cli/main.py

from .secrets_manager import SecretsManager, LogSanitizer
import logging

# 配置日志脱敏
class SanitizingFormatter(logging.Formatter):
    def format(self, record):
        original = super().format(record)
        return LogSanitizer.sanitize(original)

# 应用到所有 logger
for handler in logging.root.handlers:
    handler.setFormatter(SanitizingFormatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    ))

# 添加加密命令
@cli.command()
@click.argument('config_path')
def encrypt(config_path):
    """加密配置文件中的敏感信息"""
    secrets_manager = SecretsManager({})
    if secrets_manager.encrypt_config(config_path):
        click.echo(f"✅ 配置文件已加密: {config_path}")
    else:
        click.echo(f"❌ 加密失败")
        sys.exit(1)

@cli.command()
@click.argument('config_path')
def check_rotation(config_path):
    """检查哪些密钥需要轮换"""
    secrets_manager = SecretsManager({'rotation_days': 90})
    needs_rotation = secrets_manager.check_rotation_needed(config_path)
    
    if needs_rotation:
        click.echo(f"⚠️ 以下密钥需要轮换:")
        for key in needs_rotation:
            click.echo(f"  - {key}")
    else:
        click.echo("✅ 所有密钥都是最新的")
```

### 6.2 修改配置加载

```python
# src/skill_seekers/cli/utils.py

from .secrets_manager import SecretsManager

def load_config(config_path: str) -> Dict:
    """加载配置文件，自动解密敏感信息"""
    with open(config_path, 'r') as f:
        config = json.load(f)
    
    # 解密敏感信息
    secrets_manager = SecretsManager({})
    decrypted_config = secrets_manager.decrypt_config(config)
    
    return decrypted_config
```

---

## 7. 配置示例

### 7.1 基础配置

```yaml
# .iflow/secrets.yml

secrets:
  enabled: true
  rotation_days: 90
  
  audit:
    enabled: true
    file: .iflow/audit.log
```

### 7.2 高级配置

```yaml
# .iflow/secrets.yml

secrets:
  enabled: true
  rotation_days: 90
  
  encryption:
    algorithm: AES-256-GCM
    kdf: PBKDF2
    kdf_iterations: 100000
  
  audit:
    enabled: true
    file: .iflow/audit.log
    retention_days: 365
  
  log_sanitization:
    enabled: true
    patterns:
      - ghp_[a-zA-Z0-9]{36}
      - sk-ant-[a-zA-Z0-9\-]{95}
      - sk-[a-zA-Z0-9]{48}
```

---

## 8. 测试用例

### 8.1 单元测试

```python
# tests/test_secrets_manager.py

import pytest
from skill_seekers.cli.secrets_manager import SecretsManager, LogSanitizer
from skill_seekers.cli.encryptor import encrypt_secret, decrypt_secret

class TestSecretsManager:
    """密钥管理器测试"""
    
    def test_encrypt_decrypt(self):
        """测试加密解密"""
        plaintext = "ghp_1234567890abcdefghijklmnopqrstuvwxyz"
        master_key = "test_master_key"
        
        ciphertext, iv, salt = encrypt_secret(plaintext, master_key)
        decrypted = decrypt_secret(ciphertext, iv, salt, master_key)
        
        assert decrypted == plaintext
        assert ciphertext != plaintext
    
    def test_encrypt_config(self, tmp_path):
        """测试加密配置文件"""
        config_file = tmp_path / "config.json"
        config_file.write_text('{"github_token": "ghp_test123"}')
        
        manager = SecretsManager({})
        result = manager.encrypt_config(str(config_file))
        
        assert result == True
        
        # 验证加密后的配置
        import json
        with open(config_file) as f:
            encrypted_config = json.load(f)
        
        assert encrypted_config['github_token']['_encrypted'] == True
        assert '_value' in encrypted_config['github_token']
    
    def test_decrypt_config(self):
        """测试解密配置"""
        encrypted_config = {
            'name': 'test',
            'github_token': {
                '_encrypted': True,
                '_value': 'U2FsdGVkX1+Q...',
                '_iv': 'a1b2c3d4...',
                '_salt': 'x9y8z7...'
            }
        }
        
        manager = SecretsManager({})
        # 实际测试需要有效的加密数据
    
    def test_log_sanitizer(self):
        """测试日志脱敏"""
        log_text = "Using token: ghp_1234567890abcdefghijklmnopqrstuvwxyz"
        sanitized = LogSanitizer.sanitize(log_text)
        
        assert "ghp_1234567890abcdefghijklmnopqrstuvwxyz" not in sanitized
        assert "ghp_***" in sanitized or "***" in sanitized
```

---

## 9. 实施计划

### 9.1 任务分解

| 任务 | 描述 | 预计时间 | 依赖 |
|------|------|----------|------|
| T1 | 设计数据模型和接口 | 2 小时 | 无 |
| T2 | 实现 AES-256-GCM 加密 | 3 小时 | T1 |
| T3 | 实现密钥管理器 | 4 小时 | T2 |
| T4 | 集成系统密钥环 | 3 小时 | T3 |
| T5 | 实现日志脱敏 | 2 小时 | 无 |
| T6 | 实现密钥轮换 | 3 小时 | T3 |
| T7 | 实现审计日志 | 2 小时 | T3 |
| T8 | 集成到 CLI | 2 小时 | T3, T5 |
| T9 | 编写单元测试 | 3 小时 | T2, T3, T5 |
| T10 | 编写文档 | 2 小时 | T8 |
| T11 | 安全审查 | 2 小时 | T9 |

**总计**：28 小时（约 3.5 个工作日）

### 9.2 里程碑

- **M1**（2 天）：完成加密和密钥管理（T1-T4）
- **M2**（3 天）：完成日志脱敏和轮换（T5-T7）
- **M3**（3.5 天）：完成集成和测试（T8-T11）

---

## 10. 风险评估

| 风险 | 概率 | 影响 | 缓解措施 |
|------|------|------|----------|
| 主密钥丢失导致无法解密 | 低 | 高 | 1. 提供密钥导出功能<br>2. 支持密钥恢复<br>3. 文档说明备份重要性 |
| 系统密钥环不可用 | 低 | 中 | 1. 降级到文件存储（加密）<br>2. 明确提示用户 |
| 加密性能影响 | 低 | 低 | 1. 使用高效的 AES-GCM<br>2. 缓存解密结果<br>3. 异步加密 |
| 日志脱敏遗漏 | 中 | 中 | 1. 完善正则表达式<br>2. 支持自定义规则<br>3. 定期审查日志 |

---

## 11. 成功指标

### 11.1 功能指标

- ✅ 支持 AES-256-GCM 加密
- ✅ 集成系统密钥环（Keychain/Credential Manager/Secret Service）
- ✅ 支持自动密钥轮换（90 天）
- ✅ 支持日志脱敏（5+ 种模式）
- ✅ 支持审计日志

### 11.2 安全指标

- ✅ 敏感信息泄露风险 = 0%
- ✅ 密钥轮换频率 = 90 天
- ✅ 日志脱敏率 = 100%
- ✅ 通过安全审计

### 11.3 性能指标

- ✅ 加密/解密开销 < 10ms
- ✅ 不影响抓取性能
- ✅ 日志脱敏开销 < 1ms/条

---

**文档版本**：1.0  
**创建日期**：2025-12-18  
**最后更新**：2025-12-18  
**状态**：待实施
