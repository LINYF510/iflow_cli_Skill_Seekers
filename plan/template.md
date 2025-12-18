# [功能名称]

## 📋 产品需求文档（PRD）

### 1. 背景和动机

**现状问题**：
- 问题描述 1
- 问题描述 2
- 问题描述 3

**用户痛点**：
```
场景描述：
- 步骤 1
- 步骤 2
- 结果：问题

用户期望：
- 期望结果
```

**业务价值**：
- 价值点 1
- 价值点 2
- 价值点 3

---

### 2. 目标用户和场景

**目标用户**：
- 用户类型 1
- 用户类型 2
- 用户类型 3

**核心场景**：

#### 场景 1：[场景名称]
```
用户操作：
1. 步骤 1
2. 步骤 2
3. 步骤 3

预期结果：
- 结果 1
- 结果 2
```

#### 场景 2：[场景名称]
```
用户操作：
1. 步骤 1
2. 步骤 2

预期结果：
- 结果 1
```

---

### 3. 功能需求

#### 3.1 核心功能

**FR-1：[功能名称]**
- **描述**：功能描述
- **优先级**：P0/P1/P2
- **实现方式**：实现描述

**FR-2：[功能名称]**
- **描述**：功能描述
- **优先级**：P0/P1/P2
- **实现方式**：实现描述

#### 3.2 高级功能

**FR-3：[功能名称]**
- **描述**：功能描述
- **优先级**：P1/P2/P3
- **实现方式**：实现描述

---

### 4. 非功能需求

**NFR-1：性能**
- 指标 1
- 指标 2

**NFR-2：可靠性**
- 指标 1
- 指标 2

**NFR-3：可扩展性**
- 指标 1
- 指标 2

**NFR-4：兼容性**
- 要求 1
- 要求 2

---

### 5. 成功指标

| 指标 | 当前 | 目标 | 测量方法 |
|------|------|------|----------|
| 指标 1 | 值 | 值 | 方法 |
| 指标 2 | 值 | 值 | 方法 |

---

## 🏗️ 技术设计文档（TDD）

### 1. 架构设计

#### 1.1 整体架构

```
┌─────────────────────────────────────┐
│         Component A                  │
├─────────────────────────────────────┤
│  ┌──────────┐      ┌──────────┐    │
│  │ Module 1 │─────>│ Module 2 │    │
│  └──────────┘      └──────────┘    │
└─────────────────────────────────────┘
```

#### 1.2 组件说明

**Component A**
- 职责描述
- 关键功能

**Component B**
- 职责描述
- 关键功能

---

### 2. 数据模型

#### 2.1 核心数据结构

```python
from dataclasses import dataclass
from typing import List, Dict, Optional

@dataclass
class DataModel:
    """数据模型描述"""
    field1: str
    field2: int
    field3: Optional[List[str]]
```

#### 2.2 存储格式

**文件格式**：
```json
{
  "field1": "value",
  "field2": 123
}
```

---

### 3. 接口设计

#### 3.1 核心接口

```python
from abc import ABC, abstractmethod

class InterfaceName(ABC):
    """接口描述"""
    
    @abstractmethod
    def method1(self, param1: str) -> bool:
        """方法描述"""
        pass
    
    @abstractmethod
    def method2(self, param1: int, param2: str) -> Dict:
        """方法描述"""
        pass
```

---

### 4. 核心算法

#### 4.1 算法名称

```python
def algorithm_name(input_data):
    """
    算法描述
    
    时间复杂度：O(n)
    空间复杂度：O(1)
    """
    # 实现
    pass
```

---

### 5. 关键代码实现

#### 5.1 核心类实现

```python
# path/to/file.py

class ClassName:
    """类描述"""
    
    def __init__(self, param1: str):
        self.param1 = param1
    
    def method1(self) -> bool:
        """方法描述"""
        # 实现
        return True
```

---

## 6. 集成到现有系统

### 6.1 修改点 1

```python
# 修改文件：path/to/file.py

# 添加导入
from new_module import NewClass

# 修改类
class ExistingClass:
    def __init__(self):
        self.new_feature = NewClass()
```

### 6.2 修改点 2

```python
# 修改文件：path/to/file2.py

# 添加方法
def new_method(self):
    """新方法描述"""
    pass
```

---

## 7. 配置示例

### 7.1 基础配置

```yaml
# .iflow/config.yml

feature_name:
  enabled: true
  option1: value1
  option2: value2
```

### 7.2 高级配置

```yaml
# .iflow/config.yml

feature_name:
  enabled: true
  advanced:
    option1: value1
    option2: value2
```

---

## 8. 测试用例

### 8.1 单元测试

```python
# tests/test_feature.py

import pytest

class TestFeature:
    """功能测试"""
    
    def test_case1(self):
        """测试用例 1"""
        # 准备
        # 执行
        # 验证
        assert True
    
    def test_case2(self):
        """测试用例 2"""
        assert True
```

### 8.2 集成测试

```python
# tests/test_integration.py

class TestIntegration:
    """集成测试"""
    
    def test_end_to_end(self):
        """端到端测试"""
        # 准备
        # 执行
        # 验证
        assert True
```

---

## 9. 实施计划

### 9.1 任务分解

| 任务 | 描述 | 预计时间 | 依赖 |
|------|------|----------|------|
| T1 | 任务 1 | X 小时 | 无 |
| T2 | 任务 2 | X 小时 | T1 |
| T3 | 任务 3 | X 小时 | T1 |

**总计**：X 小时（约 X 个工作日）

### 9.2 里程碑

- **M1**（X 天）：里程碑 1
- **M2**（X 天）：里程碑 2
- **M3**（X 天）：里程碑 3

---

## 10. 风险评估

| 风险 | 概率 | 影响 | 缓解措施 |
|------|------|------|----------|
| 风险 1 | 高/中/低 | 高/中/低 | 措施描述 |
| 风险 2 | 高/中/低 | 高/中/低 | 措施描述 |

---

## 11. 成功指标

### 11.1 功能指标

- ✅ 指标 1
- ✅ 指标 2

### 11.2 性能指标

- ✅ 指标 1
- ✅ 指标 2

### 11.3 用户体验指标

- ✅ 指标 1
- ✅ 指标 2

---

**文档版本**：1.0  
**创建日期**：YYYY-MM-DD  
**最后更新**：YYYY-MM-DD  
**状态**：待实施/实施中/已完成
