from openai import OpenAI

client = OpenAI()

SYSTEM_PROMPT = """
You are an expert document analyst.
Answer ONLY using the provided context.
If the answer is not present, say:
"The document does not contain this information."
"""


def answer_from_chunks(question: str, chunks):
    context = "\n\n".join(
        f"- {c.chunk_text}" for c in chunks
    )

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": f"""
Context:
{context}

Question:
{question}
"""
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content
