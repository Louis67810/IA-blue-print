"""Ouvre le navigateur du kit web (toutes les pièces, illustrations, sections, couleurs, ombres, icônes, comparées à Figma).

    python navigateur.py          # serveur local sur http://localhost:8765, ouvre la page
"""
import functools, http.server, os, threading, webbrowser

RACINE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))  # ~/.claude/skills
PORT = int(os.environ.get('PORT', 8765))
URL = f'http://localhost:{PORT}/illustrateur/web/navigateur.html'

class SansCache(http.server.SimpleHTTPRequestHandler):
    # le kit est reconstruit souvent : toujours servir la dernière version (pas de vieille pièce en cache)
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()

if __name__ == '__main__':
    gestion = functools.partial(SansCache, directory=RACINE)
    serveur = http.server.ThreadingHTTPServer(('127.0.0.1', PORT), gestion)
    print('Navigateur du kit :', URL, '(Ctrl+C pour arrêter)')
    if not os.environ.get('SANS_OUVRIR'):
        threading.Timer(0.5, webbrowser.open, [URL]).start()
    serveur.serve_forever()
