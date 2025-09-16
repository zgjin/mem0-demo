"""Tests for OllamaClient class."""

import pytest
import sys
from pathlib import Path
from unittest.mock import Mock, patch

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from mem0_demo.ollama_client import OllamaClient


class TestOllamaClient:
    """Test cases for OllamaClient."""

    def test_initialization(self) -> None:
        """Test OllamaClient initialization."""
        with patch('mem0_demo.ollama_client.ollama.Client') as mock_client:
            client = OllamaClient()
            
            assert client.model == "llama3.1"
            assert client.base_url == "http://localhost:11434"
            mock_client.assert_called_once_with(host="http://localhost:11434")

    def test_initialization_with_custom_params(self) -> None:
        """Test OllamaClient initialization with custom parameters."""
        with patch('mem0_demo.ollama_client.ollama.Client') as mock_client:
            client = OllamaClient(
                model="custom_model",
                base_url="http://custom:11434"
            )
            
            assert client.model == "custom_model"
            assert client.base_url == "http://custom:11434"
            mock_client.assert_called_once_with(host="http://custom:11434")

    @patch('mem0_demo.ollama_client.ollama.Client')
    def test_generate_success(self, mock_client_class) -> None:
        """Test successful text generation."""
        # Setup mock
        mock_client = Mock()
        mock_client_class.return_value = mock_client
        mock_client.generate.return_value = {"response": "Generated text"}
        
        client = OllamaClient()
        result = client.generate("Test prompt")
        
        assert result == "Generated text"
        mock_client.generate.assert_called_once_with(
            model="llama3.1",
            prompt="Test prompt"
        )

    @patch('mem0_demo.ollama_client.ollama.Client')
    def test_generate_with_kwargs(self, mock_client_class) -> None:
        """Test text generation with additional parameters."""
        # Setup mock
        mock_client = Mock()
        mock_client_class.return_value = mock_client
        mock_client.generate.return_value = {"response": "Generated text"}
        
        client = OllamaClient()
        result = client.generate("Test prompt", temperature=0.7, max_tokens=100)
        
        assert result == "Generated text"
        mock_client.generate.assert_called_once_with(
            model="llama3.1",
            prompt="Test prompt",
            temperature=0.7,
            max_tokens=100
        )

    @patch('mem0_demo.ollama_client.ollama.Client')
    def test_generate_failure(self, mock_client_class) -> None:
        """Test text generation failure."""
        # Setup mock
        mock_client = Mock()
        mock_client_class.return_value = mock_client
        mock_client.generate.side_effect = Exception("Generation failed")
        
        client = OllamaClient()
        
        with pytest.raises(RuntimeError, match="Failed to generate text with Ollama"):
            client.generate("Test prompt")

    @patch('mem0_demo.ollama_client.ollama.Client')
    def test_chat_success(self, mock_client_class) -> None:
        """Test successful chat."""
        # Setup mock
        mock_client = Mock()
        mock_client_class.return_value = mock_client
        mock_client.chat.return_value = {
            "message": {"content": "Chat response"}
        }
        
        client = OllamaClient()
        messages = [{"role": "user", "content": "Hello"}]
        result = client.chat(messages)
        
        assert result == "Chat response"
        mock_client.chat.assert_called_once_with(
            model="llama3.1",
            messages=messages
        )

    @patch('mem0_demo.ollama_client.ollama.Client')
    def test_chat_with_kwargs(self, mock_client_class) -> None:
        """Test chat with additional parameters."""
        # Setup mock
        mock_client = Mock()
        mock_client_class.return_value = mock_client
        mock_client.chat.return_value = {
            "message": {"content": "Chat response"}
        }
        
        client = OllamaClient()
        messages = [{"role": "user", "content": "Hello"}]
        result = client.chat(messages, temperature=0.8)
        
        assert result == "Chat response"
        mock_client.chat.assert_called_once_with(
            model="llama3.1",
            messages=messages,
            temperature=0.8
        )

    @patch('mem0_demo.ollama_client.ollama.Client')
    def test_chat_failure(self, mock_client_class) -> None:
        """Test chat failure."""
        # Setup mock
        mock_client = Mock()
        mock_client_class.return_value = mock_client
        mock_client.chat.side_effect = Exception("Chat failed")
        
        client = OllamaClient()
        messages = [{"role": "user", "content": "Hello"}]
        
        with pytest.raises(RuntimeError, match="Failed to chat with Ollama"):
            client.chat(messages)

    @patch('mem0_demo.ollama_client.ollama.Client')
    def test_embed_success(self, mock_client_class) -> None:
        """Test successful embedding generation."""
        # Setup mock
        mock_client = Mock()
        mock_client_class.return_value = mock_client
        mock_client.embeddings.return_value = {"embedding": [0.1, 0.2, 0.3]}
        
        client = OllamaClient()
        result = client.embed("Test text")
        
        assert result == [0.1, 0.2, 0.3]
        mock_client.embeddings.assert_called_once_with(
            model="llama3.1",
            prompt="Test text"
        )

    @patch('mem0_demo.ollama_client.ollama.Client')
    def test_embed_failure(self, mock_client_class) -> None:
        """Test embedding generation failure."""
        # Setup mock
        mock_client = Mock()
        mock_client_class.return_value = mock_client
        mock_client.embeddings.side_effect = Exception("Embedding failed")
        
        client = OllamaClient()
        
        with pytest.raises(RuntimeError, match="Failed to generate embeddings with Ollama"):
            client.embed("Test text")

    @patch('mem0_demo.ollama_client.ollama.Client')
    def test_is_available_success(self, mock_client_class) -> None:
        """Test is_available when service is available."""
        # Setup mock
        mock_client = Mock()
        mock_client_class.return_value = mock_client
        mock_client.list.return_value = {"models": []}
        
        client = OllamaClient()
        result = client.is_available()
        
        assert result is True
        mock_client.list.assert_called_once()

    @patch('mem0_demo.ollama_client.ollama.Client')
    def test_is_available_failure(self, mock_client_class) -> None:
        """Test is_available when service is unavailable."""
        # Setup mock
        mock_client = Mock()
        mock_client_class.return_value = mock_client
        mock_client.list.side_effect = Exception("Service unavailable")
        
        client = OllamaClient()
        result = client.is_available()
        
        assert result is False
