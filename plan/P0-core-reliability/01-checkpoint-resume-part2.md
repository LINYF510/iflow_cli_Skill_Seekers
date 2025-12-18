# 断点续传和恢复机制（续）

## 5.2 RecoveryEngine 实现

```python
# core/checkpoint/recovery.py

from typing import Optional, Dict, List
from pathlib import Path
import hashlib

class LocalRecoveryEngine(RecoveryEngine):
    """本地恢复引擎实现"""
    
    def __init__(self, checkpoint_manager: CheckpointManager):
        self.checkpoint_manager = checkpoint_manager
        self.validator = RecoveryValidator()
    
    def detect_checkpoint(
        self,
        config_path: str,
        output_dir: str
    ) -> Optional[Checkpoint]:
        """检测可恢复的检查点"""
        # 计算配置哈希
        config_hash = self._hash_file(config_path)
        
        # 查找匹配的检查点
        checkpoints = self.checkpoint_manager.list_checkpoints(
            config_path=config_path
        )
        
        # 过滤有效的检查点
        valid_checkpoints = []
        for checkpoint in checkpoints:
            # 检查配置一致性
            if checkpoint.config_hash != config_hash:
                continue
            
            # 检查输出目录
            if checkpoint.output_dir != output_dir:
                continue
            
            # 检查状态
            if checkpoint.status not in [CheckpointStatus.ACTIVE, CheckpointStatus.FAILED]:
                continue
            
            # 检查是否过期（7 天）
            age = datetime.now() - checkpoint.timestamp
            if age.days > 7:
                continue
            
            valid_checkpoints.append(checkpoint)
        
        # 返回最新的检查点
        if valid_checkpoints:
            return max(valid_checkpoints, key=lambda c: c.timestamp)
        
        return None
    
    def recover_state(self, checkpoint: Checkpoint) -> Dict:
        """恢复抓取状态"""
        print(f"\n🔄 恢复检查点: {checkpoint.id}")
        print(f"📊 进度: {checkpoint.completed_pages}/{checkpoint.total_pages} ({checkpoint.progress_percentage:.1f}%)")
        print(f"⏱  保存时间: {self._format_time_ago(checkpoint.timestamp)}")
        
        # 验证检查点
        print("\n✓ 验证检查点...")
        is_valid, errors = self.validator.validate(checkpoint)
        
        if not is_valid:
            print("⚠️  检查点验证失败:")
            for error in errors:
                print(f"  - {error}")
            
            # 尝试修复
            print("\n🔧 尝试修复检查点...")
            checkpoint = self._repair_checkpoint(checkpoint)
            
            if not checkpoint:
                raise ValueError("无法修复检查点")
            
            print("✓ 检查点已修复")
        
        # 重建状态
        print("\n✓ 重建抓取状态...")
        state = {
            'total_pages': checkpoint.total_pages,
            'completed_pages': checkpoint.completed_pages,
            'failed_pages': checkpoint.failed_pages,
            'progress_percentage': checkpoint.progress_percentage,
            'pages': checkpoint.pages,
            'queue': checkpoint.queue,
            'start_time': checkpoint.start_time,
            'elapsed_time': checkpoint.elapsed_time,
            'estimated_remaining': checkpoint.estimated_remaining,
            'memory_usage': checkpoint.memory_usage,
            'disk_usage': checkpoint.disk_usage,
            'network_bytes': checkpoint.network_bytes,
            'errors': checkpoint.errors,
            'warnings': checkpoint.warnings,
            'metadata': checkpoint.metadata
        }
        
        # 统计信息
        valid_pages = sum(1 for p in checkpoint.pages if p.status == 'processed')
        failed_pages = sum(1 for p in checkpoint.pages if p.status == 'failed')
        pending_pages = len(checkpoint.queue)
        
        print(f"  ✓ 有效页面: {valid_pages}")
        print(f"  ⚠️  失败页面: {failed_pages}")
        print(f"  📋 待处理: {pending_pages}")
        
        # 计算节省的时间
        saved_time = self._estimate_saved_time(checkpoint)
        print(f"\n💡 预计节省时间: {self._format_duration(saved_time)}")
        
        return state
    
    def validate_recovery(
        self,
        checkpoint: Checkpoint,
        recovered_state: Dict
    ) -> bool:
        """验证恢复结果"""
        # 检查关键字段
        required_fields = [
            'total_pages', 'completed_pages', 'pages', 'queue'
        ]
        
        for field in required_fields:
            if field not in recovered_state:
                print(f"❌ 缺少字段: {field}")
                return False
        
        # 检查数据一致性
        if recovered_state['completed_pages'] != checkpoint.completed_pages:
            print(f"❌ 已完成页面数不一致")
            return False
        
        if len(recovered_state['queue']) != len(checkpoint.queue):
            print(f"❌ 队列长度不一致")
            return False
        
        return True
    
    def repair_checkpoint(
        self,
        checkpoint: Checkpoint
    ) -> Optional[Checkpoint]:
        """修复损坏的检查点"""
        print("\n🔧 修复检查点...")
        
        # 1. 修复页面状态
        valid_pages = []
        invalid_count = 0
        
        for page in checkpoint.pages:
            if self._is_valid_page(page):
                valid_pages.append(page)
            else:
                invalid_count += 1
        
        if invalid_count > 0:
            print(f"  ⚠️  跳过 {invalid_count} 个无效页面")
        
        checkpoint.pages = valid_pages
        
        # 2. 重建队列
        processed_urls = {p.url for p in valid_pages if p.status == 'processed'}
        failed_urls = {p.url for p in valid_pages if p.status == 'failed'}
        
        # 从原队列中移除已处理的
        new_queue = [url for url in checkpoint.queue if url not in processed_urls]
        
        # 将失败的页面加回队列（重试）
        new_queue.extend(failed_urls)
        
        checkpoint.queue = new_queue
        
        # 3. 重新计算统计
        checkpoint.completed_pages = sum(
            1 for p in valid_pages if p.status == 'processed'
        )
        checkpoint.failed_pages = sum(
            1 for p in valid_pages if p.status == 'failed'
        )
        checkpoint.progress_percentage = (
            checkpoint.completed_pages / checkpoint.total_pages * 100
            if checkpoint.total_pages > 0 else 0
        )
        
        # 4. 验证修复结果
        is_valid, errors = self.validator.validate(checkpoint)
        
        if is_valid:
            print("✓ 检查点修复成功")
            # 保存修复后的检查点
            self.checkpoint_manager.save_checkpoint(checkpoint)
            return checkpoint
        else:
            print("❌ 检查点修复失败:")
            for error in errors:
                print(f"  - {error}")
            return None
    
    # 辅助方法
    
    def _hash_file(self, file_path: str) -> str:
        """计算文件哈希"""
        with open(file_path, 'rb') as f:
            return hashlib.sha256(f.read()).hexdigest()
    
    def _format_time_ago(self, timestamp: datetime) -> str:
        """格式化时间差"""
        delta = datetime.now() - timestamp
        
        if delta.days > 0:
            return f"{delta.days} 天前"
        elif delta.seconds >= 3600:
            hours = delta.seconds // 3600
            return f"{hours} 小时前"
        elif delta.seconds >= 60:
            minutes = delta.seconds // 60
            return f"{minutes} 分钟前"
        else:
            return "刚刚"
    
    def _estimate_saved_time(self, checkpoint: Checkpoint) -> float:
        """估算节省的时间"""
        if checkpoint.total_pages == 0:
            return 0.0
        
        # 基于已完成的页面和已用时间估算
        pages_per_second = checkpoint.completed_pages / checkpoint.elapsed_time
        saved_pages = checkpoint.completed_pages
        saved_time = saved_pages / pages_per_second if pages_per_second > 0 else 0
        
        return saved_time
    
    def _format_duration(self, seconds: float) -> str:
        """格式化时长"""
        if seconds >= 3600:
            hours = int(seconds // 3600)
            minutes = int((seconds % 3600) // 60)
            return f"{hours} 小时 {minutes} 分钟"
        elif seconds >= 60:
            minutes = int(seconds // 60)
            return f"{minutes} 分钟"
        else:
            return f"{int(seconds)} 秒"
    
    def _is_valid_page(self, page: PageState) -> bool:
        """检查页面是否有效"""
        if not page.url or not page.status:
            return False
        
        valid_statuses = ['pending', 'fetched', 'processed', 'failed']
        return page.status in valid_statuses
```

---

## 6. 集成到现有系统

### 6.1 修改 Scraper

```python
# src/skill_seekers/cli/doc_scraper.py

from core.checkpoint.manager import LocalCheckpointManager
from core.checkpoint.recovery import LocalRecoveryEngine

class DocumentScraper:
    """文档抓取器（支持检查点）"""
    
    def __init__(self, config_path: str):
        self.config_path = config_path
        self.config = self.load_config(config_path)
        
        # 初始化检查点管理器
        self.checkpoint_manager = LocalCheckpointManager()
        self.recovery_engine = LocalRecoveryEngine(self.checkpoint_manager)
        
        # 检查点配置
        self.checkpoint_interval = self.config.get('checkpoint', {}).get('interval', 1000)
        self.checkpoint_enabled = self.config.get('checkpoint', {}).get('enabled', True)
        
        # 状态
        self.state = {
            'total_pages': 0,
            'completed_pages': 0,
            'failed_pages': 0,
            'pages': [],
            'queue': [],
            'start_time': datetime.now(),
            'elapsed_time': 0.0
        }
        
        self.current_checkpoint = None
    
    def scrape(self, resume: bool = True, checkpoint_id: Optional[str] = None):
        """执行抓取（支持恢复）"""
        
        # 1. 检查是否可以恢复
        if resume and not checkpoint_id:
            checkpoint = self.recovery_engine.detect_checkpoint(
                self.config_path,
                self.config['output_dir']
            )
            
            if checkpoint:
                # 询问用户是否恢复
                if self._prompt_resume(checkpoint):
                    self.state = self.recovery_engine.recover_state(checkpoint)
                    self.current_checkpoint = checkpoint
        
        # 2. 手动指定检查点
        elif checkpoint_id:
            checkpoint = self.checkpoint_manager.load_checkpoint(checkpoint_id)
            if checkpoint:
                self.state = self.recovery_engine.recover_state(checkpoint)
                self.current_checkpoint = checkpoint
        
        # 3. 开始抓取
        try:
            self._scrape_loop()
        except KeyboardInterrupt:
            print("\n\n⚠️  用户中断抓取")
            self._save_checkpoint()
            print("✓ 检查点已保存，下次可以恢复")
        except Exception as e:
            print(f"\n\n❌ 抓取失败: {e}")
            self._save_checkpoint()
            raise
    
    def _scrape_loop(self):
        """抓取循环"""
        pages_since_checkpoint = 0
        
        while self.state['queue']:
            url = self.state['queue'].pop(0)
            
            try:
                # 抓取页面
                page_data = self._fetch_page(url)
                
                # 更新状态
                self.state['completed_pages'] += 1
                self.state['pages'].append(PageState(
                    url=url,
                    status='processed',
                    retry_count=0,
                    last_attempt=datetime.now(),
                    content_hash=self._hash_content(page_data),
                    error=None
                ))
                
                pages_since_checkpoint += 1
                
                # 定期保存检查点
                if self.checkpoint_enabled and pages_since_checkpoint >= self.checkpoint_interval:
                    self._save_checkpoint()
                    pages_since_checkpoint = 0
                
            except Exception as e:
                # 记录失败
                self.state['failed_pages'] += 1
                self.state['pages'].append(PageState(
                    url=url,
                    status='failed',
                    retry_count=1,
                    last_attempt=datetime.now(),
                    content_hash=None,
                    error=str(e)
                ))
        
        # 最终检查点
        self._save_checkpoint(completed=True)
    
    def _save_checkpoint(self, completed: bool = False):
        """保存检查点"""
        if not self.checkpoint_enabled:
            return
        
        # 更新状态
        self.state['elapsed_time'] = (datetime.now() - self.state['start_time']).total_seconds()
        self.state['progress_percentage'] = (
            self.state['completed_pages'] / self.state['total_pages'] * 100
            if self.state['total_pages'] > 0 else 0
        )
        
        # 创建或更新检查点
        if self.current_checkpoint:
            # 更新现有检查点
            checkpoint = self.current_checkpoint
            checkpoint.completed_pages = self.state['completed_pages']
            checkpoint.failed_pages = self.state['failed_pages']
            checkpoint.progress_percentage = self.state['progress_percentage']
            checkpoint.pages = self.state['pages']
            checkpoint.queue = self.state['queue']
            checkpoint.elapsed_time = self.state['elapsed_time']
            
            if completed:
                checkpoint.status = CheckpointStatus.COMPLETED
        else:
            # 创建新检查点
            checkpoint = self.checkpoint_manager.create_checkpoint(
                self.config_path,
                self.config['output_dir'],
                self.state
            )
            self.current_checkpoint = checkpoint
        
        # 保存
        success = self.checkpoint_manager.save_checkpoint(checkpoint)
        
        if success:
            print(f"✓ 检查点已保存 ({checkpoint.completed_pages}/{checkpoint.total_pages})")
        else:
            print(f"⚠️  检查点保存失败")
    
    def _prompt_resume(self, checkpoint: Checkpoint) -> bool:
        """询问用户是否恢复"""
        print(f"\n✓ 发现检查点 ({checkpoint.completed_pages}/{checkpoint.total_pages} 页，{checkpoint.progress_percentage:.1f}%)")
        print(f"⏱  保存时间: {self._format_time_ago(checkpoint.timestamp)}")
        
        # 估算剩余时间
        if checkpoint.estimated_remaining > 0:
            remaining = self._format_duration(checkpoint.estimated_remaining)
            print(f"📊 估计剩余时间: {remaining}")
        
        # 询问用户
        response = input("\n是否从检查点恢复？(Y/n): ").strip().lower()
        return response in ['', 'y', 'yes']
```

### 6.2 添加 CLI 命令

```python
# src/skill_seekers/cli/main.py

import click

@click.group()
def cli():
    """Skill Seekers CLI"""
    pass

@cli.group()
def checkpoint():
    """检查点管理"""
    pass

@checkpoint.command('list')
@click.option('--config', help='配置文件路径')
@click.option('--status', type=click.Choice(['active', 'completed', 'failed', 'expired']))
def list_checkpoints(config, status):
    """列出检查点"""
    manager = LocalCheckpointManager()
    
    # 转换状态
    status_enum = CheckpointStatus(status) if status else None
    
    # 列出检查点
    checkpoints = manager.list_checkpoints(
        config_path=config,
        status=status_enum
    )
    
    if not checkpoints:
        print("未找到检查点")
        return
    
    # 显示检查点列表
    print(f"\n找到 {len(checkpoints)} 个检查点:\n")
    
    for cp in checkpoints:
        print(f"ID: {cp.id}")
        print(f"  配置: {cp.config_path}")
        print(f"  进度: {cp.completed_pages}/{cp.total_pages} ({cp.progress_percentage:.1f}%)")
        print(f"  状态: {cp.status.value}")
        print(f"  时间: {cp.timestamp.strftime('%Y-%m-%d %H:%M:%S')}")
        print()

@checkpoint.command('clean')
@click.option('--older-than', default=7, help='删除多少天前的检查点')
@click.option('--keep-completed', is_flag=True, help='保留已完成的检查点')
def clean_checkpoints(older_than, keep_completed):
    """清理旧检查点"""
    manager = LocalCheckpointManager()
    
    deleted = manager.cleanup_checkpoints(
        older_than_days=older_than,
        keep_completed=keep_completed
    )
    
    print(f"✓ 已删除 {deleted} 个检查点")

@checkpoint.command('verify')
@click.argument('checkpoint_id')
def verify_checkpoint(checkpoint_id):
    """验证检查点完整性"""
    manager = LocalCheckpointManager()
    
    is_valid = manager.verify_checkpoint(checkpoint_id)
    
    if is_valid:
        print(f"✓ 检查点 {checkpoint_id} 验证通过")
    else:
        print(f"❌ 检查点 {checkpoint_id} 验证失败")

@cli.command('scrape')
@click.option('--config', required=True, help='配置文件路径')
@click.option('--resume/--no-resume', default=True, help='是否自动恢复')
@click.option('--checkpoint', help='指定检查点 ID')
@click.option('--fresh', is_flag=True, help='强制重新开始')
def scrape(config, resume, checkpoint, fresh):
    """抓取文档"""
    scraper = DocumentScraper(config)
    
    if fresh:
        # 强制重新开始
        scraper.scrape(resume=False)
    elif checkpoint:
        # 从指定检查点恢复
        scraper.scrape(resume=True, checkpoint_id=checkpoint)
    else:
        # 自动检测恢复
        scraper.scrape(resume=resume)
```

---

## 7. 配置示例

### 7.1 启用检查点

```yaml
# .iflow/config.yml

checkpoint:
  enabled: true                # 启用检查点
  interval: 1000               # 每 1000 页保存一次
  compression: true            # 启用压缩
  retention_days: 7            # 保留 7 天
  
  # 高级选项
  incremental: true            # 增量检查点
  distributed: false           # 分布式检查点（需要 Redis）
  
  # 自动清理
  auto_cleanup: true
  cleanup_schedule: "0 2 * * *"  # 每天凌晨 2 点清理
```

### 7.2 配置文件中的检查点设置

```json
// configs/godot.json

{
  "name": "godot",
  "base_url": "https://docs.godotengine.org/",
  "max_pages": 40000,
  
  "checkpoint": {
    "enabled": true,
    "interval": 1000,
    "compression": true
  }
}
```

---

## 8. 测试用例

### 8.1 单元测试

```python
# tests/test_checkpoint.py

import pytest
from datetime import datetime, timedelta
from core.checkpoint.manager import LocalCheckpointManager
from core.checkpoint.recovery import LocalRecoveryEngine

class TestCheckpointManager:
    """检查点管理器测试"""
    
    @pytest.fixture
    def manager(self, tmp_path):
        """创建测试管理器"""
        return LocalCheckpointManager(base_dir=str(tmp_path))
    
    def test_create_checkpoint(self, manager):
        """测试创建检查点"""
        state = {
            'total_pages': 1000,
            'completed_pages': 500,
            'pages': [],
            'queue': []
        }
        
        checkpoint = manager.create_checkpoint(
            config_path="configs/test.json",
            output_dir="output/test",
            state=state
        )
        
        assert checkpoint.id is not None
        assert checkpoint.total_pages == 1000
        assert checkpoint.completed_pages == 500
    
    def test_save_and_load_checkpoint(self, manager):
        """测试保存和加载检查点"""
        # 创建检查点
        state = {'total_pages': 1000, 'completed_pages': 500, 'pages': [], 'queue': []}
        checkpoint = manager.create_checkpoint("configs/test.json", "output/test", state)
        
        # 保存
        success = manager.save_checkpoint(checkpoint)
        assert success
        
        # 加载
        loaded = manager.load_checkpoint(checkpoint.id)
        assert loaded is not None
        assert loaded.id == checkpoint.id
        assert loaded.completed_pages == 500
    
    def test_list_checkpoints(self, manager):
        """测试列出检查点"""
        # 创建多个检查点
        for i in range(3):
            state = {'total_pages': 1000, 'completed_pages': i * 100, 'pages': [], 'queue': []}
            checkpoint = manager.create_checkpoint(f"configs/test{i}.json", "output/test", state)
            manager.save_checkpoint(checkpoint)
        
        # 列出所有
        all_checkpoints = manager.list_checkpoints()
        assert len(all_checkpoints) == 3
        
        # 按配置过滤
        filtered = manager.list_checkpoints(config_path="configs/test0.json")
        assert len(filtered) == 1
    
    def test_cleanup_checkpoints(self, manager):
        """测试清理检查点"""
        # 创建旧检查点
        state = {'total_pages': 1000, 'completed_pages': 500, 'pages': [], 'queue': []}
        checkpoint = manager.create_checkpoint("configs/test.json", "output/test", state)
        checkpoint.timestamp = datetime.now() - timedelta(days=10)  # 10 天前
        manager.save_checkpoint(checkpoint)
        
        # 清理
        deleted = manager.cleanup_checkpoints(older_than_days=7)
        assert deleted == 1
        
        # 验证已删除
        loaded = manager.load_checkpoint(checkpoint.id)
        assert loaded is None

class TestRecoveryEngine:
    """恢复引擎测试"""
    
    @pytest.fixture
    def engine(self, tmp_path):
        """创建测试引擎"""
        manager = LocalCheckpointManager(base_dir=str(tmp_path))
        return LocalRecoveryEngine(manager)
    
    def test_detect_checkpoint(self, engine):
        """测试检测检查点"""
        # 创建检查点
        state = {'total_pages': 1000, 'completed_pages': 500, 'pages': [], 'queue': []}
        checkpoint = engine.checkpoint_manager.create_checkpoint(
            "configs/test.json",
            "output/test",
            state
        )
        engine.checkpoint_manager.save_checkpoint(checkpoint)
        
        # 检测
        detected = engine.detect_checkpoint("configs/test.json", "output/test")
        assert detected is not None
        assert detected.id == checkpoint.id
    
    def test_recover_state(self, engine):
        """测试恢复状态"""
        # 创建检查点
        state = {
            'total_pages': 1000,
            'completed_pages': 500,
            'pages': [],
            'queue': ['url1', 'url2']
        }
        checkpoint = engine.checkpoint_manager.create_checkpoint(
            "configs/test.json",
            "output/test",
            state
        )
        
        # 恢复
        recovered = engine.recover_state(checkpoint)
        assert recovered['total_pages'] == 1000
        assert recovered['completed_pages'] == 500
        assert len(recovered['queue']) == 2
```

### 8.2 集成测试

```python
# tests/test_checkpoint_integration.py

import pytest
from src.skill_seekers.cli.doc_scraper import DocumentScraper

class TestCheckpointIntegration:
    """检查点集成测试"""
    
    def test_scrape_with_checkpoint(self, tmp_path):
        """测试带检查点的抓取"""
        # 创建测试配置
        config_path = tmp_path / "test.json"
        config_path.write_text(json.dumps({
            'name': 'test',
            'base_url': 'http://example.com',
            'output_dir': str(tmp_path / 'output'),
            'max_pages': 100,
            'checkpoint': {
                'enabled': True,
                'interval': 10
            }
        }))
        
        # 创建抓取器
        scraper = DocumentScraper(str(config_path))
        
        # 模拟抓取（抓取 50 页后中断）
        scraper.state['total_pages'] = 100
        for i in range(50):
            scraper.state['completed_pages'] += 1
            if i % 10 == 0:
                scraper._save_checkpoint()
        
        # 验证检查点已保存
        assert scraper.current_checkpoint is not None
        assert scraper.current_checkpoint.completed_pages == 50
        
        # 创建新的抓取器（模拟重启）
        scraper2 = DocumentScraper(str(config_path))
        
        # 检测检查点
        checkpoint = scraper2.recovery_engine.detect_checkpoint(
            str(config_path),
            str(tmp_path / 'output')
        )
        
        assert checkpoint is not None
        assert checkpoint.completed_pages == 50
        
        # 恢复状态
        state = scraper2.recovery_engine.recover_state(checkpoint)
        assert state['completed_pages'] == 50
```

---

## 9. 实施计划

### 9.1 任务分解

| 任务 | 描述 | 预计时间 | 依赖 |
|------|------|----------|------|
| T1 | 设计数据模型 | 2 小时 | 无 |
| T2 | 实现 CheckpointManager | 4 小时 | T1 |
| T3 | 实现 RecoveryEngine | 4 小时 | T1 |
| T4 | 实现压缩和增量 | 3 小时 | T2 |
| T5 | 集成到 Scraper | 3 小时 | T2, T3 |
| T6 | 添加 CLI 命令 | 2 小时 | T2, T3 |
| T7 | 编写单元测试 | 4 小时 | T2-T6 |
| T8 | 编写集成测试 | 3 小时 | T5 |
| T9 | 文档和示例 | 2 小时 | T5-T8 |
| T10 | 性能优化 | 2 小时 | T7, T8 |

**总计**：29 小时（约 3-4 个工作日）

### 9.2 里程碑

- **M1**（1 天）：核心功能完成（T1-T4）
- **M2**（2 天）：集成和 CLI 完成（T5-T6）
- **M3**（3 天）：测试完成（T7-T8）
- **M4**（3-4 天）：文档和优化完成（T9-T10）

---

## 10. 风险评估

| 风险 | 概率 | 影响 | 缓解措施 |
|------|------|------|----------|
| 检查点文件损坏 | 中 | 高 | 实现验证和修复机制 |
| 性能影响 | 低 | 中 | 使用增量和压缩 |
| 磁盘空间不足 | 低 | 中 | 自动清理旧检查点 |
| 并发写入冲突 | 中 | 高 | 使用文件锁 |
| 恢复失败 | 低 | 高 | 多重验证和降级策略 |

---

## 11. 成功指标

### 11.1 功能指标

- ✅ 检查点保存成功率 > 99%
- ✅ 恢复成功率 > 99%
- ✅ 数据丢失率 = 0%

### 11.2 性能指标

- ✅ 检查点保存时间 < 1 秒
- ✅ 恢复加载时间 < 5 秒
- ✅ 对抓取速度的影响 < 5%

### 11.3 用户体验指标

- ✅ 用户满意度 > 4.5/5
- ✅ 时间节省 > 60%
- ✅ 支持工单减少 > 50%

---

**文档版本**：1.0  
**创建日期**：2025-12-18  
**最后更新**：2025-12-18  
**状态**：待实施
