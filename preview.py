"""Local preview using the production renderer."""
from http.server import SimpleHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import urlparse, parse_qs
import json
import base64
import design_assets as assets
import clock
import project_config

def review_image(project, legacy=None):
    """Render and serve one temporary image for review before generation."""
    import tempfile
    import threading
    import webbrowser

    locale = project["languages"]["locales"][0]
    time = "12:00"
    with tempfile.TemporaryDirectory(prefix="literary-clock-review-") as temporary:
        image = Path(temporary) / "sample.png"
        clock.render([clock.make_job(locale, time, image, project, legacy)])
        class ImageHandler(SimpleHTTPRequestHandler):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, directory=temporary, **kwargs)

            def log_message(self, *_args):
                pass

        server = HTTPServer(("127.0.0.1", 0), ImageHandler)
        worker = threading.Thread(target=server.serve_forever, daemon=True)
        worker.start()
        url = f"http://127.0.0.1:{server.server_port}/sample.png"
        print()
        print(clock.terminal_style("╭─ Image review ─────────────────╮", "1;35"))
        print(clock.terminal_style("│ Preview: ", "1") + clock.terminal_style(url, "36;4"))
        print(clock.terminal_style("│ File:    ", "2") + str(image))
        try:
            try:
                opened = webbrowser.open(url)
            except OSError:
                opened = False
            if not opened:
                print(clock.terminal_style("│ Browser did not open; use the preview link or open the image file.", "33"))
            print(clock.terminal_style("╰────────────────────────────────╯", "35"))
            answer = input(clock.terminal_style("Continue with generation? [Y/n] ", "1;32")).strip().lower()
            if answer in {"n", "no"}:
                print(clock.terminal_style("Generation cancelled; temporary sample removed.", "33"))
                return False
            return True
        except (KeyboardInterrupt, EOFError):
            print("Generation cancelled; temporary sample removed.")
            return False
        finally:
            server.server_close()
            worker.join(timeout=1)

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

    def do_POST(self):
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 14 * 1024 * 1024:
                raise ValueError("El archivo es demasiado grande (máximo 10 MB).")
            data = json.loads(self.rfile.read(size))
            if self.path == "/asset":
                raw = base64.b64decode(data["data"], validate=True)
                if len(raw) > 10 * 1024 * 1024:
                    raise ValueError("El archivo supera 10 MB.")
                result = {"id": assets.save_asset(raw, data["kind"])}
            elif self.path == "/font-check":
                design = project_config.normalize_design({"custom_font": data["font"]})
                locales = data["locales"]
                if not isinstance(locales, list) or any(l not in clock.LOCALES for l in locales):
                    raise ValueError("Idiomas inválidos.")
                result = {"missing": [l for l in locales if clock.font_missing(
                    design["custom_font"], l, bool(data.get("unsafe")), str(data.get("header", ""))[:120])]}
            else:
                self.send_error(404)
                return
            self.send_data(json.dumps(result).encode(), "application/json")
        except (ValueError, OSError, KeyError, TypeError) as exc:
            self.send_error(400, str(exc))

    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/":
            self.path = "/preview.html"
            return super().do_GET()
        if url.path == "/config":
            return self.send_data(json.dumps({"project": self.project, "locales": clock.LOCALES, "googleFonts": assets.GOOGLE_PRESETS},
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
                dependencies = [clock.ROOT / "src/render_pillow.py", clock.ROOT / "clock.py",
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
