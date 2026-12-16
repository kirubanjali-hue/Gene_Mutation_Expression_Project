
from pydantic import BaseModel, Field

class SequenceRequest(BaseModel):
    fasta_sequence: str = Field(
        min_length=1,
        max_length=10000,
        description="Maximum allowed sequence length is 10 KB"
    )
