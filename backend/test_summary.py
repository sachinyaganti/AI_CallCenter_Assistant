from backend.summarizer import summarize_call

sample = """
Agent:
Hello, how may I help you?

Customer:
I ordered a laptop 12 days ago.

It hasn't arrived.

Agent:
Shipment delayed due to weather.

Customer:
If it doesn't arrive tomorrow,
I want a refund.

Agent:
Certainly.
"""

result = summarize_call(sample)

print(result)