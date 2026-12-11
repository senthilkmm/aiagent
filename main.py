import os
import argparse
import json
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions
from call_function import call_function

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

def get_completions():
  if api_key is None:
      raise RuntimeError("openrouter api key not found")
  
  client = OpenAI(
          base_url="https://openrouter.ai/api/v1",
          api_key=api_key,
          )
  
  # user_prompt = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
  parser = argparse.ArgumentParser(description="AIAgent")
  parser.add_argument("user_prompt", type=str, help="User prompt")
  parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
  args = parser.parse_args()
  user_prompt = args.user_prompt
  messages = [
    {
      "role": "system",
      "content": system_prompt,
    },
    {
      "role": "user",
      "content": user_prompt,
    }
  ]

  for _ in range(20):
    response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=available_functions,
    )
    
    if response.usage is None:
        raise RuntimeError("error getting usage")

    res_msg = response.choices[0].message
    messages.append(res_msg)
    
    if args.verbose:
      print("User prompt:", user_prompt)
      print("Prompt tokens:", response.usage.prompt_tokens)
      print("Response tokens:", response.usage.completion_tokens)

    if res_msg.tool_calls:
      for tool_call in res_msg.tool_calls:
        function_args = json.loads(tool_call.function.arguments or "{}")
        result_message = call_function(tool_call, args.verbose)
        messages.append(result_message)
        if args.verbose:
            print(f"-> {result_message['content']}")
    else:
        print("Response:")
        print(res_msg.content)
        return

  print("Error: Number of tries exceeded! No final response yet.")
  exit(1)

def main():
    get_completions()


if __name__ == "__main__":
    main()
