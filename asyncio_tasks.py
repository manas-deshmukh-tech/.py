import asyncio
import time

async def download_file(filename):
    print(f"Downloading {filename}...")
    await asyncio.sleep(2)
    print(f"{filename} downloaded successfully!")

async def main():
    start = time.time()

    await asyncio.gather(
        download_file("file1.pdf"),
        download_file("file2.pdf"),
        download_file("file3.pdf")
    )

    print("All downloads completed!")
    print("Total time:", round(time.time() - start, 2), "seconds")

asyncio.run(main())
