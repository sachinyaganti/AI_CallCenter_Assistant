from backend.entities import extract_entities

sample = """

Customer:
My name is Sachin Yaganti.

Order Number ORD45879

I bought Dell Inspiron Laptop.

Phone 9876543210

Email sachin@gmail.com

"""

print(extract_entities(sample))