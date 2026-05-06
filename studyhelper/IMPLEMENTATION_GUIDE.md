# Study Helper MVP - Implementation Guide

## Overview

You now have a complete Crew AI-based study helper that generates interactive flashcard study materials from lecture content. The system follows a 3-agent workflow with the **4 Ts framework** (Traits, Task, Tone, Target) embedded in all prompts.

## Architecture

### Three-Agent Sequential Workflow

```
Knowledge Files (RAG) → Frontend Agent → HTML Generation
                     ↓
                     Stylist Agent → CSS Generation
                     ↓
                     Backend Agent → JavaScript Generation
                     ↓
                     Output Files (HTML, CSS, JS)
```

### Agents with 4 Ts Framework

1. **Frontend Developer Agent** (`frontend_developer`)
   - **Traits**: Professional web developer (8+ years)
   - **Task**: Generate semantic HTML5 flashcard structure
   - **Tone**: Professional, clear, technical
   - **Target**: Students preparing for exams
   - **Tools**: Knowledge Reader (for RAG access)

2. **Stylist Designer Agent** (`stylist_designer`)
   - **Traits**: CSS specialist and UI designer (7+ years)
   - **Task**: Create responsive, modern CSS styling
   - **Tone**: Clean, well-organized code
   - **Target**: Study helper users
   - **Tools**: CSS Writer (for file output)

3. **Backend Developer Agent** (`backend_developer`)
   - **Traits**: Senior JavaScript developer (10+ years)
   - **Task**: Implement interactive flashcard functionality
   - **Tone**: Production-ready, clear code
   - **Target**: Students learning interactively
   - **Tools**: JavaScript Writer (for file output)

## File Structure

```
studyhelper/
├── knowledge/                          # RAG Knowledge Base
│   ├── RAG.txt                        # Lecture content on Retrieval-Augmented Generation
│   ├── 4T.txt                         # Lecture content on 4 Ts framework
│   ├── LLM.txt                        # Lecture content on Large Language Models
│   └── user_preference.txt            # User context
│
├── output/                             # Generated Files (created by agents)
│   ├── index.html                     # Generated HTML flashcards
│   ├── styles.css                     # Generated CSS styling
│   └── app.js                         # Generated JavaScript interactivity
│
├── src/studyhelper/
│   ├── crew.py                        # Crew orchestration with 3 agents
│   ├── main.py                        # Entry point for running crew
│   │
│   ├── config/
│   │   ├── agents.yaml               # Agent definitions with 4 Ts
│   │   └── tasks.yaml                # Task definitions with 4 Ts prompts
│   │
│   └── tools/
│       ├── knowledge_reader_tool.py   # Reads lecture files from knowledge/
│       ├── html_writer_tool.py        # Writes HTML output file
│       ├── css_writer_tool.py         # Writes CSS output file
│       └── js_writer_tool.py          # Writes JavaScript output file
```

## Key Features

### 4 Ts Framework Integration
All agent prompts include explicit sections for:
- **[TRAITS]**: Agent expertise and background
- **[TASK]**: Specific deliverable and requirements
- **[TONE]**: Communication style and code quality standards
- **[TARGET]**: Intended audience and use cases

### RAG (Retrieval-Augmented Generation)
- Knowledge files stored as plain text in `knowledge/` directory
- Agents have access to lecture content via Knowledge Reader tool
- Supports multiple subjects (RAG.txt, 4T.txt, LLM.txt, etc.)

### File I/O Tools
- **KnowledgeReaderTool**: Reads any .txt file from knowledge/ directory
- **HTMLWriterTool**: Saves HTML to output/index.html
- **CSSWriterTool**: Saves CSS to output/styles.css
- **JSWriterTool**: Saves JavaScript to output/app.js

### Ollama Integration
- Uses local Ollama instance with `gpt-oss:120b-cloud` model
- Configured in `crew.py` via `_get_ollama_llm()` method
- No external API keys required

## Usage

### Prerequisites
1. **Ollama Running**: Start Ollama and ensure it's listening on `http://localhost:11434`
   ```bash
   ollama serve
   ```

2. **Model Available**: Pull the gpt-oss:120b-cloud model
   ```bash
   ollama pull gpt-oss:120b-cloud
   ```

3. **Dependencies Installed**:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Study Helper

#### Basic Run (Default: LLM subject, 10 questions, medium difficulty)
```bash
cd studyhelper
python src/studyhelper/main.py
```

#### Customizing the Generation
Edit `src/studyhelper/main.py` `run()` function:
```python
inputs = {
    'subject': 'RAG',           # Subject (RAG, 4T, LLM, etc.)
    'num_questions': '5',       # Number of flashcards
    'difficulty': 'easy'        # Difficulty level (easy/medium/hard)
}
```

#### Output Files
After running, check the `output/` directory:
- `index.html` - Complete HTML structure with embedded flashcard data
- `styles.css` - Responsive styling with animations
- `app.js` - Interactive card flip and navigation logic

#### Testing the Flashcards
1. Open `output/index.html` in a web browser
2. Click on cards to flip between questions and answers
3. Use next/previous buttons or arrow keys to navigate
4. Progress counter tracks your position

## Adding New Subjects

To create flashcards for a new subject:

1. **Create a Knowledge File**:
   ```bash
   # Create knowledge/YOUR_SUBJECT.txt with lecture content
   ```

2. **Update main.py**:
   ```python
   inputs = {
       'subject': 'YOUR_SUBJECT',
       'num_questions': '10',
       'difficulty': 'medium'
   }
   ```

3. **Run the Crew**:
   ```bash
   python src/studyhelper/main.py
   ```

## Configuration

### Model Configuration
- **File**: `src/studyhelper/crew.py`
- **Change Model**: Edit `_get_ollama_llm()` method
  ```python
  def _get_ollama_llm(self) -> LLM:
      return LLM(
          model="ollama/llama3.1",  # Change this
          base_url="http://localhost:11434"
      )
  ```

### Agent Customization
- **File**: `src/studyhelper/config/agents.yaml`
- Modify agent roles, goals, or expertise traits
- Update 4 Ts framework sections as needed

### Task Customization
- **File**: `src/studyhelper/config/tasks.yaml`
- Adjust generation requirements
- Modify 4 Ts prompt structure
- Change output expectations

## Troubleshooting

### Error: "Ollama connection refused"
- Ensure Ollama is running: `ollama serve`
- Check Ollama is accessible at `http://localhost:11434`
- Verify model is pulled: `ollama list`

### Error: "Knowledge file not found"
- Verify subject file exists in `studyhelper/knowledge/`
- File should be named `{subject}.txt`
- Check file is not empty

### Generated output not appearing
- Check `output/` directory exists (created automatically)
- Verify write permissions on output directory
- Check crew execution completed without errors in console

## Example Generation Process

1. **Frontend Agent** reads from `knowledge/LLM.txt`
   - Generates 10 semantic HTML questions/answers
   - Creates structure for flip animations
   - Embeds flashcard data in HTML

2. **Stylist Agent** styles the generated HTML
   - Creates responsive CSS for mobile/desktop
   - Adds flip animation effects
   - Implements color scheme for studying

3. **Backend Agent** implements interaction
   - Handles card flips with smooth transitions
   - Adds keyboard navigation (arrow keys, spacebar)
   - Tracks progress with localStorage

## Next Steps

1. ✅ **MVP Complete**: 3-agent system generating full flashcard apps
2. 📚 **Add More Subjects**: Create additional .txt files in `knowledge/`
3. 🎨 **Customize Design**: Modify agents.yaml and tasks.yaml to change style
4. 🧪 **Refine Prompts**: Adjust 4 Ts framework for better output quality
5. 📊 **Track Progress**: Implement analytics in generated JavaScript

## Notes

- The system uses sequential processing (HTML → CSS → JS)
- All agents run locally with Ollama
- Generated flashcards are fully self-contained (no external dependencies)
- Knowledge base can be expanded with new subjects
- 4 Ts framework ensures consistent, high-quality output
