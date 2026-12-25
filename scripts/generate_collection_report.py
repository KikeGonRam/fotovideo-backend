import json
import time
from pathlib import Path

from fastapi.testclient import TestClient

from app.main import app


def run_collection():
    base = Path(__file__).resolve().parents[1]
    assets = base / "test_assets"
    img = assets / "sample.png"
    report = {"name": "Postman Collection (replay)", "items": []}

    with TestClient(app) as client:
        # Upload
        with open(img, "rb") as f:
            files = {"file": (img.name, f, "image/png")}
            t0 = time.time()
            r = client.post("/api/v1/media/upload", files=files)
            dt = time.time() - t0
        item = {"name": "Upload Media", "status_code": r.status_code, "time": dt}
        try:
            item["json"] = r.json()
        except Exception:
            item["text"] = r.text
        report["items"].append(item)

        # List
        t0 = time.time()
        r = client.get("/api/v1/media")
        dt = time.time() - t0
        item = {"name": "List Media", "status_code": r.status_code, "time": dt}
        try:
            item["json"] = r.json()
        except Exception:
            item["text"] = r.text
        report["items"].append(item)

        # Delete (use id from upload if present)
        last_id = report["items"][0].get("json", {}).get("id")
        if last_id:
            t0 = time.time()
            r = client.delete(f"/api/v1/media/{last_id}")
            dt = time.time() - t0
            item = {"name": "Delete Media", "status_code": r.status_code, "time": dt}
            try:
                item["json"] = r.json()
            except Exception:
                item["text"] = r.text
            report["items"].append(item)

    return report


def render_html(report: dict) -> str:
    lines = [
        "<html><head>",
        '<meta charset="utf-8"><title>Collection Report</title></head><body>',
    ]
    lines.append(f"<h1>{report.get('name')}</h1>")
    lines.append("<table border=1 cellpadding=6 cellspacing=0>")
    lines.append("<tr><th>Request</th>")
    lines.append("<th>Status</th><th>Time (s)</th>")
    lines.append("<th>Details</th></tr>")
    for it in report.get("items", []):
        details = ""
        if "json" in it:
            details = json.dumps(it["json"])[:1000]
        else:
            details = (it.get("text") or "")[:1000]
        name_td = f"<tr><td>{it['name']}</td>"
        status_td = f"<td>{it['status_code']}</td>"
        time_td = f"<td>{it['time']:.4f}</td>"
        details_td = f"<td><pre>{details}</pre></td>"
        row = "".join([name_td, status_td, time_td, details_td, "</tr>"])
        lines.append(row)
    lines.append("</table></body></html>")
    return "\n".join(lines)


if __name__ == "__main__":
    rep = run_collection()
    out = render_html(rep)
    p = Path(__file__).resolve().parents[1] / "tests" / "postman" / "informes" / "newman-basico.html"
    p.write_text(out, encoding="utf-8")
    print("Wrote report to", p)
