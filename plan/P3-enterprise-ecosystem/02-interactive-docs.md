# 交互式文档

## 📋 产品需求文档（PRD）

### 1. 背景和动机

**现状问题**：
- 静态文档难以理解
- 缺乏实践示例
- 学习曲线陡峭
- 无法即时验证概念

**用户痛点**：
```
场景描述：
- 用户阅读文档后仍不知道如何使用
- 想要尝试示例但需要本地环境
- 文档示例过时或无法运行
- 缺乏交互式学习体验

用户期望：
- 在线代码编辑器
- 一键运行示例
- 即时查看结果
- 渐进式学习路径
```

**业务价值**：
- 学习时间减少 50%
- 上手成功率提升 30%
- 社区参与度提升 100%
- 降低支持成本

---

### 2. 目标用户和场景

**目标用户**：
- 新手用户
- 开发者
- 技术写作者
- 教育培训者

**核心场景**：

#### 场景 1：在线演练场
```
用户操作：
1. 打开交互式文档
2. 选择示例代码
3. 在编辑器中修改
4. 点击运行查看结果

预期结果：
- 即时反馈
- 深入理解
- 实践经验
```

#### 场景 2：教程学习
```
用户操作：
1. 跟随教程步骤
2. 完成练习题
3. 获得即时反馈
4. 进度追踪

预期结果：
- 结构化学习
- 成就感
- 持续动力
```

#### 场景 3：API 测试
```
用户操作：
1. 选择 API 端点
2. 填写参数
3. 发送请求
4. 查看响应

预期结果：
- 快速测试
- 理解 API
- 调试问题
```

---

### 3. 功能需求

#### 3.1 核心功能

**FR-1：在线代码编辑器**
- **描述**：浏览器内代码编辑
- **优先级**：P0
- **实现方式**：
  - Monaco Editor
  - 语法高亮
  - 代码补全

**FR-2：实时执行环境**
- **描述**：安全执行用户代码
- **优先级**：P0
- **实现方式**：
  - WebAssembly
  - 沙箱环境
  - 资源限制

**FR-3：即时结果展示**
- **描述**：显示执行结果
- **优先级**：P0
- **实现方式**：
  - 输出面板
  - 错误提示
  - 可视化展示

#### 3.2 高级功能

**FR-4：教程系统**
- **描述**：结构化学习路径
- **优先级**：P1
- **实现方式**：
  - 步骤导航
  - 进度保存
  - 交互式练习

**FR-5：代码分享**
- **描述**：分享代码片段
- **优先级**：P1
- **实现方式**：
  - 生成链接
  - 嵌入代码
  - 社交分享

---

### 4. 非功能需求

**NFR-1：安全性**
- 代码沙箱隔离
- 资源使用限制
- 恶意代码防护

**NFR-2：性能**
- 响应时间 < 2 秒
- 支持并发用户
- 资源优化

**NFR-3：可用性**
- 直观的界面
- 清晰的导航
- 错误提示友好

**NFR-4：兼容性**
- 主流浏览器支持
- 移动端适配
- 离线功能

---

### 5. 成功指标

| 指标 | 当前 | 目标 | 测量方法 |
|------|------|------|----------|
| 学习时间 | 2 小时 | 1 小时 | 用户调研 |
| 完成率 | 30% | 60% | 教程完成统计 |
| 参与度 | 低 | 提升 100% | 互动次数 |
| 满意度 | 3.0/5 | 4.5/5 | 用户反馈 |
| 支持请求 | 多 | 减少 50% | 工单统计 |

---

## 🏗️ 技术设计文档（TDD）

### 1. 架构设计

#### 1.1 整体架构

```
┌─────────────────────────────────────────────────────────┐
│                Interactive Documentation                 │
├─────────────────────────────────────────────────────────┤
│  ┌──────────────┐      ┌──────────────┐                │
│  │ Web UI       │─────>│ Execution    │                │
│  │ (React)      │      │ Engine       │                │
│  └──────┬───────┘      └──────┬───────┘                │
│         │                     │                         │
│         ├─> Code Editor      ├─> Sandbox            │
│         │   - Monaco         │   - WASM Runtime     │
│         │   - Syntax         │   - Resource Limits  │
│         │                     │                       │
│         ├─> Output Panel     ├─> Storage            │
│         │   - Results        │   - User Code        │
│         │   - Errors         │   - Progress         │
│         │                     │                       │
│         └─> Tutorial UI      └─> Analytics          │
│             - Steps              │   - Usage Tracking  │
│             - Progress          │   - Performance     │
└─────────────────────────────────────────────────────────┘
```

#### 1.2 组件说明

**Web UI（Web 界面）**
- 职责：用户交互界面
- 关键功能：
  - 代码编辑
  - 结果展示
  - 教程导航

**Execution Engine（执行引擎）**
- 职责：安全执行代码
- 关键功能：
  - 沙箱环境
  - 资源管理
  - 结果收集

---

### 2. 数据模型

#### 2.1 核心数据结构

```python
from dataclasses import dataclass
from typing import List, Dict, Optional, Any
from datetime import datetime
from enum import Enum

class ContentType(Enum):
    """内容类型"""
    TUTORIAL = "tutorial"
    EXAMPLE = "example"
    API_PLAYGROUND = "api_playground"
    EXERCISE = "exercise"

class Difficulty(Enum):
    """难度级别"""
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"

@dataclass
class Tutorial:
    """教程"""
    id: str
    title: str
    description: str
    content_type: ContentType
    difficulty: Difficulty
    estimated_time: int  # 分钟
    steps: List['TutorialStep']
    tags: List[str]
    created_at: datetime

@dataclass
class TutorialStep:
    """教程步骤"""
    id: str
    title: str
    content: str
    code_template: str
    expected_output: Optional[str]
    hints: List[str]
    order: int

@dataclass
class CodeSession:
    """代码会话"""
    id: str
    tutorial_id: Optional[str]
    user_code: str
    language: str
    created_at: datetime
    updated_at: datetime

@dataclass
class ExecutionResult:
    """执行结果"""
    session_id: str
    output: str
    error: Optional[str]
    execution_time: float
    memory_usage: int
    timestamp: datetime
```

#### 2.2 教程配置

```yaml
# tutorials/getting-started.yml

tutorial:
  id: "getting-started"
  title: "快速入门"
  description: "学习 Skill Seekers 基础用法"
  difficulty: "beginner"
  estimated_time: 15
  tags: ["基础", "入门"]
  
steps:
  - id: "step-1"
    title: "安装 Skill Seekers"
    content: |
      首先安装 Skill Seekers：
      
      ```bash
      pip install skill-seekers
      ```
      
      验证安装：
    code_template: |
      import subprocess
      
      # 运行 skill-seekers --version
      result = subprocess.run(
          ["skill-seekers", "--version"],
          capture_output=True,
          text=True
      )
      
      print("版本信息:", result.stdout)
    expected_output: "版本信息: 2.1.1"
    hints:
      - "确保 pip 已更新"
      - "使用虚拟环境更好"
  
  - id: "step-2"
    title: "创建第一个配置"
    content: |
      创建抓取配置文件：
    code_template: |
      import json
      
      config = {
          "name": "example",
          "description": "示例抓取",
          "base_url": "https://example.com",
          "selectors": {
              "main_content": "main",
              "title": "h1"
          },
          "max_pages": 10
      }
      
      # 保存配置
      with open("example.json", "w") as f:
          json.dump(config, f, indent=2)
      
      print("配置文件已创建")
    expected_output: "配置文件已创建"
```

---

### 3. 接口设计

#### 3.1 REST API

```python
from fastapi import FastAPI, HTTPException
from typing import List, Optional

app = FastAPI()

@app.get("/api/v1/tutorials")
async def list_tutorials(
    difficulty: Optional[str] = None,
    tags: Optional[List[str]] = None
) -> List[Tutorial]:
    """获取教程列表"""
    pass

@app.get("/api/v1/tutorials/{tutorial_id}")
async def get_tutorial(tutorial_id: str) -> Tutorial:
    """获取教程详情"""
    pass

@app.post("/api/v1/sessions")
async def create_session(
    tutorial_id: Optional[str] = None,
    code: str = ""
) -> CodeSession:
    """创建代码会话"""
    pass

@app.post("/api/v1/sessions/{session_id}/execute")
async def execute_code(session_id: str) -> ExecutionResult:
    """执行代码"""
    pass

@app.get("/api/v1/sessions/{session_id}")
async def get_session(session_id: str) -> CodeSession:
    """获取会话信息"""
    pass
```

---

### 4. 核心算法

#### 4.1 安全代码执行

```python
import subprocess
import tempfile
import os
import resource
from typing import Dict, Any

class SecureExecutor:
    """安全代码执行器"""
    
    def __init__(self):
        self.max_cpu_time = 5  # 秒
        self.max_memory = 100 * 1024 * 1024  # 100MB
        self.max_output = 1024 * 1024  # 1MB
    
    def execute(self, code: str, language: str = "python") -> Dict[str, Any]:
        """安全执行代码"""
        if language == "python":
            return self._execute_python(code)
        else:
            raise ValueError(f"不支持的语言: {language}")
    
    def _execute_python(self, code: str) -> Dict[str, Any]:
        """执行 Python 代码"""
        # 创建临时文件
        with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
            f.write(code)
            temp_file = f.name
        
        try:
            # 设置资源限制
            def set_limits():
                resource.setrlimit(resource.RLIMIT_CPU, (self.max_cpu_time, self.max_cpu_time))
                resource.setrlimit(resource.RLIMIT_AS, (self.max_memory, self.max_memory))
                resource.setrlimit(resource.RLIMIT_FSIZE, (self.max_output, self.max_output))
            
            # 执行代码
            result = subprocess.run(
                ['python3', temp_file],
                capture_output=True,
                text=True,
                timeout=self.max_cpu_time + 1,
                preexec_fn=set_limits
            )
            
            return {
                "output": result.stdout,
                "error": result.stderr if result.stderr else None,
                "return_code": result.returncode
            }
        
        except subprocess.TimeoutExpired:
            return {
                "output": "",
                "error": "执行超时",
                "return_code": -1
            }
        
        except Exception as e:
            return {
                "output": "",
                "error": str(e),
                "return_code": -1
            }
        
        finally:
            # 清理临时文件
            try:
                os.unlink(temp_file)
            except:
                pass

class WASMExecutor:
    """WebAssembly 执行器"""
    
    def __init__(self):
        # 初始化 Pyodide
        self.pyodide = None
    
    async def initialize(self):
        """初始化 Pyodide"""
        import pyodide
        self.pyodide = await pyodide.loadPackage(['micropip'])
    
    async def execute(self, code: str) -> Dict[str, Any]:
        """在 WASM 中执行代码"""
        if not self.pyodide:
            await self.initialize()
        
        try:
            # 执行代码
            result = await self.pyodide.runPythonAsync(code)
            
            # 捕获输出
            output = self.pyodide.runPython(
                "import sys; sys.stdout.getvalue()"
            )
            
            return {
                "output": output,
                "error": None,
                "return_code": 0
            }
        
        except Exception as e:
            return {
                "output": "",
                "error": str(e),
                "return_code": 1
            }
```

---

### 5. 关键代码实现

#### 5.1 前端组件

```javascript
// src/components/CodeEditor.jsx

import React, { useState, useEffect } from 'react';
import * as monaco from 'monaco-editor';
import { executeCode } from '../api';

const CodeEditor = ({ 
  initialCode = '', 
  language = 'python',
  sessionId,
  onResult 
}) => {
  const [code, setCode] = useState(initialCode);
  const [output, setOutput] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  
  const editorRef = React.useRef(null);
  const monacoRef = React.useRef(null);
  
  useEffect(() => {
    // 初始化 Monaco Editor
    if (editorRef.current && !monacoRef.current) {
      monacoRef.current = monaco.editor.create(editorRef.current, {
        value: code,
        language: language,
        theme: 'vs-dark',
        minimap: { enabled: false },
        scrollBeyondLastLine: false,
        fontSize: 14,
        lineNumbers: 'on',
        automaticLayout: true
      });
      
      // 监听代码变化
      monacoRef.current.onDidChangeModelContent(() => {
        const newCode = monacoRef.current.getValue();
        setCode(newCode);
      });
    }
  }, []);
  
  const handleRun = async () => {
    setLoading(true);
    setError('');
    setOutput('');
    
    try {
      const result = await executeCode(sessionId, code);
      
      if (result.error) {
        setError(result.error);
      } else {
        setOutput(result.output);
      }
      
      onResult && onResult(result);
    } catch (err) {
      setError('执行错误: ' + err.message);
    } finally {
      setLoading(false);
    }
  };
  
  const handleReset = () => {
    setCode(initialCode);
    if (monacoRef.current) {
      monacoRef.current.setValue(initialCode);
    }
    setOutput('');
    setError('');
  };
  
  return (
    <div className="code-editor">
      <div className="editor-toolbar">
        <button 
          className="run-button"
          onClick={handleRun}
          disabled={loading}
        >
          {loading ? '运行中...' : '运行'}
        </button>
        <button 
          className="reset-button"
          onClick={handleReset}
        >
          重置
        </button>
      </div>
      
      <div className="editor-container">
        <div ref={editorRef} className="editor" />
        
        <div className="output-panel">
          <h3>输出</h3>
          {error && (
            <div className="error">
              <pre>{error}</pre>
            </div>
          )}
          {output && (
            <pre className="output">{output}</pre>
          )}
        </div>
      </div>
    </div>
  );
};

export default CodeEditor;
```

#### 5.2 教程组件

```javascript
// src/components/Tutorial.jsx

import React, { useState } from 'react';
import CodeEditor from './CodeEditor';

const Tutorial = ({ tutorial }) => {
  const [currentStep, setCurrentStep] = useState(0);
  const [sessions, setSessions] = useState({});
  
  const step = tutorial.steps[currentStep];
  
  const handleStepComplete = (result) => {
    // 标记步骤完成
    const newSessions = {
      ...sessions,
      [step.id]: {
        ...result,
        completed: true,
        timestamp: new Date()
      }
    };
    setSessions(newSessions);
    
    // 保存进度
    saveProgress(tutorial.id, currentStep, newSessions);
  };
  
  const handleNext = () => {
    if (currentStep < tutorial.steps.length - 1) {
      setCurrentStep(currentStep + 1);
    }
  };
  
  const handlePrevious = () => {
    if (currentStep > 0) {
      setCurrentStep(currentStep - 1);
    }
  };
  
  const progress = (Object.keys(sessions).length / tutorial.steps.length) * 100;
  
  return (
    <div className="tutorial">
      <div className="tutorial-header">
        <h1>{tutorial.title}</h1>
        <p>{tutorial.description}</p>
        
        <div className="progress-bar">
          <div 
            className="progress-fill"
            style={{ width: `${progress}%` }}
          />
        </div>
        
        <span className="progress-text">
          步骤 {currentStep + 1} / {tutorial.steps.length}
        </span>
      </div>
      
      <div className="tutorial-content">
        <div className="step-content">
          <h2>{step.title}</h2>
          <div 
            className="step-description"
            dangerouslySetInnerHTML={{ __html: step.content }}
          />
          
          {step.hints && step.hints.length > 0 && (
            <div className="hints">
              <h4>提示：</h4>
              <ul>
                {step.hints.map((hint, index) => (
                  <li key={index}>{hint}</li>
                ))}
              </ul>
            </div>
          )}
        </div>
        
        <div className="step-code">
          <CodeEditor
            initialCode={step.code_template}
            sessionId={`${tutorial.id}-${step.id}`}
            onResult={handleStepComplete}
          />
        </div>
      </div>
      
      <div className="tutorial-navigation">
        <button 
          onClick={handlePrevious}
          disabled={currentStep === 0}
        >
          上一步
        </button>
        
        <button 
          onClick={handleNext}
          disabled={currentStep === tutorial.steps.length - 1}
        >
          下一步
        </button>
        
        {currentStep === tutorial.steps.length - 1 && (
          <button className="complete-button">
            完成教程
          </button>
        )}
      </div>
    </div>
  );
};

function saveProgress(tutorialId, stepIndex, sessions) {
  // 保存进度到本地存储或服务器
  localStorage.setItem(
    `tutorial-progress-${tutorialId}`,
    JSON.stringify({
      stepIndex,
      sessions,
      timestamp: new Date()
    })
  );
}

export default Tutorial;
```

---

## 6. 集成到现有系统

### 6.1 添加文档路由

```python
# src/skill_seekers/api/server.py

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse

app = FastAPI()

# 挂载静态文件
app.mount("/static", StaticFiles(directory="static"), name="static")

# 交互式文档路由
@app.get("/docs/interactive", response_class=HTMLResponse)
async def interactive_docs():
    """交互式文档页面"""
    with open("static/interactive-docs.html") as f:
        return HTMLResponse(f.read())

@app.get("/docs/tutorials/{tutorial_id}")
async def get_tutorial_page(tutorial_id: str):
    """教程页面"""
    # 返回特定的教程页面
    pass
```

### 6.2 CLI 集成

```python
# src/skill_seekers/cli/main.py

@cli.command()
@click.option('--port', default=3000, help='文档服务端口')
def docs(port):
    """启动交互式文档服务"""
    import uvicorn
    from skill_seekers.api.server import app
    
    print(f"交互式文档已启动: http://localhost:{port}/docs/interactive")
    uvicorn.run(app, host="0.0.0.0", port=port)
```

---

## 7. 配置示例

### 7.1 基础配置

```yaml
# .iflow/interactive_docs.yml

interactive_docs:
  enabled: true
  
  # 执行环境配置
  execution:
    engine: "wasm"  # wasm, docker, subprocess
    timeout: 5  # 秒
    memory_limit: "100MB"
    output_limit: "1MB"
  
  # 编辑器配置
  editor:
    theme: "vs-dark"
    font_size: 14
    tab_size: 4
    word_wrap: true
  
  # 教程配置
  tutorials:
    path: "tutorials"
    auto_save: true
    progress_tracking: true
```

---

## 8. 测试用例

### 8.1 单元测试

```python
# tests/test_interactive_docs.py

import pytest
from skill_seekers.interactive_docs.executor import SecureExecutor

class TestInteractiveDocs:
    """交互式文档测试"""
    
    def test_code_execution(self):
        """测试代码执行"""
        executor = SecureExecutor()
        
        # 测试简单代码
        result = executor.execute('print("Hello, World!")')
        assert result['output'] == "Hello, World!\n"
        assert result['error'] is None
        assert result['return_code'] == 0
    
    def test_execution_timeout(self):
        """测试执行超时"""
        executor = SecureExecutor()
        
        # 测试超时代码
        code = """
import time
time.sleep(10)
print("Done")
"""
        result = executor.execute(code)
        assert result['output'] == ""
        assert "超时" in result['error']
    
    def test_memory_limit(self):
        """测试内存限制"""
        executor = SecureExecutor()
        
        # 测试内存超限代码
        code = """
data = []
for i in range(1000000):
    data.append([0] * 1000)  # 分配大量内存
print("Memory allocated")
"""
        result = executor.execute(code)
        # 应该被内存限制终止
        assert result['return_code'] != 0
```

---

## 9. 实施计划

### 9.1 任务分解

| 任务 | 描述 | 预计时间 | 依赖 |
|------|------|----------|------|
| T1 | 设计交互式文档架构 | 2 小时 | 无 |
| T2 | 实现代码编辑器 | 4 小时 | T1 |
| T3 | 实现执行引擎 | 5 小时 | T1 |
| T4 | 实现教程系统 | 4 小时 | T1 |
| T5 | 创建示例教程 | 6 小时 | T4 |
| T6 | 实现进度追踪 | 3 小时 | T4 |
| T7 | 集成到现有系统 | 2 小时 | T2, T3 |
| T8 | 性能优化 | 3 小时 | T7 |
| T9 | 编写测试 | 4 小时 | T2, T3, T4 |
| T10 | 部署和文档 | 2 小时 | T9 |

**总计**：35 小时（约 4-5 个工作日）

### 9.2 里程碑

- **M1**（2 天）：完成核心功能（T1-T3）
- **M2**（3 天）：完成教程系统（T4-T6）
- **M3**（4-5 天）：完成集成和优化（T7-T10）

---

## 10. 风险评估

| 风险 | 概率 | 影响 | 缓解措施 |
|------|------|------|----------|
| 安全漏洞 | 中 | 高 | 1. 沙箱隔离<br>2. 资源限制<br>3. 代码审核 |
| 性能问题 | 中 | 中 | 1. 异步执行<br>2. 缓存优化<br>3. 负载均衡 |
| 内容维护 | 高 | 中 | 1. 自动化测试<br>2. 社区贡献<br>3. 定期更新 |
| 浏览器兼容 | 中 | 低 | 1. Polyfill<br>2. 渐进增强<br>3. 降级方案 |

---

## 11. 成功指标

### 11.1 功能指标

- ✅ 在线代码编辑
- ✅ 安全代码执行
- ✅ 交互式教程
- ✅ 进度追踪
- ✅ 代码分享

### 11.2 用户体验指标

- ✅ 学习时间减少 50%
- ✅ 完成率 > 60%
- ✅ 满意度 > 4.5/5
- ✅ 参与度提升 100%

### 11.3 技术指标

- ✅ 响应时间 < 2 秒
- ✅ 支持并发用户
- ✅ 安全性保证
- ✅ 跨浏览器兼容

---

**文档版本**：1.0  
**创建日期**：2025-12-18  
**最后更新**：2025-12-18  
**状态**：待实施