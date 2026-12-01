# A. Synchronous programming 

import time

def task(name):
    print(f"{name} started")
    time.sleep(3)
    print(f"{name} completed")


start = time.time()

task("Task 1")
task("Task 2")
task("Task 3")

print("Total:", time.time() - start)



# B. Asynchronous programming 

import asyncio
import time


async def task(name):

    print(f"{name} started")

    await asyncio.sleep(3)

    print(f"{name} completed")


async def main():

    await asyncio.gather(
        task("Task 1"),
        task("Task 2"),
        task("Task 3")
    )


start = time.time()

asyncio.run(main())

print("Total:", time.time() - start)