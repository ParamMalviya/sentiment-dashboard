from pydantic import BaseModel

class TextInput(BaseModel):
    text : str

class SentimentResponse(BaseModel):
    compound_score : float
    label : str

class BatchInput(BaseModel):
    batch_input : list[str]