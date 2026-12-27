
# Day 5 - Prompt Engineering and Context Management

## Overview

Today, I learned how to write effective prompts and how Large Language Models use conversation context to generate responses.

I practiced these concepts using the Google Gemini API.

## Topics Covered

- Prompt Engineering
- Clear and Specific Prompts
- Zero-shot Prompting
- Few-shot Prompting
- Role-based Prompting
- Context Management

## Hands-on Practice

| File | Practice |
|---|---|
| prompt_basics.py | Compared vague and clear prompts |
| zero_shot_few_shot.py | Compared zero-shot and few-shot prompting |
| role_based_prompt.py | Tested teacher, interviewer and developer roles |
| context_management.py | Practiced multi-turn conversations |

## Technologies Used

- Python
- Google Gemini API
- Google Gen AI SDK
- python-dotenv

## Setup

Install dependencies:

```bash
pip install google-genai python-dotenv
```

Use the API key stored in `week1/Day4/.env`.

Never upload API keys to GitHub.

## Run Programs

```bash
python prompt_basics.py
python zero_shot_few_shot.py
python role_based_prompt.py
python context_management.py
```

## Real-World Applications

- AI chatbots
- Virtual assistants
- Customer support
- Interview preparation tools
- AI content generation

## What I Learned

- How clear prompts improve AI responses.
- Difference between zero-shot and few-shot prompting.
- How roles guide AI responses.
- How conversation history helps maintain context.

## Important Note

All exercises use actual Gemini API requests and responses. Model responses may vary depending on the prompt and model.
