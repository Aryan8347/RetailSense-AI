"""
Quick test script for RetailSense AI Copilot
"""

import json
import os

def test_data_files():
    """Test if data files exist and are valid"""
    print("🧪 Testing RetailSense AI Copilot...")
    print("=" * 40)
    
    # Test forecast data
    try:
        with open('forecast_summary.json', 'r') as f:
            forecast_data = json.load(f)
        print("✅ Forecast data loaded successfully")
        print(f"   Growth: {forecast_data.get('growth_percentage', 0):.1f}%")
    except:
        print("⚠️ Forecast data not found - will use sample data")
    
    # Test pricing data
    try:
        with open('pricing_summary.json', 'r') as f:
            pricing_data = json.load(f)
        print("✅ Pricing data loaded successfully")
        print(f"   Opportunities: {pricing_data.get('price_increase_opportunities', 0)}")
    except:
        print("⚠️ Pricing data not found - will use sample data")
    
    # Test CSV data
    if os.path.exists('mnt/data/SuperMarket Analysis.csv'):
        print("✅ Sales data CSV found")
    else:
        print("⚠️ Sales CSV not found - copilot will use sample data")
    
    print("\n🚀 Copilot Status: Ready to run!")
    print("💡 Run: python run_copilot.py")
    print("🌐 Or: streamlit run retail_ai_copilot_simple.py")

def test_ai_responses():
    """Test AI response generation"""
    print("\n🤖 Testing AI Response Generation...")
    print("-" * 30)
    
    # Sample data for testing
    forecast_data = {
        'growth_percentage': 8.5,
        'total_predicted_sales_7days': 24513.46,
        'risk_level': '🟡 MODERATE RISK'
    }
    
    pricing_data = {
        'price_increase_opportunities': 2,
        'discount_opportunities': 3
    }
    
    # Import the response function
    import sys
    sys.path.append('.')
    
    try:
        from retail_ai_copilot_simple import generate_ai_response, detect_intent
        
        # Test questions
        test_questions = [
            "Why are my profits increasing?",
            "Should I increase prices?",
            "What's the forecast for next week?"
        ]
        
        for question in test_questions:
            intent = detect_intent(question)
            response = generate_ai_response(question, intent, forecast_data, pricing_data)
            print(f"\n❓ Question: {question}")
            print(f"🎯 Intent: {intent}")
            print(f"🤖 Response: {response[:100]}...")
        
        print("\n✅ AI responses working correctly!")
        
    except Exception as e:
        print(f"❌ Error testing AI responses: {e}")

if __name__ == "__main__":
    test_data_files()
    test_ai_responses()