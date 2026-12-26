
import json

# Sample API request
request_data = {
    "user": "Varshini",
    "message": "Explain Generative AI",
    "model": "Gemini"
}

# Sample API response
response_data = {
    "status": "success",
    "answer": "Generative AI creates new content such as text, images and code."
}

print("=" * 45)
print("API REQUEST AND RESPONSE")
print("=" * 45)

print("\nREQUEST DATA:")
print(json.dumps(request_data, indent=4))

print("\nRESPONSE DATA:")
print(json.dumps(response_data, indent=4))

print("\nAPI Status:", response_data["status"])
print("AI Answer:", response_data["answer"])
