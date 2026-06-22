ENTITY_PROMPT = """
You are an AI information extraction system.

Extract the following information from the transcript.

Return ONLY valid JSON.

Schema:

{{
    "customer_name":"",
    "order_id":"",
    "product":"",
    "phone":"",
    "email":"",
    "company":"",
    "location":"",
    "date":""
}}

If information is unavailable,
return an empty string.

Transcript:

{text}
"""