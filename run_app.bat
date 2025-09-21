@echo off
echo Starting Quantum State Control with RL Web App...
echo.
echo The app will open in your default web browser.
echo If it doesn't open automatically, go to: http://localhost:8501
echo.
echo Press Ctrl+C to stop the app when you're done.
echo.

python -m streamlit run simple_app.py --server.headless true

pause
