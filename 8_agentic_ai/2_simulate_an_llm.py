"""
Create a function called simulate_llm(user_query).

It should return a dictionary representing a tool-call decision.

For now, support these two requests:
- "What's the weather in Bengaluru?"
- "What time is it in Tokyo?"

Expected output structure:
    {
        "tool": "get_weather",    
        "arguments": {
            "city": "Bengaluru"
        }
    }

Your existing dispatcher should execute the returned tool.
"""

def get_weather(city):
    return f"Weather for {city} is xx"

def get_time(city):
    return f"Time in {city} is xx"


def simulate_llm(user_query:str):
    query = user_query.lower()

    if "weather" in query and "bengaluru" in query:
        return {
                "tool": "get_weather",
                "arguments": {
                    "city": "bengaluru"
                    }
                }

    elif "time" in query and "tokyo" in query:
        return {
                "tool": "get_time",
                "arguments": {
                    "city": "tokyo"
                    }
                }

    else:
        return None


def execute_tool(trigger:dict):
    if trigger is None:
        return "Sorry, I cannot handle that request"

    tools = {
            "get_weather": get_weather,
            "get_time": get_time
            }

    tool_name = trigger.get("tool")
    arguments = trigger.get("arguments", {})
    tool_executable = tools.get(tool_name)

    if tool_executable is None:
        return f"Unknown tool: {tool_name}"

    return tool_executable(**arguments)


# llm decides to call a tool
trigger = simulate_llm("Get weather for bengaluru")
response = execute_tool(trigger)
print(response)

# llm decides to call a different tool
trigger = simulate_llm("Get time in tokyo")
response = execute_tool(trigger)
print(response)
