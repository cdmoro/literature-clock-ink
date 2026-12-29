"""Local preview using the production renderer."""
from http.server import SimpleHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import urlparse, parse_qs
import json
import clock
import project_config

class Handler(SimpleHTTPRequestHandler):
    project = None
    legacy = None

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(clock.ROOT), **kwargs)

    def send_data(self, data, content_type):
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/":
            self.path = "/preview.html"
            return super().do_GET()
        if url.path == "/config":
            return self.send_data(json.dumps({"project": self.project, "locales": clock.LOCALES},
                                             ensure_ascii=False).encode(), "application/json")
        if url.path == "/frame":
            args = parse_qs(url.query)
            try:
                locale = args.get("locale", [""])[0]
                time = args.get("time", [""])[0]
                raw = json.loads(args.get("project", [json.dumps(self.project)])[0])
                project = project_config.normalize(raw, clock.LOCALES)
                if locale not in project["languages"]["locales"]:
                    raise ValueError("Idioma fuera de la selección")
                clock.quote_at(locale, time, project["include_unsafe"])
                cache = clock.CACHE / "preview" / clock.identity(project, self.legacy) / locale
                cache.mkdir(parents=True, exist_ok=True)
                path = cache / (time.replace(":", "") + ".png")
                dependencies = [clock.ROOT / "src/render.swift", clock.ROOT / "clock.py",
                                clock.ROOT / "quotes" / f"quotes.{locale}.csv", clock.ROOT / "project_config.py"]
                if not path.exists() or path.stat().st_mtime < max(p.stat().st_mtime for p in dependencies):
                    clock.render([clock.make_job(locale, time, path, project, self.legacy)])
                return self.send_data(path.read_bytes(), "image/png")
            except (ValueError, OSError, KeyError, TypeError) as exc:
                return self.send_error(400, str(exc))
        return super().do_GET()

def serve(port, project, legacy=None):
    Handler.project = project
    Handler.legacy = legacy
    print(f"Vista previa en http://127.0.0.1:{port} (Ctrl+C para cerrar)", flush=True)
    HTTPServer(("127.0.0.1", port), Handler).serve_forever()
