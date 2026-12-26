import asyncio
import threading
import time

def background_task():
    for i in range(1, 4):
        print(f"Thread task running: {i}")
        time.sleep(1)

async def async_task():
    for i in range(1, 4):
        print(f"Async task running: {i}")
        await asyncio.sleep(1)

async def main():
    thread = threading.Thread(target=background_task)

    thread.start()

    await async_task()

    thread.join()

    print("All tasks completed successfully!")

asyncio.run(main())
