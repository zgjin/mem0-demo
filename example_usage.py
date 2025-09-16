#!/usr/bin/env python3
"""Example usage of mem0 demo."""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from mem0_demo import MemoryManager


def main() -> None:
    """Example usage of the memory manager."""
    print("Mem0 Demo - Example Usage")
    print("=" * 40)
    
    # Initialize memory manager
    print("Initializing memory manager...")
    memory_manager = MemoryManager()
    
    # Check if services are ready
    if not memory_manager.is_ready():
        print("❌ Services are not ready. Please check:")
        print("   - Ollama service is running")
        print("   - Qdrant service is running")
        return
    
    print("✅ All services are ready!")
    
    # Example user
    user_id = "example_user"
    
    # Add some memories using different methods following official mem0 style
    print("\nAdding memories...")
    
    # 1. Add single user message (string format)
    print("1. Adding single user message...")
    try:
        result = memory_manager.add_memory("I love programming in Python and building AI applications.", user_id=user_id)
        print(f"   ✅ Single user message added successfully")
    except Exception as e:
        print(f"   ❌ Failed to add single user message: {e}")
    
    # 2. Add conversation pair (tuple format)
    print("\n2. Adding conversation pair...")
    try:
        result = memory_manager.add_memory(
            ("What is your favorite programming language?", "I love Python because it's simple, readable, and has excellent libraries for AI and data science."),
            user_id=user_id,
            metadata={"category": "programming_preferences"}
        )
        print(f"   ✅ Conversation pair added successfully")
    except Exception as e:
        print(f"   ❌ Failed to add conversation pair: {e}")
    
    # 3. Add conversation chain (list of message dictionaries)
    print("\n3. Adding conversation chain...")
    conversation_chain = [
        {"role": "user", "content": "I'm planning to work on a new AI project. Any suggestions?"},
        {"role": "assistant", "content": "That sounds exciting! What type of AI project are you thinking about?"},
        {"role": "user", "content": "I want to build something with memory management and local LLMs."},
        {"role": "assistant", "content": "Great choice! You could build a personal assistant with persistent memory using mem0, Ollama for local LLMs, and Qdrant for vector storage."},
        {"role": "user", "content": "That's exactly what I'm working on! I'm using mem0-demo as a starting point."},
        {"role": "assistant", "content": "Perfect! That's a solid foundation. You can extend it with more features like conversation history and context-aware responses."}
    ]
    
    try:
        result = memory_manager.add_memory(
            conversation_chain, 
            user_id=user_id,
            metadata={"category": "project_discussion", "topic": "AI_development"}
        )
        print(f"   ✅ Conversation chain added successfully")
    except Exception as e:
        print(f"   ❌ Failed to add conversation chain: {e}")
    
    # 4. Add memory without inference (raw storage)
    print("\n4. Adding raw memory without inference...")
    try:
        result = memory_manager.add_memory(
            "I prefer using conda for environment management and pip for package management.",
            user_id=user_id,
            metadata={"category": "development_tools"},
            infer=False
        )
        print(f"   ✅ Raw memory added successfully")
    except Exception as e:
        print(f"   ❌ Failed to add raw memory: {e}")
    
    # 5. Add using helper methods
    print("\n5. Adding using helper methods...")
    try:
        result = memory_manager.add_user_message(
            "I'm interested in AI, machine learning, and natural language processing.",
            user_id=user_id,
            metadata={"category": "interests"}
        )
        print(f"   ✅ User message via helper method added successfully")
    except Exception as e:
        print(f"   ❌ Failed to add user message via helper: {e}")
    
    try:
        result = memory_manager.add_conversation_memory(
            "How do you run LLMs locally?",
            "I use Ollama to run large language models locally on my machine. It's very convenient and doesn't require internet connection.",
            user_id=user_id,
            metadata={"category": "technical_questions"}
        )
        print(f"   ✅ Conversation via helper method added successfully")
    except Exception as e:
        print(f"   ❌ Failed to add conversation via helper: {e}")
    
    # Search for memories
    print("\nSearching memories...")
    search_queries = [
        "programming languages",
        "Python development",
        "AI and machine learning",
        "database and storage",
    ]
    
    for query in search_queries:
        print(f"\n🔍 Searching for: '{query}'")
        try:
            results = memory_manager.search_memories(query, user_id=user_id, limit=3)
            if results:
                print(f"Found {len(results)} relevant memories:")
                for i, memory in enumerate(results, 1):
                    if isinstance(memory, dict):
                        print(f"  [{i}] {memory.get('memory', 'N/A')[:80]}...")
                    else:
                        print(f"  [{i}] {str(memory)[:80]}...")
            else:
                print("No relevant memories found.")
        except Exception as e:
            print(f"❌ Search failed: {e}")
    
    # Get all memories
    print("\nAll memories:")
    try:
        all_memories = memory_manager.get_all_memories(user_id=user_id)
        print(f"Total memories: {len(all_memories)}")
        for i, memory in enumerate(all_memories, 1):
            if isinstance(memory, dict):
                print(f"[{i}] {memory.get('memory', 'N/A')}")
            else:
                print(f"[{i}] {str(memory)}")
    except Exception as e:
        print(f"❌ Failed to get all memories: {e}")
    
    print("\n✅ Example completed successfully!")


if __name__ == "__main__":
    main()
