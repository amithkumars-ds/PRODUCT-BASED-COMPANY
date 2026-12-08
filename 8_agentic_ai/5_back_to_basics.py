get_weather = {
        "name": "get_weather",
        "description": "Use this tool to fetch weather for a city.",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "Name of the city you want to fetch the weather for."
                    }
                },
            "required": ["city"]
            }
        }

get_time = {
        "name": "get_time",
        "description": "Use this tool to fetch time for a city.",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "Name of the city you want to fetch the time for."
                    }
                },
            "required": ["city"]
            }
        }

tool_registry = [
        {"type": "function", **get_weather},
        {"type": "function", **get_time}
        ]

def get_weather(city):
    return f"Weather in {city} is sunny"

def get_time(city):
    return f"Current time in {city} is 10:30 AM"

def execute_tool(tool_name, city):
    available_tools = {
            "get_weather": get_weather,
            "get_time": get_time
            }

    tool_name = tool_registry[tool_name]
    arguments = tool_registry[arguments]

    tool = available_tools.get(tool_name)

    if tool is None:
        return f"Unknown tool"

    return tool(**arguments)

def simulate_llm(user_query:str):
    query = user_query.lower()

    if "weather" in query:
        return "get_weather"

    elif "time" in query:
        return "get_time"

    else:
        return None




if __name__ == "__main__":
    query = "What is the time in china"
    tool = simulate_llm(query)
    result = execute_tool(tool, "china")

    print(result)
