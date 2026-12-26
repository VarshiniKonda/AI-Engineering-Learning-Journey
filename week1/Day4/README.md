
# Day 4 - Working with LLM APIs

## Overview

Today, I learned how APIs work and how to connect Python applications with a Large Language Model (LLM) API.

I used the Google Gemini API to send prompts and receive AI-generated responses.

## Topics Covered

- What is an API?
- What is an LLM API?
- API requests and responses
- API keys and authentication
- Connecting Python with Gemini API
- Dynamic user prompts
- Basic API error handling
- Handling multiple API requests

## Hands-on Practice

### 1. API Basics
File: `api_basics.py`

- Practiced API request and response concepts.
- Explored JSON data structures.
- Understood basic API terminology.

Note: This file demonstrates a simulated API request and response. It does not make a real API call.

### 2. Gemini API Integration
File: `llm_api.py`

- Connected Python with Google Gemini API.
- Loaded the API key using a `.env` file.
- Sent user prompts to the Gemini model.
- Displayed AI-generated responses.
- Implemented basic error handling.
- Supported multiple questions in one session.

This exercise makes actual API requests to Gemini.

## Technologies Used

- Python
- Google Gemini API
- Google Gen AI SDK
- python-dotenv
- JSON

## Installation

Install the required packages:

```bash
pip install google-genai python-dotenv
```

## API Key Setup

1. Create a Gemini API key using Google AI Studio.
2. Create a `.env` file inside the Day4 folder.
3. Add your API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Never upload your API key to GitHub.

## Run the Programs

Run API basics:

```bash
python api_basics.py
```

Run Gemini API chat:

```bash
python llm_api.py
```

## Real-World Applications

LLM APIs are used in:

- Customer support chatbots
- AI-powered assistants
- Question-answering applications
- Content generation tools
- Resume analysis applications

## What I Learned

- How APIs allow applications to communicate.
- How LLM APIs connect Python applications with AI models.
- How API keys are used for authentication.
- How to send prompts and receive AI-generated responses.
- How to handle basic API errors.

## Important Note

The API basics exercise uses simulated data. The Gemini integration performs real API requests and generates responses using the configured model.
