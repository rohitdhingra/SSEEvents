import sys
import requests
import json
import os

def get_full_response(api_key, query):
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "llama-3.1-8b-instant",
        "messages": [{"role": "user", "content": query}],
        "stream": True
    }
    full_content = ""
    usage = None
    try:
        with requests.post(url, headers=headers, json=data, stream=True) as r:
            if r.status_code != 200:
                print(f"Error: {r.status_code} {r.text}")
                return None
            for line in r.iter_lines():
                if line:
                    line = line.decode('utf-8')
                    if line.startswith('data: '):
                        data_str = line[6:]
                        if data_str == '[DONE]':
                            break
                        try:
                            event = json.loads(data_str)
                            if 'usage' in event:
                                usage = event['usage']
                            delta = event['choices'][0]['delta']
                            if 'content' in delta:
                                full_content += delta['content']
                        except json.JSONDecodeError:
                            pass  # Ignore invalid JSON lines
    except Exception as e:
        print(f"Request failed: {e}")
        return None
    return full_content, usage

if __name__ == "__main__":
    api_key = os.getenv('GROQ_API_KEY')
    if not api_key:
        api_key = input("Enter your Groq API key: ").strip()
        if not api_key:
            print("No API key provided.")
            sys.exit(1)

    query = sys.argv[1] if len(sys.argv) > 1 else input("Enter your query: ").strip()
    if not query:
        print("No query provided.")
        sys.exit(1)

    response = get_full_response(api_key, query)
    if response is not None:
        full_response, usage = response
        print("Full response:")
        print(full_response)
        print("Usage statistics:")
        print(usage)
    else:
        print("Failed to get response.")
