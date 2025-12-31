from openai import OpenAI

client = OpenAI()

def answer_question(question: str, context_chunks: list[str]):
    context = "\n\n".join(context_chunks)

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=f"""
You are a financial document analyst.

Answer the question using ONLY the context.
Cite sections where applicable.

Context:
{context}

Question:
{question}
""",
    )

    return response.output_text
