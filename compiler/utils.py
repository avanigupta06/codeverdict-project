from openai import OpenAI
from django.conf import settings


def clean_text(text):
    symbols = ["**", "`", "###", "##", "*"]
    for s in symbols:
        text = text.replace(s, "")
    return text.strip()


def get_ai_guide(code, problem_desc, language, action):

    client = OpenAI(
        api_key=settings.GROQ_API_KEY,
        base_url="https://api.groq.com/openai/v1"
    )

    base_context = f"""
Problem:
{problem_desc}

Language:
{language}

Code:
{code}
"""

    common_rules = """
IMPORTANT RULES:
- Return ONLY plain text
- Do NOT use markdown
- Do NOT use ** or bullets
- Do NOT use headings
- Keep formatting simple
- Keep response concise
"""

    if action == "hint":
        prompt = base_context + common_rules + """
Give ONLY a small hint.
Do not give full solution.
Maximum 50 words.
"""

    elif action == "approach":
        prompt = base_context + common_rules + """
Explain the optimal approach simply.
Mention time complexity.
Do NOT write code.
Maximum 200 words.
"""

    elif action == "mistake":
        prompt = base_context + common_rules + """
Find mistakes in the code.
Be specific and short.
If no mistake, say:
Code looks correct.
"""

    elif action == "feedback":
        prompt = base_context + common_rules + """
Give short improvement suggestions for readability and optimization.
Maximum 120 words.
"""

    elif action == "review":
        prompt = base_context + common_rules + """
Act as a competitive programming judge.

Classify into:
Incorrect
Inefficient
Needs Improvement
Optimal

Start with:
Status: <status>

Then explain briefly.
Maximum 150 words.
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": "You are a coding assistant that returns only plain text without markdown."
            },
            {"role": "user", "content": prompt}
        ],
        temperature=0.2,
        max_tokens=500
    )

    return clean_text(response.choices[0].message.content)