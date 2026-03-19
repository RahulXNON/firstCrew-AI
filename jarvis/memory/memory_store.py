import asyncio
import sqlite3
import chromadb
from chromadb.config import Settings

class MemoryStore:
    def __init__(self):
        # SQLite for structured data
        self.db = sqlite3.connect("jarvis_memory.db")
        self._init_db()

        # ChromaDB for vector memory
        self.chroma_client = chromadb.PersistentClient(path="./chroma_db")
        self.collection = self.chroma_client.get_or_create_collection("interactions")

    def _init_db(self):
        """Initialize SQLite database"""
        self.db.execute("""
            CREATE TABLE IF NOT EXISTS interactions (
                id INTEGER PRIMARY KEY,
                command TEXT,
                response TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        self.db.execute("""
            CREATE TABLE IF NOT EXISTS insights (
                id INTEGER PRIMARY KEY,
                insight TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        self.db.commit()

    async def store_interaction(self, command: str, response: str):
        """Store user interaction"""
        self.db.execute(
            "INSERT INTO interactions (command, response) VALUES (?, ?)",
            (command, response)
        )
        self.db.commit()

        # Store in vector DB
        self.collection.add(
            documents=[f"Command: {command}\nResponse: {response}"],
            metadatas=[{"type": "interaction"}],
            ids=[str(len(self.collection.get()["ids"]) + 1)]
        )

    async def store_task(self, command: str, result: str):
        """Store completed task"""
        await self.store_interaction(command, result)

    async def store_insights(self, insights: str):
        """Store learning insights"""
        self.db.execute(
            "INSERT INTO insights (insight) VALUES (?)",
            (insights,)
        )
        self.db.commit()

    async def get_recent_interactions(self, limit=10):
        """Get recent interactions"""
        cursor = self.db.execute(
            "SELECT command, response FROM interactions ORDER BY timestamp DESC LIMIT ?",
            (limit,)
        )
        return cursor.fetchall()

    async def search_memory(self, query: str):
        """Search vector memory"""
        results = self.collection.query(
            query_texts=[query],
            n_results=5
        )
        return results