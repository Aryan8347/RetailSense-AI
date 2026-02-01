"""
🚀 RetailSense AI Copilot Launcher
Quick launcher for the AI Copilot demo
"""

import subprocess
import sys
import os

def install_requirements():
    """Install required packages if not available"""
    required_packages = [
        'streamlit',
        'plotly',
        'pandas',
        'numpy'
    ]
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            print(f"📦 Installing {package}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])

def main():
    print("🧠 RetailSense AI Copilot Launcher")
    print("=" * 40)
    
    # Install requirements
    print("📦 Checking dependencies...")
    install_requirements()
    
    # Check if data files exist
    data_files = [
        'mnt/data/SuperMarket Analysis.csv',
        'forecast_summary.json',
        'pricing_summary.json'
    ]
    
    missing_files = []
    for file in data_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print("⚠️ Some data files are missing:")
        for file in missing_files:
            print(f"   - {file}")
        print("\n💡 The copilot will use sample data for missing files.")
        print("   Run the previous notebooks to generate complete data.")
    
    print("\n🚀 Launching RetailSense AI Copilot...")
    print("📱 The app will open in your browser automatically.")
    print("🔗 If it doesn't open, go to: http://localhost:8501")
    print("\n💡 To stop the app, press Ctrl+C in this terminal.")
    print("=" * 40)
    
    # Launch Streamlit app
    try:
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "retail_ai_copilot_simple.py",
            "--server.port", "8501",
            "--server.headless", "false",
            "--browser.gatherUsageStats", "false"
        ])
    except KeyboardInterrupt:
        print("\n👋 RetailSense AI Copilot stopped. Thanks for using it!")
    except Exception as e:
        print(f"❌ Error launching copilot: {e}")
        print("💡 Try running manually: streamlit run retail_ai_copilot.py")

if __name__ == "__main__":
    main()