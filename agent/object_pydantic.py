from pydantic import BaseModel, Field

class ResponseQuery(BaseModel):
    UserInput: str = Field(description='give the response to the user query/message')
    FurtherConverstaion: bool = Field('if the further conversion is required to chat with te user give the boolean value True else, no need of the further of chat conversation with user return the value False', default=True)

class ProductName(BaseModel):
    ItemName: str = Field(description='Item Name of the user talks or purchased')