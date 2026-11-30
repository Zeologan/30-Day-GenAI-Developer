# Decorators 

def log_execution(func):

    def wrapper(*args, **kwargs):
        print("Function started")

        result = func(*args, **kwargs)

        print("Function completed")

        return result

    return wrapper


@log_execution
def generate_response(prompt):
    return f"AI Response: {prompt}"


print(generate_response("Explain AI"))



# Generators

def generate_numbers():
    for i in range(5):
        yield i


numbers = generate_numbers()

for number in numbers:
    print(number)