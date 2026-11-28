#!/usr/bin/env python3
"""Serve this Project 29 website locally, including MP4 byte-range requests."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import os
import re
import webbrowser
import threading

os.chdir(Path(__file__).resolve().parent)
class MediaHandler(SimpleHTTPRequestHandler):
    def send_head(self):
        self._byte_range = None
        path = self.translate_path(self.path)
        if self.path.split('?',1)[0].lower().endswith('.mp4') and os.path.isfile(path):
            size = os.path.getsize(path)
            match = re.fullmatch(r'bytes=(\d+)-(\d*)',self.headers.get('Range','').strip())
            if match:
                start = int(match.group(1))
                end = min(int(match.group(2)) if match.group(2) else size-1, size-1)
                if start>=size or end<start:
                    self.send_response(416)
                    self.send_header('Content-Range',f'bytes */{size}')
                    self.end_headers()
                    return None
                f = open(path,'rb')
                f.seek(start)
                self._byte_range = end-start+1
                self.send_response(206)
                self.send_header('Content-type','video/mp4')
                self.send_header('Accept-Ranges','bytes')
                self.send_header('Content-Range',f'bytes {start}-{end}/{size}')
                self.send_header('Content-Length',str(self._byte_range))
                self.end_headers()
                return f
        return super().send_head()
    def copyfile(self,source,outputfile):
        if self._byte_range is None:
            return super().copyfile(source,outputfile)
        remain = self._byte_range
        while remain:
            data=source.read(min(65536,remain))
            if not data: break
            try: outputfile.write(data)
            except (BrokenPipeError,ConnectionResetError): break
            remain -= len(data)
    def end_headers(self):
        if not hasattr(self,'_byte_range') or self._byte_range is None:
            self.send_header('Accept-Ranges','bytes')
        super().end_headers()

if __name__=='__main__':
    port=8000
    try: server=ThreadingHTTPServer(('127.0.0.1',port),MediaHandler)
    except OSError:
        port=8001
        server=ThreadingHTTPServer(('127.0.0.1',port),MediaHandler)
    url=f'http://localhost:{port}/index.html'
    print(f'Project 29 ready: {url}', flush=True)
    threading.Timer(1.0,lambda:webbrowser.open(url)).start()
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()
