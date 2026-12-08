"""
First, understand the difference between an ordinary Python program and an AI agent.

Consider this task: "Tell me whether 25 is greater than 20."

A normal Python program: a = 25b = 20if a > b:    print("A is greater")

The programmer explicitly defines the decision.

Now imagine an application where an LLM receives a task and decides what operation is needed.

The LLM is the decision-making component. Python functions provide capabilities it can use.

An AI agent is broadly an AI system that can pursue a goal by selecting actions and using 
available capabilities, rather than simply generating a response.
"""

def get_weather(city):
    return f"Weather for {city} is xx"

def get_time(city):
    return f"Time in {city} is xx"

def execute_tool(tool_name, argument):
    tools = {
            "get_weather": get_weather,
            "get_time": get_time
            }
    tool_call = tools.get(tool_name)(argument)

    return tool_call
