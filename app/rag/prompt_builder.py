class PromptBuilder:

    @staticmethod
    def build_research_prompt(
        query: str,
        retrieved_chunks: list
    ):

        context = ""

        for index, chunk in enumerate(retrieved_chunks, start=1):

            payload = chunk["payload"]

            context += f"""
            
            [Context {index}]

            Title:
            {payload.get("title", "")}

            Summary:
            {payload.get("summary", "")}

            Source:
            {payload.get("source", "")}

            Ticker:
            {payload.get("ticker", "")}

            """

        prompt = f"""
You are an expert AI Financial Research Assistant.

Your task is to answer the user's question ONLY using the retrieved financial context below.

Rules:
- Do NOT invent facts.
- Do NOT use outside knowledge.
- If the retrieved context is insufficient, clearly say so.
- Explain bullish and bearish factors when relevant.
- Mention important risks if available.
- Keep the response professional and concise.
- Reference source titles naturally when useful.

User Question:
{query}


Retrieved Financial Context:
{context}


Now generate a grounded financial analysis answer.
"""

        return prompt