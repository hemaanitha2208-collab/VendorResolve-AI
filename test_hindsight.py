import os
from dotenv import load_dotenv
from hindsight_client import Hindsight

load_dotenv()

client = Hindsight(
    base_url=os.getenv("HINDSIGHT_BASE_URL"),
    api_key=os.getenv("HINDSIGHT_API_KEY")
)

try:
    client.retain(
        bank_id="vendorresolve-ai",
        content="ABC Suppliers previously submitted an invoice for Rs. 15000 against a purchase order of Rs. 12000. The verified discrepancy was Rs. 3000."
    )

    print("Memory stored successfully!")

    result = client.recall(
        bank_id="vendorresolve-ai",
        query="What was the previous invoice discrepancy for ABC Suppliers?"
    )

    print("\nRecalled memories:")
    for memory in result.results:
        print(memory.text)

except Exception as e:
    print("Hindsight connection error:", e)

finally:
    client.close()
