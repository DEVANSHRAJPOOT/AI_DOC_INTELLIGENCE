from openai import OpenAI
from extraction.schema import DealMetadata
from config import OPENAI_API_KEY
import json
import re

client = OpenAI(api_key=OPENAI_API_KEY)


def extract_metadata(text: str) -> DealMetadata:
    prompt = f"""
You are an information extraction system.

Extract the following fields from the document:
- title
- sector
- issue_size
- currency
- announcement_date
- maturity_date

IMPORTANT RULES:
- Return ONLY valid JSON
- Do NOT include explanations or markdown
- If a field is missing, use null

JSON SCHEMA:
{DealMetadata.model_json_schema()}

DOCUMENT TEXT:
{text[:6000]}
"""

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt,
    )

    # 🔍 Extract all text chunks
    output_chunks = []
    for item in response.output:
        for content in item.content:
            if content.type == "output_text":
                output_chunks.append(content.text)

    raw_text = "\n".join(output_chunks).strip()

    print("----- RAW LLM OUTPUT -----")
    print(raw_text)

    # 🛡️ Extract JSON safely (even if model adds noise)
    json_match = re.search(r"\{.*\}", raw_text, re.DOTALL)
    if not json_match:
        raise ValueError("No JSON object found in LLM output")

    data = json.loads(json_match.group())

    return DealMetadata(**data)
