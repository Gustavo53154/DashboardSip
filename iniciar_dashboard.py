#!/usr/bin/env python3
"""
Inicia el dashboard en un servidor local.
Uso: python iniciar_dashboard.py
"""
import webbrowser
import http.server
import socketserver
import threading
import os
import sys

PORT = 8765
URL = f"http://localhost:{PORT}/dashboard_sip.html"

def abrir_navegador():
    webbrowser.open(URL)

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    print("=" * 50)
    print("  Dashboard Participacion SIP")
    print("  Iniciando servidor local...")
    print("=" * 50)
    print()
    print(f"  Abriendo {URL}")
    print()
    print("  Para detener: Ctrl+C")
    print("=" * 50)
    print()
    threading.Timer(1.5, abrir_navegador).start()
    handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("", PORT), handler) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nDetenido.")
