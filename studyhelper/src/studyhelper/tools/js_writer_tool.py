import os
from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field


class JSWriterInput(BaseModel):
    """Input schema for JSWriterTool."""
    js_content: str = Field(..., description="The complete JavaScript content to write to file")


class JSWriterTool(BaseTool):
    name: str = "JavaScript Writer"
    description: str = "Write JavaScript content to the output/app.js file. Use this to save the generated flashcard interactivity code."
    args_schema: Type[BaseModel] = JSWriterInput

    def _run(self, js_content: str) -> str:
        project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
        output_dir = os.path.join(project_root, "output")

        os.makedirs(output_dir, exist_ok=True)
        file_path = os.path.join(output_dir, "app.js")

        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(js_content)
            return f"JavaScript successfully written to {file_path}"
        except Exception as e:
            return f"Error writing JavaScript file: {str(e)}"
