#!/usr/bin/env python3
"""Demo script for mem0 integration with Ollama and Qdrant."""

import asyncio
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from mem0_demo import MemoryManager


def print_separator(title: str) -> None:
    """Print a separator with title."""
    print(f"\n{'='*60}")
    print(f" {title}")
    print(f"{'='*60}")


def print_memory(memory: dict, index: int) -> None:
    """Print a memory entry in a formatted way."""
    print(f"\n[{index}] Memory ID: {memory.get('id', 'N/A')}")
    print(f"    Content: {memory.get('memory', 'N/A')}")
    print(f"    Created: {memory.get('created_at', 'N/A')}")
    if 'metadata' in memory:
        print(f"    Metadata: {memory['metadata']}")


async def main() -> None:
    """Main demo function."""
    print_separator("Mem0 Demo with Ollama and Qdrant")
    
    # Initialize memory manager
    print("Initializing memory manager...")
    memory_manager = MemoryManager()
    
    # Check if services are ready
    if not memory_manager.is_ready():
        print("❌ Services are not ready. Please check:")
        print("   - Ollama service is running")
        print("   - Qdrant service is running")
        print("   - llama3.1 model is available")
        return
    
    print("✅ All services are ready!")
    
    # Get system stats
    print_separator("System Statistics")
    stats = memory_manager.get_stats()
    for key, value in stats.items():
        print(f"{key}: {value}")
    
    # Demo user ID
    user_id = "demo_user"
    
    # Add some sample memories using different methods
    print_separator("Adding Sample Memories")
    
    # Add user messages
    print("1. Adding user messages...")
    user_messages = [
        "I love programming in Python and building AI applications.",
        "My favorite programming language is Python because it's simple and powerful.",
        "I'm working on a project called mem0-demo that integrates memory management.",
        "I prefer using conda for environment management and pip for package management.",
        "My development environment is macOS with zsh shell.",
        "I'm interested in AI, machine learning, and natural language processing.",
    ]
    
    for i, message in enumerate(user_messages, 1):
        print(f"   Adding user message {i}: {message[:50]}...")
        try:
            result = memory_manager.add_user_message(message, user_id=user_id)
            print(f"   ✅ User message added successfully")
        except Exception as e:
            print(f"   ❌ Failed to add user message: {e}")
    
    # Add conversation pairs
    print("\n2. Adding conversation pairs...")
    conversations = [
        ("What is your favorite programming language?", "I love Python because it's simple, readable, and has excellent libraries for AI and data science."),
        ("How do you run LLMs locally?", "I use Ollama to run large language models locally on my machine. It's very convenient and doesn't require internet connection."),
        ("What database do you use for vector storage?", "I use Qdrant as a vector database for storing embeddings. It's fast and has good Python integration."),
        ("What's your development setup?", "I use macOS with zsh shell, conda for environment management, and pip for package management."),
    ]
    
    for i, (user_msg, assistant_msg) in enumerate(conversations, 1):
        print(f"   Adding conversation {i}: {user_msg[:30]}...")
        try:
            result = memory_manager.add_conversation_memory(user_msg, assistant_msg, user_id=user_id)
            print(f"   ✅ Conversation added successfully")
        except Exception as e:
            print(f"   ❌ Failed to add conversation: {e}")
    
    # Add raw memory (for backward compatibility)
    print("\n3. Adding raw memory...")
    try:
        result = memory_manager.add_memory("I use Docker to run Qdrant vector database locally.", user_id=user_id)
        print(f"   ✅ Raw memory added successfully")
    except Exception as e:
        print(f"   ❌ Failed to add raw memory: {e}")
    
    # Search for memories
    print_separator("Searching Memories")
    
    search_queries = [
        "programming languages",
        "Python development",
        "AI and machine learning",
        "database and storage",
        "development environment",
    ]
    
    for query in search_queries:
        print(f"\n🔍 Searching for: '{query}'")
        try:
            results = memory_manager.search_memories(query, user_id=user_id, limit=3)
            if results and 'results' in results and results['results']:
                print(f"Found {len(results['results'])} relevant memories:")
                for i, memory in enumerate(results['results'], 1):
                    print_memory(memory, i)
            else:
                print("No relevant memories found.")
        except Exception as e:
            print(f"❌ Search failed: {e}")
    
    # Get all memories
    print_separator("All Memories")
    try:
        all_memories = memory_manager.get_all_memories(user_id=user_id)
        if all_memories and 'results' in all_memories:
            memories_list = all_memories['results']
            print(f"Total memories: {len(memories_list)}")
            for i, memory in enumerate(memories_list, 1):
                print_memory(memory, i)
        else:
            print("No memories found.")
    except Exception as e:
        print(f"❌ Failed to get all memories: {e}")
    
    # Interactive memory management
    print_separator("Interactive Memory Management")
    print("You can now interact with the memory system.")
    print("Commands:")
    print("  add <text>                    - Add a new memory")
    print("  user <message>                - Add a user message")
    print("  conv <user_msg> | <assistant_msg> - Add a conversation pair")
    print("  search <query>                - Search memories")
    print("  list                          - List all memories")
    print("  stats                         - Show system statistics")
    print("  quit                          - Exit the demo")
    
    while True:
        try:
            command = input("\n> ").strip()
            
            if command.lower() in ['quit', 'exit', 'q']:
                break
            elif command.lower() == 'list':
                memories = memory_manager.get_all_memories(user_id=user_id)
                if memories and 'results' in memories:
                    memories_list = memories['results']
                    print(f"\nTotal memories: {len(memories_list)}")
                    for i, memory in enumerate(memories_list, 1):
                        print_memory(memory, i)
                else:
                    print("No memories found.")
            elif command.lower() == 'stats':
                stats = memory_manager.get_stats()
                for key, value in stats.items():
                    print(f"{key}: {value}")
            elif command.startswith('add '):
                text = command[4:].strip()
                if text:
                    result = memory_manager.add_memory(text, user_id=user_id)
                    print(f"✅ Memory added (ID: {result.get('id', 'N/A')})")
                else:
                    print("Please provide text to add.")
            elif command.startswith('user '):
                message = command[5:].strip()
                if message:
                    result = memory_manager.add_user_message(message, user_id=user_id)
                    print(f"✅ User message added (ID: {result.get('id', 'N/A')})")
                else:
                    print("Please provide a user message.")
            elif command.startswith('conv '):
                conv_text = command[5:].strip()
                if '|' in conv_text:
                    user_msg, assistant_msg = conv_text.split('|', 1)
                    user_msg = user_msg.strip()
                    assistant_msg = assistant_msg.strip()
                    if user_msg and assistant_msg:
                        result = memory_manager.add_conversation_memory(user_msg, assistant_msg, user_id=user_id)
                        print(f"✅ Conversation added (ID: {result.get('id', 'N/A')})")
                    else:
                        print("Please provide both user and assistant messages separated by '|'")
                else:
                    print("Please provide conversation in format: user_msg | assistant_msg")
            elif command.startswith('search '):
                query = command[7:].strip()
                if query:
                    results = memory_manager.search_memories(query, user_id=user_id, limit=5)
                    if results and 'results' in results and results['results']:
                        print(f"\nFound {len(results['results'])} relevant memories:")
                        for i, memory in enumerate(results['results'], 1):
                            print_memory(memory, i)
                    else:
                        print("No relevant memories found.")
                else:
                    print("Please provide a search query.")
            else:
                print("Unknown command. Type 'quit' to exit.")
                
        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"❌ Error: {e}")
    
    print_separator("Demo Complete")
    print("Thank you for trying the mem0 demo!")


if __name__ == "__main__":
    asyncio.run(main())
