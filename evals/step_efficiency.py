import sys
import os

from uuid import uuid4
from pathlib import Path
from dotenv import load_dotenv
from deepeval.models import LiteLLMModel
from deepeval.evaluate import AsyncConfig

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1])
)

from eval_dataset import dataset
from agent.refund_agent import agent

from deepeval.metrics import StepEfficiencyMetric
from deepeval.integrations.langchain import CallbackHandler

load_dotenv()


llm_judge = LiteLLMModel(
    model = "azure/gpt-4.1-mini",
    api_key = os.getenv("AZURE_OPENAI_API_KEY"),
    api_base = os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_version = os.getenv("AZURE_OPENAI_API_VERSION"),
    temperature = 0
)


metrices = [StepEfficiencyMetric(threshold=0.8, model=llm_judge, include_reason=True)]

for g in dataset.evals_iterator(metrics=metrices, async_config=AsyncConfig(
        run_async=True,
        max_concurrent=1,
        throttle_value=15
    )):
    response = agent.invoke(
        {"messages" : [{"role" : "user", "content" : g.input}]},
        config={
            "configurable" : {"thread_id" : str(uuid4)},
            "callbacks" : [CallbackHandler()]}
            )
