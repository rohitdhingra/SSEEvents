# SSE Events Consumer

This Python script consumes Server-Sent Events (SSE) from the Groq API to retrieve the full response to a user query.

## Features

- Streams responses from Groq API using SSE.
- Accumulates the full content from the streaming response.
- Handles errors and invalid JSON gracefully.

## Setup

1. Ensure you have Python 3 installed.

2. Create a virtual environment:
   ```
   python3 -m venv .venv
   ```

3. Activate the virtual environment:
   - On macOS/Linux: `source venv/bin/activate`
   - On Windows: `venv\Scripts\activate`

4. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. Set your Groq API key as an environment variable (optional):
   ```
   export GROQ_API_KEY=your_api_key_here
   ```

   To make it persistent across sessions, add the above line to your shell profile (e.g., `~/.zshrc` for zsh) and run `source ~/.zshrc`.

   Alternatively, if the environment variable is not set, the script will prompt you to enter the API key interactively.

2. Run the script with a query:
   ```
   python sse_consumer.py "Your query here"
   ```

   Or run without arguments to enter the query interactively:
   ```
   python sse_consumer.py
   ```

## Requirements

- Python 3.x
- requests library (installed via requirements.txt)

## API Details

- Uses the Groq API endpoint: `https://api.groq.com/openai/v1/chat/completions`
- Model: `gemma-7b-it`
- Streaming enabled for SSE consumption.

## Curl Example

To test the API directly with curl, use the following command (replace `YOUR_API_KEY` with your actual Groq API key and adjust the query as needed):

```
curl -X POST https://api.groq.com/openai/v1/chat/completions \
-H "Authorization: Bearer YOUR_API_KEY" \
-H "Content-Type: application/json" \
-d '{
  "model": "llama-3.1-8b-instant",
  "messages": [{"role": "user", "content": "Your query here"}],
  "stream": true
}'
```

This will stream the response as SSE events.
