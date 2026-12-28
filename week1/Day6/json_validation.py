
import json

# Sample structured JSON response
response_text = """
{
    "name": "Ananya",
    "qualification": "MCA",
    "graduation_year": 2025,
    "experience": "Fresher",
    "skills": ["Python", "Django", "SQL", "HTML"]
}
"""

try:
    # Parse JSON string into Python dictionary
    data = json.loads(response_text)

    # Required fields
    required_fields = [
        "name",
        "qualification",
        "graduation_year",
        "experience",
        "skills"
    ]

    # Check missing fields
    missing_fields = [
        field for field in required_fields
        if field not in data
    ]

    if missing_fields:
        print("Missing fields:", missing_fields)
    else:
        print("JSON format is valid.")
        print("All required fields are present.")

        print("\nCandidate Details:")
        print("Name:", data["name"])
        print("Qualification:", data["qualification"])
        print("Graduation Year:", data["graduation_year"])
        print("Experience:", data["experience"])
        print("Skills:", ", ".join(data["skills"]))

except json.JSONDecodeError:
    print("Invalid JSON format.")
