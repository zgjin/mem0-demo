"""Memory management using mem0 and Qdrant."""

import os
from typing import Any, Dict, List, Optional

from dotenv import load_dotenv
from mem0 import Memory
from qdrant_client import QdrantClient

from .ollama_client import OllamaClient

# Load environment variables
load_dotenv()


class MemoryManager:
    """Memory manager using mem0 with Ollama and Qdrant."""

    def __init__(
        self,
        qdrant_url: str = "http://localhost:6333",
        qdrant_api_key: Optional[str] = None,
        ollama_model: str = "llama3.1",
        ollama_base_url: str = "http://localhost:11434",
        embedding_model: str = "all-minilm",
    ) -> None:
        """Initialize the memory manager.
        
        Args:
            qdrant_url: URL of the Qdrant service.
            qdrant_api_key: API key for Qdrant (optional).
            ollama_model: Ollama model name for LLM.
            ollama_base_url: Base URL for Ollama service.
            embedding_model: Ollama model name for embeddings.
        """
        self.qdrant_url = qdrant_url
        self.qdrant_api_key = qdrant_api_key
        self.ollama_model = ollama_model
        self.ollama_base_url = ollama_base_url
        self.embedding_model = embedding_model
        
        # Initialize Ollama client
        self.ollama_client = OllamaClient(
            model=ollama_model,
            base_url=ollama_base_url
        )
        
        # Initialize Qdrant client
        self.qdrant_client = QdrantClient(
            url=qdrant_url,
            api_key=qdrant_api_key
        )
        
        # Initialize mem0 with custom configuration
        self.memory = self._initialize_memory()

    def _initialize_memory(self) -> Memory:
        """Initialize mem0 with custom configuration.
        
        Returns:
            Configured Memory instance.
        """
        from mem0.configs.base import MemoryConfig, LlmConfig, EmbedderConfig, VectorStoreConfig
        from mem0.configs.llms.openai import OpenAIConfig
        from mem0.configs.embeddings.base import BaseEmbedderConfig
        
        # Create LLM configuration for Ollama using OpenAI client
        llm_config = LlmConfig(
            provider="openai",
            config={
                "model": self.ollama_model,
                "api_key": "ollama",  # Dummy key for Ollama
                "openai_base_url": f"{self.ollama_base_url}/v1",
            }
        )
        
        # Create embedder configuration for Ollama using OpenAI client
        embedder_config = EmbedderConfig(
            provider="openai",
            config={
                "model": self.embedding_model,
                "api_key": "ollama",  # Dummy key for Ollama
                "openai_base_url": f"{self.ollama_base_url}/v1",
            }
        )
        
        # Create vector store configuration for Qdrant
        vector_store_config = VectorStoreConfig(
            provider="qdrant",
            config={
                "collection_name": "mem0_demo",
                "url": self.qdrant_url,
                "api_key": self.qdrant_api_key,
                "embedding_model_dims": 384,  # all-minilm generates 384-dimensional embeddings
            }
        )
        
        # Create memory configuration
        memory_config = MemoryConfig(
            llm=llm_config,
            embedder=embedder_config,
            vector_store=vector_store_config,
        )
        
        return Memory(config=memory_config)

    def add_memory(self, messages, user_id: str = "default", metadata: Optional[Dict[str, Any]] = None, infer: bool = True) -> Dict[str, Any]:
        """Add memory entries following the official mem0 style.
        
        Args:
            messages: Can be:
                     - A single message string
                     - A list of message dictionaries with 'role' and 'content' keys
                     - A conversation pair tuple (user_msg, assistant_msg)
            user_id: User identifier for the memory.
            metadata: Optional metadata to attach to the memory.
            infer: Whether to infer memories from the messages (default: True).
            
        Returns:
            Dictionary containing the memory operation result.
        """
        try:
            # Handle different input formats
            if isinstance(messages, str):
                # Single string message - convert to user message format
                messages = [{"role": "user", "content": messages}]
            elif isinstance(messages, tuple) and len(messages) == 2:
                # Conversation pair tuple (user_msg, assistant_msg)
                user_msg, assistant_msg = messages
                messages = [
                    {"role": "user", "content": user_msg},
                    {"role": "assistant", "content": assistant_msg}
                ]
            elif isinstance(messages, list) and all(isinstance(msg, dict) and 'role' in msg and 'content' in msg for msg in messages):
                # Already in the correct format
                pass
            else:
                raise ValueError("Messages must be a string, tuple of (user_msg, assistant_msg), or list of message dictionaries")
            
            result = self.memory.add(messages, user_id=user_id, metadata=metadata, infer=infer)
            return result
        except Exception as e:
            raise RuntimeError(f"Failed to add memory: {e}") from e

    def add_conversation_memory(self, user_message: str, assistant_response: str, user_id: str = "default", metadata: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Add a conversation memory entry with user and assistant messages.
        
        Args:
            user_message: The user's message.
            assistant_response: The assistant's response.
            user_id: User identifier for the memory.
            metadata: Optional metadata to attach to the memory.
            
        Returns:
            Dictionary containing the memory operation result.
        """
        messages = [
            {"role": "user", "content": user_message},
            {"role": "assistant", "content": assistant_response}
        ]
        return self.add_memory(messages, user_id=user_id, metadata=metadata)

    def add_user_message(self, message: str, user_id: str = "default", metadata: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Add a user message as memory.
        
        Args:
            message: The user's message.
            user_id: User identifier for the memory.
            metadata: Optional metadata to attach to the memory.
            
        Returns:
            Dictionary containing the memory operation result.
        """
        messages = [{"role": "user", "content": message}]
        return self.add_memory(messages, user_id=user_id, metadata=metadata)

    def add_conversation_chain(self, conversation_messages: List[Dict[str, str]], user_id: str = "default", metadata: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Add a chain of conversation messages as memory.
        
        Args:
            conversation_messages: List of message dictionaries with 'role' and 'content' keys.
            user_id: User identifier for the memory.
            metadata: Optional metadata to attach to the memory.
            
        Returns:
            Dictionary containing the memory operation result.
        """
        return self.add_memory(conversation_messages, user_id=user_id, metadata=metadata)

    def search_memories(self, query: str, user_id: str = "default", limit: int = 5) -> List[Dict[str, Any]]:
        """Search for memories based on a query.
        
        Args:
            query: Search query.
            user_id: User identifier to search within.
            limit: Maximum number of memories to return.
            
        Returns:
            List of matching memories.
        """
        try:
            memories = self.memory.search(query, user_id=user_id, limit=limit)
            return memories
        except Exception as e:
            raise RuntimeError(f"Failed to search memories: {e}") from e

    def get_all_memories(self, user_id: str = "default") -> List[Dict[str, Any]]:
        """Get all memories for a user.
        
        Args:
            user_id: User identifier.
            
        Returns:
            List of all memories for the user.
        """
        try:
            memories = self.memory.get_all(user_id=user_id)
            return memories
        except Exception as e:
            raise RuntimeError(f"Failed to get all memories: {e}") from e

    def delete_memory(self, memory_id: str, user_id: str = "default") -> bool:
        """Delete a specific memory.
        
        Args:
            memory_id: ID of the memory to delete.
            user_id: User identifier.
            
        Returns:
            True if deletion was successful, False otherwise.
        """
        try:
            result = self.memory.delete(memory_id, user_id=user_id)
            return result
        except Exception as e:
            raise RuntimeError(f"Failed to delete memory: {e}") from e

    def update_memory(self, memory_id: str, message: str, user_id: str = "default") -> Dict[str, Any]:
        """Update an existing memory.
        
        Args:
            memory_id: ID of the memory to update.
            message: New message content.
            user_id: User identifier.
            
        Returns:
            Dictionary containing the update result.
        """
        try:
            result = self.memory.update(memory_id, message, user_id=user_id)
            return result
        except Exception as e:
            raise RuntimeError(f"Failed to update memory: {e}") from e

    def is_ready(self) -> bool:
        """Check if the memory manager is ready to use.
        
        Returns:
            True if all services are available, False otherwise.
        """
        try:
            # Check Ollama availability
            if not self.ollama_client.is_available():
                return False
            
            # Check Qdrant availability
            self.qdrant_client.get_collections()
            return True
        except Exception:
            return False

    def get_stats(self) -> Dict[str, Any]:
        """Get statistics about the memory system.
        
        Returns:
            Dictionary containing system statistics.
        """
        try:
            collections = self.qdrant_client.get_collections()
            return {
                "qdrant_collections": len(collections.collections),
                "ollama_available": self.ollama_client.is_available(),
                "ollama_model": self.ollama_model,
                "qdrant_url": self.qdrant_url,
            }
        except Exception as e:
            return {
                "error": f"Failed to get stats: {e}",
                "ollama_available": self.ollama_client.is_available(),
            }
