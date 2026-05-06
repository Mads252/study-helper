from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from studyhelper.tools.knowledge_reader_tool import KnowledgeReaderTool
from studyhelper.tools.html_writer_tool import HTMLWriterTool
from studyhelper.tools.css_writer_tool import CSSWriterTool
from studyhelper.tools.js_writer_tool import JSWriterTool


@CrewBase
class Studyhelper():
    """Study Helper Crew - Generates interactive flashcard study materials"""

    agents: list[BaseAgent]
    tasks: list[Task]

    # Ollama LLM configuration
    def _get_ollama_llm(self) -> LLM:
        return LLM(
            model="ollama/gpt-oss:120b-cloud",
            base_url="http://localhost:11434"
        )

    @agent
    def frontend_developer(self) -> Agent:
        return Agent(
            config=self.agents_config['frontend_developer'],
            tools=[KnowledgeReaderTool()],
            llm=self._get_ollama_llm(),
            verbose=True
        )

    @agent
    def stylist_designer(self) -> Agent:
        return Agent(
            config=self.agents_config['stylist_designer'],
            tools=[CSSWriterTool()],
            llm=self._get_ollama_llm(),
            verbose=True
        )

    @agent
    def backend_developer(self) -> Agent:
        return Agent(
            config=self.agents_config['backend_developer'],
            tools=[JSWriterTool()],
            llm=self._get_ollama_llm(),
            verbose=True
        )

    @task
    def generate_html_task(self) -> Task:
        return Task(
            config=self.tasks_config['generate_html_task'],
            agent=self.frontend_developer(),
            output_file='output/index.html'
        )

    @task
    def generate_css_task(self) -> Task:
        return Task(
            config=self.tasks_config['generate_css_task'],
            agent=self.stylist_designer(),
            output_file='output/styles.css'
        )

    @task
    def generate_javascript_task(self) -> Task:
        return Task(
            config=self.tasks_config['generate_javascript_task'],
            agent=self.backend_developer(),
            output_file='output/app.js'
        )

    @crew
    def crew(self) -> Crew:
        """Creates the Study Helper crew for generating flashcard materials"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )

