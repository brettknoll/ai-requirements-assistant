import os
import openai

openai.api_key = os.getenv("OPENAI_API_KEY")

prompt_template = """
You are an AI Requirements Assistant. Your task is to extract structured business requirements, user stories, and acceptance criteria from the following unstructured input.

Input:
{text}

Instructions:
- Identify business requirements as high-level needs or goals.
- Format user stories using the template: “As a [role], I want to [action] so that [benefit].”
- Generate acceptance criteria using bullet points and Gherkin-style when appropriate.
- Maintain clarity, avoid duplication, and group related items.

Output Format:
## Business Requirements
- [Requirement 1]
- [Requirement 2]

## User Stories
- As a [role], I want to [action] so that [benefit].

## Acceptance Criteria
- [Story 1]
  - [Criterion 1]
  - [Criterion 2]
"""

async def extract_requirements(text: str):
    response = openai.ChatCompletion.acreate(
        model="gpt-4",  # Replace with "gpt-5" if available
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt_template.replace("{text}", text)}
        ],
        temperature=0.7
    )
    return {"output": response.choices[0].message.content}