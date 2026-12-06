"""Read-only loopback preview; raw legacy expansions are never served."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import argparse
from urllib.parse import unquote, urlsplit

ROOT=Path(__file__).resolve().parents[1]


class Preview(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,directory=str(ROOT),**kwargs)

    def send_head(self):
        relative=Path(unquote(urlsplit(self.path).path).lstrip('/'))
        target=(ROOT/relative).resolve()
        forbidden={'private-evidence','.venv','.runtime','__pycache__','.git'}
        if not target.is_relative_to(ROOT) or forbidden.intersection(relative.parts) or any(p.startswith('._') for p in relative.parts):
            self.send_error(404);return None
        return super().send_head()

    def list_directory(self,path):
        self.send_error(404,'Choose a documented file; directory listing is disabled')
        return None


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--port',type=int,default=8771)
    args=parser.parse_args()
    print(f'Open http://127.0.0.1:{args.port}/site/manuals_en.html',flush=True)
    ThreadingHTTPServer(('127.0.0.1',args.port),Preview).serve_forever()
