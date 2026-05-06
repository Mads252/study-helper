import os
from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field


class KnowledgeReaderInput(BaseModel):
    """Input schema for KnowledgeReaderTool."""
    subject: str = Field(..., description="The subject/topic to read knowledge about (e.g., 'RAG', '4T', 'LLM')")


class KnowledgeReaderTool(BaseTool):
    name: str = "Knowledge Reader"
    description: str = "Read knowledge base files about a specific subject. Returns lecture content and context from txt files stored in the knowledge directory. Use this to understand the subject matter before generating flashcards."
    args_schema: Type[BaseModel] = KnowledgeReaderInput

    def _run(self, subject: str) -> str:
        project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
        knowledge_dir = os.path.join(project_root, "knowledge")

        file_path = os.path.join(knowledge_dir, f"{subject}.txt")

        if not os.path.exists(file_path):
            available_files = []
            if os.path.exists(knowledge_dir):
                available_files = [f.replace('.txt', '') for f in os.listdir(knowledge_dir) if f.endswith('.txt')]
            return f"Knowledge file '{subject}.txt' not found. Available subjects: {', '.join(available_files)}"

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            return f"Knowledge Content for {subject}:\n\n{content}"
        except Exception as e:
            return f"Error reading knowledge file: {str(e)}"
