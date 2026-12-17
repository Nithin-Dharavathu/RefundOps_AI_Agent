from pydantic import BaseModel, Field

class ResponseQuery(BaseModel):
    AiResponse: str = Field(description='give the response to the user query/message')
    followup: bool = Field('if the further conversion is required to chat with te user give the boolean value True else, no need of the further of chat conversation with user return the value False, default = True')

class ProductName(BaseModel):
    itemName: str = Field(description='Name of the item')