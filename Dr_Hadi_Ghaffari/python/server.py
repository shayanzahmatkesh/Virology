#!/usr/bin/env python3
"""
Medical Virology Portal — Python Local Backend & Export API Server
==================================================================
Serves the static portal + interactive mindmap pages and exposes REST API
endpoints for on-demand PNG / PDF / Word (A4 Landscape) mindmap downloads.

Uses Python standard library `http.server` (zero extra web-framework install
required) so students can run it immediately with:

    python python/server.py
"""

from __future__ import annotations

import json
import mimetypes
import sys
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

PROJECT_ROOT = Path(__file__).resolve().parent.parent
EXPORT_ROOT = PROJECT_ROOT / "exports" / "mindmaps"

# Ensure local python/ package imports work regardless of CWD
if str(PROJECT_ROOT / "python") not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT / "python"))

from generate_mindmaps import export_sessions, load_mindmap_data  # noqa: E402

MIME_MAP = {
    "png": "image/png",
    "pdf": "application/pdf",
    "docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
}


class VirologyPortalHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(PROJECT_ROOT), **kwargs)

    def _send_json(self, payload: dict, status: int = 200) -> None:
        raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path

        if path == "/api/health":
            self._send_json({"status": "ok", "service": "medical-virology-portal"})
            return

        if path == "/api/complete-pdf":
            pdf_file = PROJECT_ROOT / "exports" / "virology_complete_guide_fa.pdf"
            if not pdf_file.exists():
                self._send_json({"error": "Complete PDF not built yet. Run python python/generate_complete_pdf.py"}, status=404)
                return
            raw = pdf_file.read_bytes()
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "application/pdf")
            self.send_header("Content-Disposition", 'attachment; filename="virology_complete_guide_fa.pdf"')
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)
            return

        if path == "/api/modules":
            maps = load_mindmap_data()
            items = [
                {
                    "id": k,
                    "fileKey": v.get("fileKey", k),
                    "order": v.get("order", 0),
                    "titleFa": v.get("titleFa", ""),
                    "titleEn": v.get("titleEn", ""),
                    "branches": len(v.get("branches", [])),
                }
                for k, v in sorted(maps.items(), key=lambda kv: kv[1].get("order", 0))
            ]
            self._send_json({"count": len(items), "modules": items})
            return

        if path.startswith("/api/mindmap/"):
            mod_id = path.split("/api/mindmap/", 1)[1].strip("/")
            qs = parse_qs(parsed.query)
            fmt = (qs.get("format", ["pdf"])[0] or "pdf").lower()
            lang = (qs.get("lang", ["fa"])[0] or "fa").lower()
            if fmt not in MIME_MAP:
                self._send_json({"error": f"Unsupported format: {fmt}"}, status=400)
                return

            maps = load_mindmap_data()
            if mod_id not in maps:
                self._send_json({"error": f"Unknown module: {mod_id}"}, status=404)
                return

            file_key = maps[mod_id].get("fileKey", mod_id)
            target_file = EXPORT_ROOT / file_key / f"{file_key}_mindmap.{fmt}"
            if not target_file.exists() or lang == "en":
                try:
                    export_sessions([mod_id], lang="en" if lang == "en" else "fa")
                except Exception as exc:
                    if not target_file.exists():
                        self._send_json({"error": str(exc)}, status=500)
                        return

            raw = target_file.read_bytes()
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", MIME_MAP[fmt])
            self.send_header("Content-Disposition", f'attachment; filename="{target_file.name}"')
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)
            return

        super().do_GET()


def main(port: int = 8000) -> None:
    mimetypes.add_type("image/svg+xml", ".svg")
    server = ThreadingHTTPServer(("127.0.0.1", port), VirologyPortalHandler)
    print(f"Medical Virology Portal running at http://127.0.0.1:{port}")
    print(f"Mindmaps viewer: http://127.0.0.1:{port}/mindmap.html?mod=mod1")
    print("Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
        server.server_close()


if __name__ == "__main__":
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    main(port=p)
