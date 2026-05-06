import os
from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field


class HTMLWriterInput(BaseModel):
    """Input schema for HTMLWriterTool."""
    html_content: str = Field(..., description="The complete HTML content to write to file")


class HTMLWriterTool(BaseTool):
    name: str = "HTML Writer"
    description: str = "Write HTML content to the output/index.html file. Use this to save the generated flashcard HTML structure."
    args_schema: Type[BaseModel] = HTMLWriterInput

    def _run(self, html_content: str) -> str:
        project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
        output_dir = os.path.join(project_root, "output")

        os.makedirs(output_dir, exist_ok=True)
        file_path = os.path.join(output_dir, "index.html")

        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(html_content)
            return f"HTML successfully written to {file_path}"
        except Exception as e:
            return f"Error writing HTML file: {str(e)}"
