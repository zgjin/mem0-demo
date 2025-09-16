"""Tests for MemoryManager class."""

import pytest
import sys
from pathlib import Path
from unittest.mock import Mock, patch

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from mem0_demo.memory_manager import MemoryManager
from mem0_demo.ollama_client import OllamaClient


class TestMemoryManager:
    """Test cases for MemoryManager."""

    def test_initialization(self) -> None:
        """Test MemoryManager initialization."""
        with patch('mem0_demo.memory_manager.Memory') as mock_memory:
            with patch('mem0_demo.memory_manager.QdrantClient') as mock_qdrant:
                memory_manager = MemoryManager()
                
                assert memory_manager.qdrant_url == "http://localhost:6333"
                assert memory_manager.ollama_model == "llama3.1"
                assert memory_manager.ollama_base_url == "http://localhost:11434"
                assert isinstance(memory_manager.ollama_client, OllamaClient)
                mock_qdrant.assert_called_once()
                mock_memory.assert_called_once()

    def test_initialization_with_custom_params(self) -> None:
        """Test MemoryManager initialization with custom parameters."""
        with patch('mem0_demo.memory_manager.Memory') as mock_memory:
            with patch('mem0_demo.memory_manager.QdrantClient') as mock_qdrant:
                memory_manager = MemoryManager(
                    qdrant_url="http://custom:6333",
                    qdrant_api_key="test_key",
                    ollama_model="custom_model",
                    ollama_base_url="http://custom:11434"
                )
                
                assert memory_manager.qdrant_url == "http://custom:6333"
                assert memory_manager.qdrant_api_key == "test_key"
                assert memory_manager.ollama_model == "custom_model"
                assert memory_manager.ollama_base_url == "http://custom:11434"

    @patch('mem0_demo.memory_manager.Memory')
    @patch('mem0_demo.memory_manager.QdrantClient')
    def test_add_memory_success(self, mock_qdrant, mock_memory) -> None:
        """Test successful memory addition."""
        # Setup mocks
        mock_memory_instance = Mock()
        mock_memory.return_value = mock_memory_instance
        mock_memory_instance.add.return_value = {"id": "test_id", "status": "success"}
        
        memory_manager = MemoryManager()
        result = memory_manager.add_memory("Test memory", "user1")
        
        assert result == {"id": "test_id", "status": "success"}
        expected_messages = [{"role": "user", "content": "Test memory"}]
        mock_memory_instance.add.assert_called_once_with(expected_messages, user_id="user1", metadata=None, infer=True)

    @patch('mem0_demo.memory_manager.Memory')
    @patch('mem0_demo.memory_manager.QdrantClient')
    def test_add_memory_failure(self, mock_qdrant, mock_memory) -> None:
        """Test memory addition failure."""
        # Setup mocks
        mock_memory_instance = Mock()
        mock_memory.return_value = mock_memory_instance
        mock_memory_instance.add.side_effect = Exception("Test error")
        
        memory_manager = MemoryManager()
        
        with pytest.raises(RuntimeError, match="Failed to add memory"):
            memory_manager.add_memory("Test memory", "user1")

    @patch('mem0_demo.memory_manager.Memory')
    @patch('mem0_demo.memory_manager.QdrantClient')
    def test_search_memories_success(self, mock_qdrant, mock_memory) -> None:
        """Test successful memory search."""
        # Setup mocks
        mock_memory_instance = Mock()
        mock_memory.return_value = mock_memory_instance
        mock_memory_instance.search.return_value = [
            {"id": "1", "memory": "Test memory 1"},
            {"id": "2", "memory": "Test memory 2"}
        ]
        
        memory_manager = MemoryManager()
        results = memory_manager.search_memories("test query", "user1", limit=5)
        
        assert len(results) == 2
        assert results[0]["id"] == "1"
        assert results[1]["id"] == "2"
        mock_memory_instance.search.assert_called_once_with("test query", user_id="user1", limit=5)

    @patch('mem0_demo.memory_manager.Memory')
    @patch('mem0_demo.memory_manager.QdrantClient')
    def test_get_all_memories_success(self, mock_qdrant, mock_memory) -> None:
        """Test successful retrieval of all memories."""
        # Setup mocks
        mock_memory_instance = Mock()
        mock_memory.return_value = mock_memory_instance
        mock_memory_instance.get_all.return_value = [
            {"id": "1", "memory": "Memory 1"},
            {"id": "2", "memory": "Memory 2"}
        ]
        
        memory_manager = MemoryManager()
        results = memory_manager.get_all_memories("user1")
        
        assert len(results) == 2
        mock_memory_instance.get_all.assert_called_once_with(user_id="user1")

    @patch('mem0_demo.memory_manager.Memory')
    @patch('mem0_demo.memory_manager.QdrantClient')
    def test_delete_memory_success(self, mock_qdrant, mock_memory) -> None:
        """Test successful memory deletion."""
        # Setup mocks
        mock_memory_instance = Mock()
        mock_memory.return_value = mock_memory_instance
        mock_memory_instance.delete.return_value = True
        
        memory_manager = MemoryManager()
        result = memory_manager.delete_memory("test_id", "user1")
        
        assert result is True
        mock_memory_instance.delete.assert_called_once_with("test_id", user_id="user1")

    @patch('mem0_demo.memory_manager.Memory')
    @patch('mem0_demo.memory_manager.QdrantClient')
    def test_update_memory_success(self, mock_qdrant, mock_memory) -> None:
        """Test successful memory update."""
        # Setup mocks
        mock_memory_instance = Mock()
        mock_memory.return_value = mock_memory_instance
        mock_memory_instance.update.return_value = {"id": "test_id", "status": "updated"}
        
        memory_manager = MemoryManager()
        result = memory_manager.update_memory("test_id", "Updated memory", "user1")
        
        assert result == {"id": "test_id", "status": "updated"}
        mock_memory_instance.update.assert_called_once_with("test_id", "Updated memory", user_id="user1")

    @patch('mem0_demo.memory_manager.Memory')
    @patch('mem0_demo.memory_manager.QdrantClient')
    def test_is_ready_success(self, mock_qdrant, mock_memory) -> None:
        """Test is_ready when all services are available."""
        # Setup mocks
        mock_memory_instance = Mock()
        mock_memory.return_value = mock_memory_instance
        
        mock_qdrant_instance = Mock()
        mock_qdrant.return_value = mock_qdrant_instance
        mock_qdrant_instance.get_collections.return_value = Mock()
        
        with patch.object(OllamaClient, 'is_available', return_value=True):
            memory_manager = MemoryManager()
            assert memory_manager.is_ready() is True

    @patch('mem0_demo.memory_manager.Memory')
    @patch('mem0_demo.memory_manager.QdrantClient')
    def test_is_ready_ollama_unavailable(self, mock_qdrant, mock_memory) -> None:
        """Test is_ready when Ollama is unavailable."""
        with patch.object(OllamaClient, 'is_available', return_value=False):
            memory_manager = MemoryManager()
            assert memory_manager.is_ready() is False

    @patch('mem0_demo.memory_manager.Memory')
    @patch('mem0_demo.memory_manager.QdrantClient')
    def test_get_stats_success(self, mock_qdrant, mock_memory) -> None:
        """Test successful stats retrieval."""
        # Setup mocks
        mock_memory_instance = Mock()
        mock_memory.return_value = mock_memory_instance
        
        mock_qdrant_instance = Mock()
        mock_qdrant.return_value = mock_qdrant_instance
        mock_qdrant_instance.get_collections.return_value = Mock(collections=[1, 2, 3])
        
        with patch.object(OllamaClient, 'is_available', return_value=True):
            memory_manager = MemoryManager()
            stats = memory_manager.get_stats()
            
            assert stats["qdrant_collections"] == 3
            assert stats["ollama_available"] is True
            assert stats["ollama_model"] == "llama3.1"
            assert stats["qdrant_url"] == "http://localhost:6333"

    @patch('mem0_demo.memory_manager.Memory')
    @patch('mem0_demo.memory_manager.QdrantClient')
    def test_get_stats_failure(self, mock_qdrant, mock_memory) -> None:
        """Test stats retrieval when Qdrant fails."""
        # Setup mocks
        mock_memory_instance = Mock()
        mock_memory.return_value = mock_memory_instance
        
        mock_qdrant_instance = Mock()
        mock_qdrant.return_value = mock_qdrant_instance
        mock_qdrant_instance.get_collections.side_effect = Exception("Qdrant error")
        
        with patch.object(OllamaClient, 'is_available', return_value=True):
            memory_manager = MemoryManager()
            stats = memory_manager.get_stats()
            
            assert "error" in stats
            assert stats["ollama_available"] is True

    @patch('mem0_demo.memory_manager.Memory')
    @patch('mem0_demo.memory_manager.QdrantClient')
    def test_add_user_message(self, mock_qdrant, mock_memory) -> None:
        """Test adding user message."""
        # Setup mocks
        mock_memory_instance = Mock()
        mock_memory.return_value = mock_memory_instance
        mock_memory_instance.add.return_value = {"id": "test_id", "status": "success"}
        
        memory_manager = MemoryManager()
        result = memory_manager.add_user_message("Hello, I need help", "user1")
        
        assert result == {"id": "test_id", "status": "success"}
        expected_messages = [{"role": "user", "content": "Hello, I need help"}]
        mock_memory_instance.add.assert_called_once_with(expected_messages, user_id="user1", metadata=None, infer=True)

    @patch('mem0_demo.memory_manager.Memory')
    @patch('mem0_demo.memory_manager.QdrantClient')
    def test_add_conversation_memory(self, mock_qdrant, mock_memory) -> None:
        """Test adding conversation memory."""
        # Setup mocks
        mock_memory_instance = Mock()
        mock_memory.return_value = mock_memory_instance
        mock_memory_instance.add.return_value = {"id": "test_id", "status": "success"}
        
        memory_manager = MemoryManager()
        result = memory_manager.add_conversation_memory(
            "What is Python?", 
            "Python is a programming language", 
            "user1"
        )
        
        assert result == {"id": "test_id", "status": "success"}
        expected_messages = [
            {"role": "user", "content": "What is Python?"},
            {"role": "assistant", "content": "Python is a programming language"}
        ]
        mock_memory_instance.add.assert_called_once_with(expected_messages, user_id="user1", metadata=None, infer=True)

    @patch('mem0_demo.memory_manager.Memory')
    @patch('mem0_demo.memory_manager.QdrantClient')
    def test_add_memory_with_string(self, mock_qdrant, mock_memory) -> None:
        """Test adding memory with string input."""
        # Setup mocks
        mock_memory_instance = Mock()
        mock_memory.return_value = mock_memory_instance
        mock_memory_instance.add.return_value = {"id": "test_id", "status": "success"}
        
        memory_manager = MemoryManager()
        result = memory_manager.add_memory("Hello world", "user1")
        
        assert result == {"id": "test_id", "status": "success"}
        expected_messages = [{"role": "user", "content": "Hello world"}]
        mock_memory_instance.add.assert_called_once_with(expected_messages, user_id="user1", metadata=None, infer=True)

    @patch('mem0_demo.memory_manager.Memory')
    @patch('mem0_demo.memory_manager.QdrantClient')
    def test_add_memory_with_tuple(self, mock_qdrant, mock_memory) -> None:
        """Test adding memory with tuple input."""
        # Setup mocks
        mock_memory_instance = Mock()
        mock_memory.return_value = mock_memory_instance
        mock_memory_instance.add.return_value = {"id": "test_id", "status": "success"}
        
        memory_manager = MemoryManager()
        result = memory_manager.add_memory(("Hello", "Hi there"), "user1")
        
        assert result == {"id": "test_id", "status": "success"}
        expected_messages = [
            {"role": "user", "content": "Hello"},
            {"role": "assistant", "content": "Hi there"}
        ]
        mock_memory_instance.add.assert_called_once_with(expected_messages, user_id="user1", metadata=None, infer=True)

    @patch('mem0_demo.memory_manager.Memory')
    @patch('mem0_demo.memory_manager.QdrantClient')
    def test_add_memory_with_message_list(self, mock_qdrant, mock_memory) -> None:
        """Test adding memory with message list input."""
        # Setup mocks
        mock_memory_instance = Mock()
        mock_memory.return_value = mock_memory_instance
        mock_memory_instance.add.return_value = {"id": "test_id", "status": "success"}
        
        memory_manager = MemoryManager()
        messages = [
            {"role": "user", "content": "Hello"},
            {"role": "assistant", "content": "Hi there"},
            {"role": "user", "content": "How are you?"}
        ]
        result = memory_manager.add_memory(messages, "user1", metadata={"test": "data"})
        
        assert result == {"id": "test_id", "status": "success"}
        mock_memory_instance.add.assert_called_once_with(messages, user_id="user1", metadata={"test": "data"}, infer=True)

    @patch('mem0_demo.memory_manager.Memory')
    @patch('mem0_demo.memory_manager.QdrantClient')
    def test_add_memory_with_infer_false(self, mock_qdrant, mock_memory) -> None:
        """Test adding memory with infer=False."""
        # Setup mocks
        mock_memory_instance = Mock()
        mock_memory.return_value = mock_memory_instance
        mock_memory_instance.add.return_value = {"id": "test_id", "status": "success"}
        
        memory_manager = MemoryManager()
        result = memory_manager.add_memory("Hello world", "user1", infer=False)
        
        assert result == {"id": "test_id", "status": "success"}
        expected_messages = [{"role": "user", "content": "Hello world"}]
        mock_memory_instance.add.assert_called_once_with(expected_messages, user_id="user1", metadata=None, infer=False)

    @patch('mem0_demo.memory_manager.Memory')
    @patch('mem0_demo.memory_manager.QdrantClient')
    def test_add_conversation_chain(self, mock_qdrant, mock_memory) -> None:
        """Test adding conversation chain."""
        # Setup mocks
        mock_memory_instance = Mock()
        mock_memory.return_value = mock_memory_instance
        mock_memory_instance.add.return_value = {"id": "test_id", "status": "success"}
        
        memory_manager = MemoryManager()
        conversation = [
            {"role": "user", "content": "Hello"},
            {"role": "assistant", "content": "Hi there"},
            {"role": "user", "content": "How are you?"}
        ]
        result = memory_manager.add_conversation_chain(conversation, "user1")
        
        assert result == {"id": "test_id", "status": "success"}
        mock_memory_instance.add.assert_called_once_with(conversation, user_id="user1", metadata=None, infer=True)
