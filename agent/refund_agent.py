from agent.model_configure import llm, groq_llm
from agent.object_pydantic import ResponseQuery
from agent.tools import tools_list
from agent.prompts import system_Prompt
# from uuid import uuid4
# from langgraph.checkpointer.memory import InMemorySaver
from langchain.agents import create_agent
from langchain.agents.structured_output import ToolStrategy
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv

load_dotenv()

agent = create_agent(
    model = groq_llm,
    tools = tools_list,
    system_prompt = system_Prompt,
    response_format = ToolStrategy(ResponseQuery)
    # checkpointer = InMemorySaver()
)

def chatbot_conversation():

    # config = {
    #     "configurable" : {
    #         "thread_id" : str(uuid4())
    #     }
    # }

    query= HumanMessage(content="i want the refund of my product user_id is user125")
    followup = True
    
    while followup:
        response = agent.invoke({"messages" : [query]})
        print(response["structured_response"], "\n\n")
        for d in response.values():
            print(d,"\n\n")
        break

chatbot_conversation()
