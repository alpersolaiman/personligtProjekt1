import httpx
import time


try:
    start = time.perf_counter()

    response = httpx.get("https://kth.se", timeout=5.0, follow_redirects=True)

    end = time.perf_counter()
    duration_ms = round((end - start) * 1000)

    print("website visited =", response.url)
    print("time elapsed =", duration_ms, "ms")
    print("status_code =", response.status_code)

except httpx.RequestError as error:
    print("Failed, error:", error)



