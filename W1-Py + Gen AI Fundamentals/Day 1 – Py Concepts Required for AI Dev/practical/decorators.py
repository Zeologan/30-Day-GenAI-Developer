import time
from functools import wraps


def execution_timer(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        start_time = time.perf_counter()

        try:
            result = func(*args, **kwargs)
            return result

        finally:
            end_time = time.perf_counter()

            execution_time = end_time - start_time

            print(
                f"{func.__name__} executed in "
                f"{execution_time:.4f} seconds"
            )

    return wrapper

@execution_timer
def generate_response():
    print("Generating AI response...")