import json
import re

from backend.llm_client import get_client, get_model
from backend.entity_prompt import ENTITY_PROMPT

client = get_client()
model = get_model()


def extract_entities(text):

    prompt = ENTITY_PROMPT.format(text=text)

    response = client.chat.completions.create(
        model=model,
        temperature=0,
        messages=[
            {
                "role": "system",
                "content": "Return ONLY valid JSON."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    result = response.choices[0].message.content.strip()

    print("\nRAW RESPONSE:\n")
    print(result)

    # Remove markdown code fences if present
    result = result.replace("```json", "")
    result = result.replace("```", "").strip()

    # Extract JSON object
    match = re.search(r"\{.*\}", result, re.DOTALL)

    if match:
        result = match.group(0)

    try:
        return json.loads(result)

    except json.JSONDecodeError as e:
        print("JSON Error:", e)
        print(result)

        return {
            "customer_name": "",
            "order_id": "",
            "product": "",
            "phone": "",
            "email": "",
            "company": "",
            "location": "",
            "date": ""
        }