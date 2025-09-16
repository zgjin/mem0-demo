"""Ollama client for local LLM integration."""

import json
from typing import Any, Dict, List, Optional

import ollama


class OllamaClient:
    """Client for interacting with Ollama local LLM service."""

    def __init__(self, model: str = "llama3.1", base_url: str = "http://localhost:11434") -> None:
        """Initialize Ollama client.
        
        Args:
            model: The model name to use for generation.
            base_url: The base URL of the Ollama service.
        """
        self.model = model
        self.base_url = base_url
        self.client = ollama.Client(host=base_url)

    def generate(self, prompt: str, **kwargs: Any) -> str:
        """Generate text using the Ollama model.
        
        Args:
            prompt: The input prompt for text generation.
            **kwargs: Additional parameters for generation.
            
        Returns:
            Generated text response.
        """
        try:
            response = self.client.generate(
                model=self.model,
                prompt=prompt,
                **kwargs
            )
            return response["response"]
        except Exception as e:
            raise RuntimeError(f"Failed to generate text with Ollama: {e}") from e

    def chat(self, messages: List[Dict[str, str]], **kwargs: Any) -> str:
        """Chat with the Ollama model.
        
        Args:
            messages: List of message dictionaries with 'role' and 'content'.
            **kwargs: Additional parameters for chat.
            
        Returns:
            Chat response from the model.
        """
        try:
            response = self.client.chat(
                model=self.model,
                messages=messages,
                **kwargs
            )
            return response["message"]["content"]
        except Exception as e:
            raise RuntimeError(f"Failed to chat with Ollama: {e}") from e

    def embed(self, text: str) -> List[float]:
        """Generate embeddings for the given text.
        
        Args:
            text: The text to embed.
            
        Returns:
            List of embedding values.
        """
        try:
            response = self.client.embeddings(
                model=self.model,
                prompt=text
            )
            return response["embedding"]
        except Exception as e:
            raise RuntimeError(f"Failed to generate embeddings with Ollama: {e}") from e

    def is_available(self) -> bool:
        """Check if the Ollama service is available.
        
        Returns:
            True if the service is available, False otherwise.
        """
        try:
            self.client.list()
            return True
        except Exception:
            return False
