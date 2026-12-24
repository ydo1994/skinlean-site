import http.server,os
os.chdir('/home/claude/site2')
class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(s,p):
        q=super().translate_path(p); return q+'.html' if not os.path.exists(q) and os.path.exists(q+'.html') else q
    def log_message(s,*a): pass
http.server.ThreadingHTTPServer(('',8031),H).serve_forever()
