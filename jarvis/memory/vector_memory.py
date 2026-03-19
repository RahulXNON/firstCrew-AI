# Additional vector memory utilities
from memory.memory_store import MemoryStore

class VectorMemory:
    def __init__(self, memory_store: MemoryStore):
        self.memory = memory_store

    async def store_knowledge(self, topic: str, content: str):
        """Store knowledge in vector database"""
        await self.memory.collection.add(
            documents=[content],
            metadatas=[{"topic": topic, "type": "knowledge"}],
            ids=[f"knowledge_{len(self.memory.collection.get()['ids']) + 1}"]
        )

    async def retrieve_knowledge(self, query: str, topic: str = None):
        """Retrieve relevant knowledge"""
        if topic:
            results = self.memory.collection.query(
                query_texts=[query],
                where={"topic": topic},
                n_results=3
            )
        else:
            results = self.memory.collection.query(
                query_texts=[query],
                n_results=3
            )
        return results