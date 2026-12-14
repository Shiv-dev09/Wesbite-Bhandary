import http.server, os, sys
root = sys.argv[1]
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=root,**k)
    def send_head(s):
        path=s.translate_path(s.path)
        if not os.path.exists(path) and os.path.exists(path+'.html'): s.path=s.path.split('?')[0]+'.html'
        elif not os.path.exists(path):
            s.send_response(404); s.send_header('Content-Type','text/html'); b=open(os.path.join(root,'404.html'),'rb').read()
            s.send_header('Content-Length',str(len(b))); s.end_headers(); s.wfile.write(b); return None
        return super().send_head()
http.server.ThreadingHTTPServer(('127.0.0.1',int(sys.argv[2])),H).serve_forever()
