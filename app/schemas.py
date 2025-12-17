from pydantic import BaseModel
from typing import Optional

class ExtractedDocument(BaseModel):
    name: Optional[str]
    pan: Optional[str]
    gst: Optional[str]
    address: Optional[str]
