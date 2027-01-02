# Day 9 - LLM Decoding Strategies

## Overview

Today I learned about LLM decoding strategies and how they influence text generation.

## Topics Covered

### 1. Temperature
- Controls randomness in generated responses.
- Low temperature produces more focused responses.
- High temperature allows more variation.

### 2. Top-p
- Uses nucleus sampling.
- Controls the selection of probable next tokens.
- Lower values consider a narrower group of probable tokens.
- Higher values consider a wider group.

### 3. KV Cache
- Stores previously calculated Key and Value information in Transformer models.
- Avoids repeating some computations during text generation.
- Helps improve generation efficiency.

## Technologies Used

- Python
- Google Gemini API
- Google GenAI SDK
- python-dotenv
