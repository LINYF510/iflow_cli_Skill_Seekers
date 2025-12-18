# 契约测试

## 📋 产品需求文档（PRD）

### 1. 背景和动机

**现状问题**：
- API 修改导致集成失败
- 缺乏接口兼容性保证
- 重构风险高，不敢轻易改动
- 集成问题发现滞后

**用户痛点**：
```
场景描述：
- 开发者修改了抓取器接口
- 依赖的插件无法工作
- 用户报告功能异常
- 问题定位耗时

用户期望：
- 修改前自动验证兼容性
- 明确的接口契约
- 自动化的回归测试
- 版本兼容性检查
```

**业务价值**：
- API 兼容性 100%
- 重构风险降低 80%
- 集成问题减少 90%
- 开发效率提升

---

### 2. 目标用户和场景

**目标用户**：
- 需要重构代码的开发者
- 维护 API 的团队
- 第三方插件开发者
- 系统集成商

**核心场景**：

#### 场景 1：接口变更验证
```
用户操作：
1. 修改 API 接口
2. 运行契约测试
3. 查看兼容性报告
4. 修复破坏性变更

预期结果：
- 提前发现问题
- 明确的影响范围
- 详细的修复建议
```

#### 场景 2：持续集成检查
```
用户操作：
1. 提交代码到仓库
2. CI 自动运行契约测试
3. 阻止破坏性变更合并
4. 通知开发者

预期结果：
- 自动质量保证
- 防止兼容性问题
- 及时反馈
```

#### 场景 3：版本发布验证
```
用户操作：
1. 准备发布新版本
2. 运行完整契约测试
3. 生成兼容性报告
4. 发布决策支持

预期结果：
- 发布质量保证
- 版本兼容性文档
- 风险评估
```

---

### 3. 功能需求

#### 3.1 核心功能

**FR-1：消费者驱动契约**
- **描述**：基于消费者需求定义契约
- **优先级**：P0
- **实现方式**：
  - 契约定义文件
  - 消费者注册
  - 契约版本管理

**FR-2：自动契约验证**
- **描述**：自动验证接口兼容性
- **优先级**：P0
- **实现方式**：
  - 测试生成器
  - 自动化执行
  - 报告生成

**FR-3：版本兼容性**
- **描述**：管理不同版本的兼容性
- **优先级**：P0
- **实现方式**：
  - 版本矩阵
  - 兼容性规则
  - 语义化版本

#### 3.2 高级功能

**FR-4：契约文档生成**
- **描述**：自动生成 API 文档
- **优先级**：P1
- **实现方式**：
  - 文档模板
  - 示例生成
  - 交互式文档

**FR-5：契约模拟服务**
- **描述**：提供模拟服务供测试
- **优先级**：P1
- **实现方式**：
  - Mock Server
  - 动态响应
  - 场景管理

---

### 4. 非功能需求

**NFR-1：性能**
- 测试执行时间 < 5 分钟
- 支持并发测试
- 资源占用低

**NFR-2：可靠性**
- 测试结果准确
- 稳定的测试环境
- 错误处理完善

**NFR-3：易用性**
- 简单的契约定义
- 清晰的错误信息
- 集成到 CI/CD

**NFR-4：可扩展性**
- 支持多种 API 类型
- 支持自定义验证规则
- 支持插件扩展

---

### 5. 成功指标

| 指标 | 当前 | 目标 | 测量方法 |
|------|------|------|----------|
| API 兼容性 | 不确定 | 100% | 契约测试通过率 |
| 重构风险 | 高 | 降低 80% | 重构相关故障数 |
| 集成问题 | 多 | 减少 90% | 集成测试失败率 |
| 测试覆盖率 | 0% | > 90% | 契约覆盖的接口比例 |
| 开发效率 | 低 | 提升 | 开发周期缩短 |

---

## 🏗️ 技术设计文档（TDD）

### 1. 架构设计

#### 1.1 整体架构

```
┌─────────────────────────────────────────────────────────┐
│                Contract Testing                          │
├─────────────────────────────────────────────────────────┤
│  ┌──────────────┐      ┌──────────────┐                │
│  │ Contract     │─────>│ Test Runner  │                │
│  │ Repository   │      │              │                │
│  └──────┬───────┘      └──────┬───────┘                │
│         │                     │                         │
│         ├─> Contracts        ├─> Test Generator     │
│         │   - Definitions    │   - Request/Response │
│         │   - Versions       │   - Assertions       │
│         │                     │                       │
│         ├─> Consumers        ├─> Mock Server         │
│         │   - Registration    │   - Stub Responses   │
│         │   - Expectations   │   - Scenarios         │
│         │                     │                       │
│         └─> Reports          └─> CI Integration      │
│             - Compatibility     │   - GitHub Actions   │
│             - Violations        │   - Jenkins          │
│             - Documentation     │   - GitLab CI        │
└─────────────────────────────────────────────────────────┘
```

#### 1.2 组件说明

**ContractRepository（契约仓库）**
- 职责：存储和管理契约
- 关键功能：
  - 契约版本控制
  - 消费者注册
  - 契约查询

**TestRunner（测试运行器）**
- 职责：执行契约测试
- 关键功能：
  - 测试生成
  - 自动执行
  - 结果收集

---

### 2. 数据模型

#### 2.1 核心数据结构

```python
from dataclasses import dataclass
from typing import List, Dict, Optional, Any
from datetime import datetime
from enum import Enum

class HttpMethod(Enum):
    """HTTP 方法"""
    GET = "GET"
    POST = "POST"
    PUT = "PUT"
    DELETE = "DELETE"
    PATCH = "PATCH"

class ContractState(Enum):
    """契约状态"""
    PROPOSED = "proposed"
    ACTIVE = "active"
    DEPRECATED = "deprecated"
    RETIRED = "retired"

@dataclass
class Contract:
    """API 契约"""
    id: str
    name: str
    version: str
    description: str
    method: HttpMethod
    path: str
    request_schema: Dict[str, Any]
    response_schema: Dict[str, Any]
    examples: List[Dict[str, Any]]
    metadata: Dict[str, str]
    state: ContractState
    created_at: datetime
    updated_at: datetime

@dataclass
class Consumer:
    """消费者"""
    id: str
    name: str
    version: str
    contracts: List[str]  # Contract IDs
    created_at: datetime

@dataclass
class TestCase:
    """测试用例"""
    id: str
    contract_id: str
    name: str
    request: Dict[str, Any]
    expected_response: Dict[str, Any]
    assertions: List[Dict[str, Any]]
    tags: List[str]

@dataclass
class TestResult:
    """测试结果"""
    test_case_id: str
    passed: bool
    actual_response: Optional[Dict[str, Any]]
    error_message: Optional[str]
    execution_time: float
    timestamp: datetime
```

#### 2.2 契约定义格式

```yaml
# contracts/scraping/v1/scrape.yml

contract:
  id: scraping.scrape.v1
  name: "Scraping API"
  version: "1.0.0"
  description: "文档抓取接口"
  
request:
  method: POST
  path: /api/v1/scrape
  headers:
    Content-Type: application/json
    Authorization: Bearer {token}
  body:
    type: object
    required:
      - url
      - config
    properties:
      url:
        type: string
        format: uri
        example: "https://example.com"
      config:
        type: object
        properties:
          max_pages:
            type: integer
            minimum: 1
            maximum: 10000
          selectors:
            type: object
            properties:
              main_content:
                type: string
                example: "article"

response:
  status_code: 200
  headers:
    Content-Type: application/json
  body:
    type: object
    required:
      - task_id
      - status
    properties:
      task_id:
        type: string
        format: uuid
      status:
        type: string
        enum: [queued, running, completed, failed]
      progress:
        type: object
        properties:
          current:
            type: integer
          total:
            type: integer
          percentage:
            type: number
            minimum: 0
            maximum: 100

examples:
  - name: "成功请求"
    request:
      url: "https://react.dev"
      config:
        max_pages: 100
    response:
      task_id: "123e4567-e89b-12d3-a456-426614174000"
      status: "queued"
```

---

### 3. 接口设计

#### 3.1 核心接口

```python
from abc import ABC, abstractmethod
from typing import List, Optional

class ContractRepository(ABC):
    """契约仓库接口"""
    
    @abstractmethod
    def save_contract(self, contract: Contract) -> bool:
        """保存契约"""
        pass
    
    @abstractmethod
    def get_contract(self, contract_id: str, version: str = None) -> Optional[Contract]:
        """获取契约"""
        pass
    
    @abstractmethod
    def list_contracts(self, consumer_id: str = None) -> List[Contract]:
        """列出契约"""
        pass

class TestRunner(ABC):
    """测试运行器接口"""
    
    @abstractmethod
    def run_tests(self, contract_ids: List[str]) -> List[TestResult]:
        """运行测试"""
        pass
    
    @abstractmethod
    def generate_tests(self, contract: Contract) -> List[TestCase]:
        """生成测试用例"""
        pass

class MockServer(ABC):
    """模拟服务器接口"""
    
    @abstractmethod
    def start(self, contracts: List[Contract]):
        """启动服务"""
        pass
    
    @abstractmethod
    def stop(self):
        """停止服务"""
        pass
```

---

### 4. 核心算法

#### 4.1 契约验证算法

```python
import jsonschema
from typing import Dict, Any, List

class ContractValidator:
    """契约验证器"""
    
    def validate_response(self, contract: Contract, 
                         actual_response: Dict[str, Any]) -> Dict[str, Any]:
        """验证响应是否符合契约"""
        errors = []
        
        # 验证状态码
        expected_status = contract.response_schema.get('status_code', 200)
        actual_status = actual_response.get('status_code')
        if actual_status != expected_status:
            errors.append({
                "type": "status_code",
                "expected": expected_status,
                "actual": actual_status
            })
        
        # 验证响应头
        expected_headers = contract.response_schema.get('headers', {})
        actual_headers = actual_response.get('headers', {})
        
        for header, value in expected_headers.items():
            if actual_headers.get(header) != value:
                errors.append({
                    "type": "header",
                    "header": header,
                    "expected": value,
                    "actual": actual_headers.get(header)
                })
        
        # 验证响应体
        if 'body' in contract.response_schema:
            try:
                jsonschema.validate(
                    actual_response.get('body', {}),
                    contract.response_schema['body']
                )
            except jsonschema.ValidationError as e:
                errors.append({
                    "type": "body_schema",
                    "message": str(e),
                    "path": list(e.absolute_path)
                })
        
        return {
            "valid": len(errors) == 0,
            "errors": errors
        }
    
    def check_compatibility(self, old_contract: Contract, 
                           new_contract: Contract) -> Dict[str, Any]:
        """检查契约兼容性"""
        violations = []
        
        # 检查路径变更
        if old_contract.path != new_contract.path:
            violations.append({
                "type": "path_change",
                "old": old_contract.path,
                "new": new_contract.path
            })
        
        # 检查方法变更
        if old_contract.method != new_contract.method:
            violations.append({
                "type": "method_change",
                "old": old_contract.method.value,
                "new": new_contract.method.value
            })
        
        # 检查请求参数兼容性
        request_violations = self._check_schema_compatibility(
            old_contract.request_schema.get('body', {}),
            new_contract.request_schema.get('body', {}),
            "request"
        )
        violations.extend(request_violations)
        
        # 检查响应兼容性
        response_violations = self._check_schema_compatibility(
            old_contract.response_schema.get('body', {}),
            new_contract.response_schema.get('body', {}),
            "response"
        )
        violations.extend(response_violations)
        
        return {
            "compatible": len(violations) == 0,
            "violations": violations
        }
    
    def _check_schema_compatibility(self, old_schema: Dict, 
                                  new_schema: Dict, 
                                  context: str) -> List[Dict]:
        """检查模式兼容性"""
        violations = []
        
        # 检查必需字段
        old_required = set(old_schema.get('required', []))
        new_required = set(new_schema.get('required', []))
        
        # 新增必需字段（破坏性变更）
        added_required = new_required - old_required
        if added_required:
            violations.append({
                "type": "required_field_added",
                "context": context,
                "fields": list(added_required)
            })
        
        # 移除字段（可能破坏性）
        old_properties = set(old_schema.get('properties', {}).keys())
        new_properties = set(new_schema.get('properties', {}).keys())
        
        removed_fields = old_properties - new_properties
        if removed_fields:
            violations.append({
                "type": "field_removed",
                "context": context,
                "fields": list(removed_fields)
            })
        
        # 检查字段类型变更
        common_fields = old_properties & new_properties
        for field in common_fields:
            old_type = old_schema['properties'][field].get('type')
            new_type = new_schema['properties'][field].get('type')
            
            if old_type != new_type:
                violations.append({
                    "type": "field_type_changed",
                    "context": context,
                    "field": field,
                    "old_type": old_type,
                    "new_type": new_type
                })
        
        return violations
```

---

### 5. 关键代码实现

#### 5.1 契约测试框架

```python
# src/skill_seekers/contract_testing/framework.py

import requests
import time
from typing import List, Dict, Any
from .models import Contract, TestCase, TestResult
from .validator import ContractValidator

class ContractTestFramework:
    """契约测试框架"""
    
    def __init__(self, base_url: str):
        self.base_url = base_url
        self.validator = ContractValidator()
        self.session = requests.Session()
    
    def run_contract_tests(self, contracts: List[Contract]) -> List[TestResult]:
        """运行契约测试"""
        results = []
        
        for contract in contracts:
            # 生成测试用例
            test_cases = self.generate_test_cases(contract)
            
            # 运行测试用例
            for test_case in test_cases:
                result = self.run_test_case(test_case)
                results.append(result)
        
        return results
    
    def generate_test_cases(self, contract: Contract) -> List[TestCase]:
        """生成测试用例"""
        test_cases = []
        
        # 使用示例生成测试
        for example in contract.examples:
            test_case = TestCase(
                id=f"{contract.id}_{example['name']}",
                contract_id=contract.id,
                name=example['name'],
                request=example['request'],
                expected_response=example['response'],
                assertions=[
                    {"type": "status_code", "value": 200},
                    {"type": "response_schema", "value": contract.response_schema}
                ],
                tags=["example"]
            )
            test_cases.append(test_case)
        
        # 生成边界测试
        boundary_tests = self._generate_boundary_tests(contract)
        test_cases.extend(boundary_tests)
        
        return test_cases
    
    def _generate_boundary_tests(self, contract: Contract) -> List[TestCase]:
        """生成边界测试用例"""
        test_cases = []
        
        # 测试必填字段缺失
        request_schema = contract.request_schema.get('body', {})
        required_fields = request_schema.get('required', [])
        
        if required_fields:
            test_case = TestCase(
                id=f"{contract.id}_missing_required",
                contract_id=contract.id,
                name="Missing Required Fields",
                request={},  # 空请求
                expected_response={
                    "status_code": 400,
                    "body": {"error": "Missing required fields"}
                },
                assertions=[
                    {"type": "status_code", "value": 400}
                ],
                tags=["boundary", "negative"]
            )
            test_cases.append(test_case)
        
        return test_cases
    
    def run_test_case(self, test_case: TestCase) -> TestResult:
        """运行单个测试用例"""
        start_time = time.time()
        
        try:
            # 构建请求
            url = f"{self.base_url}{test_case.request.get('path', '')}"
            method = test_case.request.get('method', 'GET')
            headers = test_case.request.get('headers', {})
            body = test_case.request.get('body')
            
            # 发送请求
            response = self.session.request(
                method=method,
                url=url,
                headers=headers,
                json=body if body else None
            )
            
            # 构建响应对象
            actual_response = {
                "status_code": response.status_code,
                "headers": dict(response.headers),
                "body": response.json() if response.content else None
            }
            
            # 验证响应
            validation_result = self.validator.validate_response(
                self.get_contract(test_case.contract_id),
                actual_response
            )
            
            # 执行断言
            assertion_results = self._run_assertions(
                test_case.assertions,
                actual_response
            )
            
            execution_time = time.time() - start_time
            
            return TestResult(
                test_case_id=test_case.id,
                passed=validation_result['valid'] and all(r['passed'] for r in assertion_results),
                actual_response=actual_response,
                error_message=None if validation_result['valid'] else str(validation_result['errors']),
                execution_time=execution_time,
                timestamp=datetime.now()
            )
            
        except Exception as e:
            return TestResult(
                test_case_id=test_case.id,
                passed=False,
                actual_response=None,
                error_message=str(e),
                execution_time=time.time() - start_time,
                timestamp=datetime.now()
            )
    
    def _run_assertions(self, assertions: List[Dict], 
                       response: Dict[str, Any]) -> List[Dict]:
        """运行断言"""
        results = []
        
        for assertion in assertions:
            assertion_type = assertion['type']
            expected_value = assertion['value']
            
            if assertion_type == 'status_code':
                actual_value = response.get('status_code')
                passed = actual_value == expected_value
                
                results.append({
                    "type": assertion_type,
                    "expected": expected_value,
                    "actual": actual_value,
                    "passed": passed
                })
            
            elif assertion_type == 'response_schema':
                # 模式验证在 validate_response 中完成
                results.append({
                    "type": assertion_type,
                    "passed": True  # 如果到这里说明通过了
                })
        
        return results
    
    def get_contract(self, contract_id: str) -> Contract:
        """获取契约（需要实现）"""
        # 从契约仓库获取
        pass
```

#### 5.2 Mock Server

```python
# src/skill_seekers/contract_testing/mock_server.py

from flask import Flask, request, jsonify
from typing import List, Dict
import threading
import time

class ContractMockServer:
    """契约模拟服务器"""
    
    def __init__(self, port: int = 8080):
        self.app = Flask(__name__)
        self.port = port
        self.contracts = {}
        self.scenarios = {}
        self._setup_routes()
    
    def load_contracts(self, contracts: List[Contract]):
        """加载契约"""
        for contract in contracts:
            key = f"{contract.method.value}:{contract.path}"
            self.contracts[key] = contract
    
    def add_scenario(self, name: str, responses: List[Dict]):
        """添加场景"""
        self.scenarios[name] = responses
    
    def start(self):
        """启动服务"""
        def run():
            self.app.run(host='0.0.0.0', port=self.port, debug=False)
        
        thread = threading.Thread(target=run, daemon=True)
        thread.start()
        time.sleep(0.5)  # 等待服务启动
    
    def stop(self):
        """停止服务"""
        # Flask 开发服务器没有优雅的停止方式
        pass
    
    def _setup_routes(self):
        """设置路由"""
        
        @self.app.route('/<path:path>', methods=['GET', 'POST', 'PUT', 'DELETE', 'PATCH'])
        def handle_request(path):
            # 获取请求信息
            method = request.method
            key = f"{method}:/{path}"
            
            # 查找匹配的契约
            contract = self.contracts.get(key)
            if not contract:
                return jsonify({"error": "No contract found"}), 404
            
            # 获取示例响应
            if contract.examples:
                example = contract.examples[0]
                response = example['response']
                
                # 设置状态码
                status_code = response.get('status_code', 200)
                
                # 设置响应头
                headers = response.get('headers', {})
                
                # 返回响应
                return jsonify(response.get('body')), status_code, headers
            
            return jsonify({"error": "No example found"}), 500
        
        @self.app.route('/contracts')
        def list_contracts():
            """列出所有契约"""
            contracts_info = []
            for key, contract in self.contracts.items():
                contracts_info.append({
                    "id": contract.id,
                    "name": contract.name,
                    "version": contract.version,
                    "method": contract.method.value,
                    "path": contract.path
                })
            
            return jsonify({"contracts": contracts_info})
        
        @self.app.route('/scenarios/<name>')
        def get_scenario(name):
            """获取场景"""
            scenario = self.scenarios.get(name)
            if scenario:
                return jsonify({"scenario": scenario})
            return jsonify({"error": "Scenario not found"}), 404
```

---

## 6. 集成到现有系统

### 6.1 修改构建流程

```python
# src/skill_seekers/cli/main.py

@cli.command()
@click.option('--contracts-dir', default='contracts', help='契约文件目录')
@click.option('--base-url', default='http://localhost:8000', help='测试目标 URL')
def test_contracts(contracts_dir, base_url):
    """运行契约测试"""
    from skill_seekers.contract_testing.framework import ContractTestFramework
    from skill_seekers.contract_testing.repository import FileContractRepository
    
    # 加载契约
    repository = FileContractRepository(contracts_dir)
    contracts = repository.list_contracts()
    
    # 运行测试
    framework = ContractTestFramework(base_url)
    results = framework.run_contract_tests(contracts)
    
    # 生成报告
    passed = sum(1 for r in results if r.passed)
    total = len(results)
    
    print(f"\n契约测试结果:")
    print(f"通过: {passed}/{total}")
    print(f"失败: {total - passed}/{total}")
    
    # 显示失败的测试
    for result in results:
        if not result.passed:
            print(f"\n❌ {result.test_case_id}")
            print(f"   错误: {result.error_message}")
    
    # 设置退出码
    if passed != total:
        sys.exit(1)

@cli.command()
@click.option('--port', default=8080, help='Mock 服务端口')
def start_mock_server(port):
    """启动 Mock 服务器"""
    from skill_seekers.contract_testing.mock_server import ContractMockServer
    from skill_seekers.contract_testing.repository import FileContractRepository
    
    # 加载契约
    repository = FileContractRepository('contracts')
    contracts = repository.list_contracts()
    
    # 启动服务
    server = ContractMockServer(port)
    server.load_contracts(contracts)
    server.start()
    
    print(f"Mock 服务器已启动: http://localhost:{port}")
    print("可用端点:")
    print(f"  - GET http://localhost:{port}/contracts")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n停止服务器...")
        server.stop()
```

---

## 7. 配置示例

### 7.1 基础配置

```yaml
# .iflow/contract_testing.yml

contract_testing:
  enabled: true
  
  # 契约存储
  repository:
    type: "file"  # file, git, database
    path: "contracts"
  
  # 测试配置
  testing:
    base_url: "http://localhost:8000"
    timeout: 30
    retries: 3
  
  # Mock 服务
  mock_server:
    enabled: true
    port: 8080
    
  # CI 集成
  ci:
    enabled: true
    fail_on_violations: true
    generate_reports: true
```

---

## 8. 测试用例

### 8.1 单元测试

```python
# tests/test_contract_testing.py

import pytest
from skill_seekers.contract_testing.validator import ContractValidator
from skill_seekers.contract_testing.models import Contract, HttpMethod

class TestContractTesting:
    """契约测试框架测试"""
    
    def test_response_validation(self):
        """测试响应验证"""
        validator = ContractValidator()
        
        # 创建契约
        contract = Contract(
            id="test.v1",
            name="Test API",
            version="1.0.0",
            description="Test",
            method=HttpMethod.GET,
            path="/test",
            request_schema={},
            response_schema={
                "status_code": 200,
                "body": {
                    "type": "object",
                    "required": ["message"],
                    "properties": {
                        "message": {"type": "string"}
                    }
                }
            },
            examples=[],
            metadata={},
            state="active",
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        
        # 测试有效响应
        valid_response = {
            "status_code": 200,
            "body": {"message": "Hello"}
        }
        
        result = validator.validate_response(contract, valid_response)
        assert result['valid'] == True
        assert len(result['errors']) == 0
        
        # 测试无效响应
        invalid_response = {
            "status_code": 200,
            "body": {}  # 缺少 message
        }
        
        result = validator.validate_response(contract, invalid_response)
        assert result['valid'] == False
        assert len(result['errors']) > 0
    
    def test_compatibility_check(self):
        """测试兼容性检查"""
        validator = ContractValidator()
        
        # 创建旧契约
        old_contract = Contract(
            id="test.v1",
            name="Test API",
            version="1.0.0",
            description="Test",
            method=HttpMethod.GET,
            path="/test",
            request_schema={
                "body": {
                    "type": "object",
                    "required": ["name"],
                    "properties": {
                        "name": {"type": "string"}
                    }
                }
            },
            response_schema={},
            examples=[],
            metadata={},
            state="active",
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        
        # 创建新契约（破坏性变更）
        new_contract = Contract(
            id="test.v2",
            name="Test API",
            version="2.0.0",
            description="Test",
            method=HttpMethod.GET,
            path="/test/v2",  # 路径变更
            request_schema={
                "body": {
                    "type": "object",
                    "required": ["name", "email"],  # 新增必需字段
                    "properties": {
                        "name": {"type": "string"},
                        "email": {"type": "string"}
                    }
                }
            },
            response_schema={},
            examples=[],
            metadata={},
            state="active",
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        
        result = validator.check_compatibility(old_contract, new_contract)
        assert result['compatible'] == False
        assert len(result['violations']) > 0
```

---

## 9. 实施计划

### 9.1 任务分解

| 任务 | 描述 | 预计时间 | 依赖 |
|------|------|----------|------|
| T1 | 设计契约格式和模型 | 2 小时 | 无 |
| T2 | 实现契约仓库 | 3 小时 | T1 |
| T3 | 实现验证器 | 4 小时 | T1 |
| T4 | 实现测试框架 | 4 小时 | T2, T3 |
| T5 | 实现 Mock 服务器 | 3 小时 | T1 |
| T6 | 实现报告生成 | 2 小时 | T4 |
| T7 | 集成到 CLI | 2 小时 | T4 |
| T8 | CI/CD 集成 | 3 小时 | T7 |
| T9 | 编写测试 | 4 小时 | T2, T3, T4 |
| T10 | 文档和示例 | 2 小时 | T9 |
| T11 | 性能优化 | 2 小时 | T9 |

**总计**：31 小时（约 4 个工作日）

### 9.2 里程碑

- **M1**（2 天）：完成核心功能（T1-T4）
- **M2**（3 天）：完成服务和集成（T5-T8）
- **M3**（4 天）：完成测试和优化（T9-T11）

---

## 10. 风险评估

| 风险 | 概率 | 影响 | 缓解措施 |
|------|------|------|----------|
| 契约定义复杂 | 中 | 中 | 1. 简化格式<br>2. 提供模板<br>3. 工具支持 |
| 测试维护成本 | 中 | 中 | 1. 自动生成<br>2. 版本管理<br>3. 清晰文档 |
| 性能影响 | 低 | 低 | 1. 并行测试<br>2. 缓存优化<br>3. 增量测试 |
| 团队接受度 | 中 | 低 | 1. 培训支持<br>2. 渐进式引入<br>3. 价值展示 |

---

## 11. 成功指标

### 11.1 功能指标

- ✅ 支持消费者驱动契约
- ✅ 自动契约验证
- ✅ 版本兼容性检查
- ✅ Mock 服务器
- ✅ CI/CD 集成

### 11.2 质量指标

- ✅ API 兼容性 100%
- ✅ 重构风险降低 80%
- ✅ 集成问题减少 90%
- ✅ 测试覆盖率 > 90%

### 11.3 效率指标

- ✅ 测试执行 < 5 分钟
- ✅ 自动化程度 100%
- ✅ 问题发现提前 90%
- ✅ 开发效率提升

---

**文档版本**：1.0  
**创建日期**：2025-12-18  
**最后更新**：2025-12-18  
**状态**：待实施