# Mem0 Demo 使用指南

## 项目概述

这个项目演示了如何使用 mem0 进行记忆管理，集成了 Ollama 本地 LLM 和 Qdrant 向量数据库。项目遵循官方 mem0 的 API 风格，支持多种消息格式。

## 快速开始

### 1. 启动服务

```bash
# 启动 Ollama 服务
ollama serve

# 启动 Qdrant 服务
docker run -d --name qdrant -p 6333:6333 -p 6334:6334 -v $(pwd)/qdrant_storage:/qdrant/storage qdrant/qdrant:latest
```

### 2. 设置环境

```bash
# 激活 conda 环境
conda activate mem0-demo

# 运行 demo
python demo.py
```

## 内存管理功能

### 支持的消息格式

#### 1. 字符串格式
```python
memory_manager.add_memory("I love Python programming", user_id="user1")
```

#### 2. 对话对格式（元组）
```python
memory_manager.add_memory(
    ("What's your favorite language?", "I love Python!"),
    user_id="user1",
    metadata={"category": "preferences"}
)
```

#### 3. 对话链格式（消息列表）
```python
messages = [
    {"role": "user", "content": "Hello, how are you?"},
    {"role": "assistant", "content": "I'm doing great, thanks for asking!"},
    {"role": "user", "content": "What can you help me with?"},
    {"role": "assistant", "content": "I can help you with programming, AI, and many other topics!"}
]
memory_manager.add_memory(messages, user_id="user1", metadata={"category": "conversation"})
```

#### 4. 原始存储（无推理）
```python
memory_manager.add_memory("Raw data", user_id="user1", infer=False)
```

### 辅助方法

#### 添加用户消息
```python
memory_manager.add_user_message("I'm working on a project", user_id="user1")
```

#### 添加对话记忆
```python
memory_manager.add_conversation_memory("Question", "Answer", user_id="user1")
```

#### 添加对话链
```python
conversation = [
    {"role": "user", "content": "Hello"},
    {"role": "assistant", "content": "Hi there"},
    {"role": "user", "content": "How are you?"}
]
memory_manager.add_conversation_chain(conversation, user_id="user1")
```

### 搜索和检索

#### 搜索记忆
```python
memories = memory_manager.search_memories("programming", user_id="user1", limit=5)
```

#### 获取所有记忆
```python
all_memories = memory_manager.get_all_memories(user_id="user1")
```

#### 更新记忆
```python
memory_manager.update_memory(memory_id, "Updated content", user_id="user1")
```

#### 删除记忆
```python
memory_manager.delete_memory(memory_id, user_id="user1")
```

## 交互式 Demo

运行 `python demo.py` 后，可以使用以下命令：

- `add <text>` - 添加新记忆（字符串格式）
- `user <message>` - 添加用户消息
- `conv <user_msg> | <assistant_msg>` - 添加对话对
- `search <query>` - 搜索记忆
- `list` - 列出所有记忆
- `stats` - 显示系统统计
- `quit` - 退出 demo

## 示例脚本

### 基本使用示例
```bash
python example_usage.py
```

### 新功能测试
```bash
python test_new_features.py
```

### 集成测试
```bash
python test_integration.py
```

## 测试

运行所有测试：
```bash
python -m pytest tests/ -v
```

运行特定测试：
```bash
python -m pytest tests/test_memory_manager.py -v
```

## 配置

可以通过环境变量配置系统：

```bash
# Ollama 配置
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.1

# Qdrant 配置
QDRANT_URL=http://localhost:6333
QDRANT_API_KEY=

# Mem0 配置
MEM0_DEBUG=True
```

## 项目结构

```
mem0-demo/
├── src/mem0_demo/           # 主要代码
│   ├── memory_manager.py    # 内存管理类
│   └── ollama_client.py     # Ollama 客户端
├── tests/                   # 测试文件
├── demo.py                  # 交互式 demo
├── example_usage.py         # 使用示例
├── test_new_features.py     # 新功能测试
├── test_integration.py      # 集成测试
├── requirements.txt         # 依赖包
└── README.md               # 项目文档
```

## 特性

- ✅ 支持多种消息格式（字符串、元组、消息列表）
- ✅ 遵循官方 mem0 API 风格
- ✅ 支持元数据附加
- ✅ 支持推理开关
- ✅ 完整的测试覆盖
- ✅ 交互式 demo
- ✅ 详细的文档和示例

## 故障排除

### 常见问题

1. **Ollama 服务未运行**
   ```bash
   ollama serve
   ```

2. **Qdrant 服务未运行**
   ```bash
   docker ps  # 检查容器状态
   curl http://localhost:6333/collections  # 测试 API
   ```

3. **模型未找到**
   ```bash
   ollama list  # 检查可用模型
   ollama pull llama3.1  # 下载模型
   ```

4. **向量维度错误**
   - 确保 Qdrant 集合使用正确的维度（4096 for llama3.1）
   - 删除现有集合并重新创建

### 调试模式

启用调试模式：
```bash
export MEM0_DEBUG=True
python demo.py
```

## 贡献

1. Fork 项目
2. 创建功能分支
3. 添加测试
4. 提交更改
5. 创建 Pull Request

## 许可证

请查看各个组件的许可证：
- [mem0](https://github.com/mem0ai/mem0)
- [Ollama](https://github.com/ollama/ollama)
- [Qdrant](https://github.com/qdrant/qdrant)
