from pydantic import BaseModel
from typing import List


class Section(BaseModel):
    section_title: str
    page_start: int
    page_end: int
    text: str


class SectionExtraction(BaseModel):
    sections: List[Section]
