import os
from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field


class CSSWriterInput(BaseModel):
    """Input schema for CSSWriterTool."""
    css_content: str = Field(..., description="The complete CSS content to write to file")


class CSSWriterTool(BaseTool):
    name: str = "CSS Writer"
    description: str = "Write CSS content to the output/styles.css file. Use this to save the generated flashcard stylesheet."
    args_schema: Type[BaseModel] = CSSWriterInput

    def _run(self, css_content: str) -> str:
        project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
        output_dir = os.path.join(project_root, "output")

        os.makedirs(output_dir, exist_ok=True)
        file_path = os.path.join(output_dir, "styles.css")

        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(css_content)
            return f"CSS successfully written to {file_path}"
        except Exception as e:
            return f"Error writing CSS file: {str(e)}"
