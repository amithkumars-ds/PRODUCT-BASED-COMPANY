from functools import wraps

def login_required(role:str):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            print(f"authenticating for role: {role}")
            print("authentication successful")
            
            result = func(*args, **kwargs)

            return result
        return wrapper
    return decorator


@login_required(role="admin")
def call_llm(query:str):
    print("Calling LLM...")
    print(f"LLM response for {query}")


def main():
    call_llm("What is the capital of Russia?")



if __name__ == "__main__":
    main()
