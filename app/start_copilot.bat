@echo off
echo 🧠 RetailSense AI Copilot Launcher
echo ================================
echo.
echo 📦 Installing dependencies...
pip install streamlit plotly pandas numpy
echo.
echo 🚀 Starting RetailSense AI Copilot...
echo 📱 Opening in browser at http://localhost:8501
echo.
echo 💡 To stop the app, press Ctrl+C
echo ================================
streamlit run retail_ai_copilot_simple.py --server.port 8501
pause