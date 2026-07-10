@echo off
echo ============================================
echo  Dashboard Participacion SIP
echo  Iniciando servidor local...
echo ============================================
echo.
echo  Abriendo http://localhost:8765/dashboard_sip.html en el navegador...
echo.
echo  Para detener el servidor: Ctrl+C en esta ventana
echo ============================================
echo.

start "" "http://localhost:8765/dashboard_sip.html"

python -m http.server 8765
