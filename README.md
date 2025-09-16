# Mem0 Demo with Ollama and Qdrant

This project demonstrates how to use [mem0](https://github.com/mem0ai/mem0) for memory management with local LLM models via Ollama and vector storage via Qdrant.

## Features

- **Memory Management**: Store, search, and manage memories using mem0
- **Local LLM**: Use Ollama with llama3.1 model for text generation and embeddings
- **Vector Storage**: Store embeddings in Qdrant vector database
- **Interactive Demo**: Command-line interface for testing memory operations
- **Comprehensive Testing**: Full test suite with pytest

## Prerequisites

Before running this demo, ensure you have the following installed and running:

1. **Ollama** with llama3.1 model
2. **Docker** for running Qdrant
3. **Conda** for environment management
4. **Python 3.11+**

## Quick Start

### 1. Start Required Services

#### Start Ollama Service
```bash
ollama serve
```

#### Start Qdrant with Docker
```bash
docker run -d --name qdrant -p 6333:6333 -p 6334:6334 -v $(pwd)/qdrant_storage:/qdrant/storage qdrant/qdrant:latest
```

### 2. Setup Environment

```bash
# Create conda environment
conda create -n mem0-demo python=3.11 -y

# Activate environment
conda activate mem0-demo

# Install dependencies
pip install -r requirements.txt
```

### 3. Run the Demo

```bash
python demo.py
```

## Project Structure

```
mem0-demo/
├── src/
│   └── mem0_demo/
│       ├── __init__.py
│       ├── memory_manager.py    # Main memory management class
│       └── ollama_client.py     # Ollama client wrapper
├── tests/
│   ├── __init__.py
│   ├── test_memory_manager.py   # Memory manager tests
│   └── test_ollama_client.py    # Ollama client tests
├── docs/                        # Documentation
├── config/                      # Configuration files
├── demo.py                      # Interactive demo script
├── requirements.txt             # Python dependencies
├── config.env.example          # Environment variables template
└── README.md                   # This file
```

## Usage

### Basic Memory Operations

```python
from src.mem0_demo import MemoryManager

# Initialize memory manager
memory_manager = MemoryManager()

# Add memories using different formats (following official mem0 style)

# 1. Single string message
result = memory_manager.add_memory("I love programming in Python", user_id="user1")

# 2. Conversation pair (tuple)
result = memory_manager.add_memory(
    ("What's your favorite language?", "I love Python!"),
    user_id="user1",
    metadata={"category": "preferences"}
)

# 3. Conversation chain (list of message dictionaries)
messages = [
    {"role": "user", "content": "Hello, how are you?"},
    {"role": "assistant", "content": "I'm doing great, thanks for asking!"},
    {"role": "user", "content": "What can you help me with?"},
    {"role": "assistant", "content": "I can help you with programming, AI, and many other topics!"}
]
result = memory_manager.add_memory(messages, user_id="user1", metadata={"category": "conversation"})

# 4. Raw storage without inference
result = memory_manager.add_memory("Raw data", user_id="user1", infer=False)

# 5. Using helper methods
result = memory_manager.add_user_message("I'm working on a project", user_id="user1")
result = memory_manager.add_conversation_memory("Question", "Answer", user_id="user1")

# Search memories
memories = memory_manager.search_memories("programming", user_id="user1")

# Get all memories
all_memories = memory_manager.get_all_memories(user_id="user1")

# Update a memory
memory_manager.update_memory(memory_id, "Updated content", user_id="user1")

# Delete a memory
memory_manager.delete_memory(memory_id, user_id="user1")
```

### Interactive Demo Commands

When running `python demo.py`, you can use these commands:

- `add <text>` - Add a new memory (string format)
- `user <message>` - Add a user message
- `conv <user_msg> | <assistant_msg>` - Add a conversation pair
- `search <query>` - Search memories
- `list` - List all memories
- `stats` - Show system statistics
- `quit` - Exit the demo

## Configuration

The system can be configured through environment variables. Copy `config.env.example` to `config.env` and modify as needed:

```bash
# Ollama Configuration
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.1

# Qdrant Configuration
QDRANT_URL=http://localhost:6333
QDRANT_API_KEY=

# Mem0 Configuration
MEM0_DEBUG=True
```

## Testing

Run the test suite:

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src

# Run specific test file
pytest tests/test_memory_manager.py
```

## Architecture

### Components

1. **MemoryManager**: Main class that orchestrates memory operations
2. **OllamaClient**: Wrapper for Ollama API interactions
3. **mem0**: Core memory management framework
4. **Qdrant**: Vector database for storing embeddings

### Data Flow

1. User adds a memory → MemoryManager
2. MemoryManager uses Ollama to generate embeddings
3. Embeddings are stored in Qdrant via mem0
4. Search queries are converted to embeddings and matched in Qdrant
5. Results are returned and formatted for display

## Troubleshooting

### Common Issues

1. **Ollama service not running**
   ```bash
   ollama serve
   ```

2. **Qdrant not accessible**
   ```bash
   docker ps  # Check if container is running
   curl http://localhost:6333/collections  # Test Qdrant API
   ```

3. **Model not found**
   ```bash
   ollama list  # Check available models
   ollama pull llama3.1  # Download model if needed
   ```

4. **Memory operations failing**
   - Check if all services are running
   - Verify network connectivity
   - Check logs for detailed error messages

### Debug Mode

Enable debug mode by setting `MEM0_DEBUG=True` in your environment variables.

## Development

### Adding New Features

1. Create feature branch
2. Add tests for new functionality
3. Implement the feature
4. Run tests to ensure everything works
5. Update documentation

### Code Style

This project follows Python best practices:
- Type hints for all functions
- Comprehensive docstrings
- Pytest for testing
- Black for code formatting (recommended)

## License

This project is for demonstration purposes. Please check the licenses of the individual components:
- [mem0](https://github.com/mem0ai/mem0)
- [Ollama](https://github.com/ollama/ollama)
- [Qdrant](https://github.com/qdrant/qdrant)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## Support

For issues related to:
- **mem0**: Check the [mem0 documentation](https://github.com/mem0ai/mem0)
- **Ollama**: Check the [Ollama documentation](https://github.com/ollama/ollama)
- **Qdrant**: Check the [Qdrant documentation](https://qdrant.tech/documentation/)

For issues specific to this demo, please open an issue in this repository.
