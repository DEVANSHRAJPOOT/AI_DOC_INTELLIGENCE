from openai import OpenAI
from extraction.section_schema import SectionExtraction, Section
from config import OPENAI_API_KEY
import json
import re

client = OpenAI(api_key=OPENAI_API_KEY)


def extract_sections(pages: list[dict]) -> SectionExtraction:
    prompt = f"""
You are a document parsing system.

Split the document into logical sections.

Rules:
- Use ONLY the provided page numbers
- Do NOT hallucinate sections
- If the document is short or unstructured, return ONE section
- Return STRICT JSON only

JSON SCHEMA:
{json.dumps(SectionExtraction.model_json_schema(), indent=2)}

DOCUMENT WITH PAGE NUMBERS:
{json.dumps(pages[:10], indent=2)}
"""

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt,
    )

    raw = ""
    for item in response.output:
        for c in item.content:
            if c.type == "output_text":
                raw += c.text

    # 🔥 REMOVE MARKDOWN CODE FENCES
    raw = raw.strip()
    raw = raw.replace("```json", "").replace("```", "").strip()


    print("----- RAW SECTION LLM OUTPUT -----")
    print(raw)

    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON returned by LLM:\n{raw}") from e

    if not data.get("sections"):
        raise ValueError("Section extraction returned ZERO sections")

    return SectionExtraction(**data)


    # ✅ FALLBACK (THIS IS THE KEY FIX)
    if not section_data.sections:
        print("⚠️ No sections detected → creating fallback section")

        full_text = "\n".join(p["text"] for p in pages if p.get("text"))

        section_data = SectionExtraction(
            sections=[
                Section(
                    section_title="Full Document",
                    page_start=1,
                    page_end=len(pages),
                    text=full_text,
                )
            ]
        )

    return section_data
