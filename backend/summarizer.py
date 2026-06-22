import json

from backend.llm_client import get_client, get_model
from backend.prompts import CALL_SUMMARIZATION_PROMPT


client = get_client()
model = get_model()


def summarize_call(transcript):

    prompt = CALL_SUMMARIZATION_PROMPT.format(
        text=transcript
    )

    response = client.chat.completions.create(

        model=model,

        temperature=0.2,

        messages=[

            {
                "role": "system",
                "content": "You are an AI Call Center Assistant."
            },

            {
                "role": "user",
                "content": prompt
            }

        ]

    )

    result = response.choices[0].message.content

    try:

        return json.loads(result)

    except Exception:

        return {

            "summary": result,

            "customer_intent": "",

            "sentiment": "Unknown",

            "priority": "Unknown",

            "key_issues": [],

            "action_items": []

        }