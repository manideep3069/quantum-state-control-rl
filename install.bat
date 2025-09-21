@echo off
echo Installing Quantum State Control with RL dependencies...
echo.

echo Installing core packages...
pip install numpy==1.24.3
pip install torch==2.0.1
pip install tensorflow==2.13.0
pip install qiskit==0.44.0
pip install qiskit-aer==0.12.2
pip install gym==0.29.1
pip install stable-baselines3==2.0.0
pip install streamlit==1.28.1
pip install plotly==5.17.0
pip install matplotlib==3.7.2
pip install scipy==1.11.1
pip install pandas==2.0.3
pip install tqdm==4.65.0

echo.
echo Installation completed!
echo.
echo To run the demo:
echo   python demo.py
echo.
echo To run the web app:
echo   streamlit run app.py
echo.
pause
