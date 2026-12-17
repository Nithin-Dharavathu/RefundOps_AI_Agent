from agent.model_configure import llm, groq_llm
from agent.object_pydantic import ResponseQuery
from agent.tools import tools_list
from agent.prompts import system_Prompt
from uuid import uuid4
from langgraph.checkpoint.memory import InMemorySaver
from langchain.agents import create_agent
from langchain.agents.structured_output import ToolStrategy
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv

load_dotenv()

agent = create_agent(
    model = groq_llm,
    tools = tools_list,
    system_prompt = system_Prompt,
    response_format = ToolStrategy(ResponseQuery),
    checkpointer = InMemorySaver()
)


def chatbot_conversation():
    Messages = []
    session_token = str(uuid4())
    print("session token :: ",session_token, "\n")
    config = {
        "configurable" :{
            "thread_id" : session_token
        }
    }
    user_input = "I want the refund for my product !"
    print("you :: ",user_input,"\n")
    condition = True

    while condition:
        response = agent.invoke({"messages" : HumanMessage(content=user_input)}, config=config)
        print("Refund Agent message::",response["structured_response"].AiResponse)
        Messages.append(response)
        condition = response["structured_response"].followup
        if condition:
            user_input = input("\nyou:: ")
        
    print("\nThankyou for Your valuable time, feel free ask anything related to Refund!")

chatbot_conversation()
