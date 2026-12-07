import asyncio
import aiohttp
import os
import time

# Settings outside code - Security: no secrets in code
API_BASE = os.environ.get("API_BASE", "https://jsonplaceholder.typicode.com")

async def fetch_one(session, url, filename):
    try:
        async with session.get(url, timeout=10) as resp:
            if resp.status != 200:
                return f"Failed {url}: {resp.status}"
            data = await resp.text()
            # Security: unsafe input check - no path traversal
            safe_name = os.path.basename(filename)
            with open(safe_name, "w", encoding="utf-8") as f:
                f.write(data)
            return f"Downloaded {safe_name}: {len(data)} chars"
    except Exception as e:
        return f"Error {url}: {e}"

async def main():
    start = time.time()
    urls = [
        (f"{API_BASE}/posts/1", "appointment_1.json"),
        (f"{API_BASE}/posts/2", "appointment_2.json"),
        (f"{API_BASE}/users/1", "doctor_1.json"),
    ]
    async with aiohttp.ClientSession() as session:
        # Concurrent download - anni okesari
        results = await asyncio.gather(*[fetch_one(session, u, f) for u, f in urls])
        for r in results:
            print(r)
    print(f"Total time: {time.time()-start:.2f}s")

if __name__ == "__main__":
    asyncio.run(main())
