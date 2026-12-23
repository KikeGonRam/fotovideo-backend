import argparse
import mimetypes
import time
from pathlib import Path
from statistics import mean

from fastapi.testclient import TestClient

from app.main import app


def upload_file(client: TestClient, path: Path):
    with open(path, "rb") as f:
        ctype = mimetypes.guess_type(path)[0] or "application/octet-stream"
        files = {"file": (path.name, f, ctype)}
        start = time.perf_counter()
        resp = client.post("/api/v1/media/upload", files=files)
        elapsed = time.perf_counter() - start
    return resp, elapsed


def main(count: int):
    base = Path(__file__).resolve().parents[1] / "test_assets"
    img = base / "sample.png"
    vid = base / "videoplayback.mp4"
    if not img.exists() or not vid.exists():
        print("Assets not found in", base)
        return

    timings = []
    failures = 0
    sizes = []

    with TestClient(app) as client:
        for i in range(count):
            target = img if i % 2 == 0 else vid
            resp, t = upload_file(client, target)
            timings.append(t)
            if resp.status_code != 200:
                failures += 1
                print(f"[{i}] FAIL {resp.status_code} - {resp.text}")
            else:
                try:
                    data = resp.json()
                    sizes.append(data.get("size", 0))
                except Exception:
                    pass

            if (i + 1) % 50 == 0:
                print(f"Completed {i + 1}/{count} uploads")

    print("\nStress test summary")
    print("Total:", count)
    print("Failures:", failures)
    print("Average time (s):", round(mean(timings), 4) if timings else 0)
    print("Min time (s):", round(min(timings), 4) if timings else 0)
    print("Max time (s):", round(max(timings), 4) if timings else 0)
    print("Average uploaded size (bytes):", int(mean(sizes)) if sizes else 0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", type=int, default=100, help="Number of uploads")
    args = parser.parse_args()
    main(args.count)
