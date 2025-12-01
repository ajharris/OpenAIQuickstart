import dotenv
from openai import OpenAI

dotenv.load_dotenv()
client = OpenAI()

response = client.responses.create(
    model="gpt-5-nano",
    input = "Explain the theory of relativity in simple terms."
)
print(response)