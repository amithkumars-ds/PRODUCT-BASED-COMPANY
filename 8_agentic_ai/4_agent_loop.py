import json

get_weather = {
        "name": "get_weather",
        "description": "Call this tool when you need to fetch weather of a city",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "name of the city you need the weather for"}
                },
            "required": ["city"]
            }
        }


get_time = {
        "name": "get_time",
        "description": "Call this tool to fetch current time for a city.",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "name of the city to fetch the current time for."}
                },
            "required": ["city"]
            }
        }


tools = [
        {"type": "function", **get_weather},
        {"type": "function", **get_time},
        ]

# create an openAI LLM Request
from openai import OpenAI
client = OpenAI()

def call_llm(user_query: str):
    response = client.responses.create(
            model="gpt-6.2-astra",
            input=user_query,
            tools=tools
            )

    for item in response.output:
        if item.type == "function_call":
            tool_call = {
                    "tool": item.name,
                    "arguments": json.loads(item.arguments),
                    "call_id": item.call_id
                    }
            return response, tool_call

    return response, None


def get_weather(city):
    return f"Weather for {city} is xx"

def get_time(city):
    return f"Time in {city} is xx"

def execute_tool(tool_call):
    available_tools = {
            "get_weather": get_weather,
            "get_time": get_time
            }

    tool_name = tool_call["tool"]    
    arguments = tool_call["arguments"]

    function = available_tools.get(tool_name)
    if function is None:
        return "Unknown tool"

    return function(**arguments)



if __name__ == "__main__":


def run_agent(user_query:str):
    response = send_initial_request(user_query)

    iteration = 0

    while iteration < 5:
        # 1. inspect response.output
        response, tool_call = call_llm("What is the weather in tokyo now?")
        if tool_call:
            result = execute_tool(tool_call)

            print(result)
            
            final_response = client.responses.create(
                    model="gpt-6.2-astra",
                    previous_response_id=response.id,
                    input=[
                        {
                            "type": "function_call_output",
                            "call_id": tool_call["call_id"],
                            "output": result
                            }
                        ]
                    )

            print(final_response.output_text)
 
