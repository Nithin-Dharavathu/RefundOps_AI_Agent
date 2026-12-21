import os
import sys

from pathlib import Path
from uuid import uuid4
from deepeval.models import LiteLLMModel
from dotenv import load_dotenv

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1])
)

from agent.refund_agent import agent
from eval_dataset import dataset
from deepeval.integrations.langchain import CallbackHandler

from deepeval.metrics import ToolCorrectnessMetric
from deepeval.evaluate import evaluate
from deepeval.test_case import LLMTestCase, ToolCall

load_dotenv()

llm_judge = LiteLLMModel(
    model = "azure/gpt-4.1-mini",
    api_key = os.getenv("AZURE_OPENAI_API_KEY"),
    api_url = os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_version = os.getenv("AZURE_OPENAI_API_VERSION"),
    temperature = 0
)
for g in dataset.goldens:

    response = agent.invoke(
        {"messages": [{"role": "user", "content": g.input}]},
        config={
            "configurable": {"thread_id": str(uuid4())}
        }
    )

    result = response["structured_response"].AiResponse
    tools_list = []

    for message in response["messages"]:
        for tool_call in getattr(message, "tool_calls", []) or []:
            tools_list.append(
                ToolCall(
                    name=tool_call["name"],
                    input_parameters=tool_call["args"]
                )
            )

    test_case = LLMTestCase(
        input=g.input,
        actual_output=result,
        tools_called=tools_list,
        expected_tools=g.expected_tools
    )

    dataset.add_test_case(test_case)


metrics = [
    ToolCorrectnessMetric(
        threshold=0.8,
        model=llm_judge,
        include_reason=True
    )
]

evaluate(test_cases=dataset.test_cases, metrics=metrics)