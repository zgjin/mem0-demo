#!/usr/bin/env python3
"""Quick start script for mem0 demo."""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from mem0_demo import MemoryManager


def quick_demo() -> None:
    """Run a quick demonstration of the memory system."""
    print("🚀 Mem0 Demo - Quick Start")
    print("=" * 40)
    
    # Initialize memory manager
    print("Initializing memory manager...")
    memory_manager = MemoryManager()
    
    # Check if services are ready
    if not memory_manager.is_ready():
        print("❌ Services are not ready!")
        print("Please ensure:")
        print("  - Ollama service is running: ollama serve")
        print("  - Qdrant service is running: docker run -d --name qdrant -p 6333:6333 qdrant/qdrant")
        return
    
    print("✅ All services are ready!")
    
    user_id = "quick_demo_user"
    
    # Demo 1: Add a simple user message
    print("\n📝 Adding user message...")
    try:
        result = memory_manager.add_memory("I love Python and AI development", user_id=user_id)
        print(f"✅ Added: {result}")
    except Exception as e:
        print(f"❌ Failed: {e}")
        return
    
    # Demo 2: Add a conversation pair
    print("\n💬 Adding conversation pair...")
    try:
        result = memory_manager.add_memory(
            ("What's your favorite programming language?", "I love Python because it's simple and powerful!"),
            user_id=user_id,
            metadata={"category": "programming"}
        )
        print(f"✅ Added: {result}")
    except Exception as e:
        print(f"❌ Failed: {e}")
        return
    
    # Demo 3: Add a conversation chain
    print("\n🔗 Adding conversation chain...")
    try:
        conversation = [
            {"role": "user", "content": "I'm building an AI project"},
            {"role": "assistant", "content": "That sounds exciting! What kind of AI project?"},
            {"role": "user", "content": "A memory management system using mem0"},
            {"role": "assistant", "content": "Great choice! Mem0 is perfect for building AI applications with persistent memory."}
        ]
        result = memory_manager.add_memory(
            conversation,
            user_id=user_id,
            metadata={"category": "project_discussion"}
        )
        print(f"✅ Added: {result}")
    except Exception as e:
        print(f"❌ Failed: {e}")
        return
    
    # Demo 4: Search memories
    print("\n🔍 Searching memories...")
    try:
        results = memory_manager.search_memories("Python programming", user_id=user_id, limit=3)
        print(f"Found {len(results)} memories about Python:")
        for i, memory in enumerate(results, 1):
            if isinstance(memory, dict):
                content = memory.get('memory', 'N/A')
            else:
                content = str(memory)
            print(f"  {i}. {content[:60]}...")
    except Exception as e:
        print(f"❌ Search failed: {e}")
    
    # Demo 5: Get all memories
    print("\n📚 All memories:")
    try:
        all_memories = memory_manager.get_all_memories(user_id=user_id)
        print(f"Total memories: {len(all_memories)}")
        for i, memory in enumerate(all_memories, 1):
            if isinstance(memory, dict):
                content = memory.get('memory', 'N/A')
                created = memory.get('created_at', 'N/A')
            else:
                content = str(memory)
                created = 'N/A'
            print(f"  {i}. {content[:50]}... (Created: {created})")
    except Exception as e:
        print(f"❌ Get all memories failed: {e}")
    
    print("\n🎉 Quick demo completed!")
    print("\nNext steps:")
    print("  - Run 'python demo.py' for interactive demo")
    print("  - Run 'python example_usage.py' for more examples")
    print("  - Check 'USAGE_GUIDE.md' for detailed documentation")


if __name__ == "__main__":
    quick_demo()
