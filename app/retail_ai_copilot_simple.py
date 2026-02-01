"""
🧠 RetailSense AI Copilot - Simplified Version
STEP 6: AI-Powered Business Decision Support System
"""

import streamlit as st
import pandas as pd
import json
import numpy as np
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# Configure Streamlit page
st.set_page_config(
    page_title="RetailSense AI Copilot",
    page_icon="🧠",
    layout="wide"
)

# Custom CSS for better UI
st.markdown("""
<style>
    /* Dark Mode Global Styles */
    .stApp {
        background-color: #0F172A;
        color: #F1F5F9;
        font-family: 'Inter', sans-serif;
    }
    
    /* Header Styling */
    .main-header {
        font-size: 3.5rem;
        background: -webkit-linear-gradient(120deg, #38BDF8, #818CF8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 700;
        text-align: center;
        margin-bottom: 2rem;
        letter-spacing: -1px;
    }
    
    /* Metric Cards - Dark Glassmorphism */
    .metric-card {
        background: linear-gradient(145deg, #1E293B 0%, #0F172A 100%);
        padding: 1.5rem;
        border-radius: 16px;
        color: #F8FAFC;
        margin: 0.5rem 0;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.5);
        border: 1px solid #334155;
        transition: transform 0.2s;
    }
    .metric-card:hover {
        transform: translateY(-5px);
        border-color: #6366F1;
    }
    .metric-card h3 {
        color: #94A3B8 !important;
        font-size: 0.9rem !important;
        margin-bottom: 0.5rem !important;
    }
    .metric-card h2 {
        color: #38BDF8 !important;
        font-size: 2.2rem !important;
    }
    
    /* Chat Messages */
    .chat-message {
        padding: 1.5rem;
        border-radius: 12px;
        margin: 1rem 0;
        line-height: 1.6;
    }
    .user-message {
        background-color: #1E293B;
        border-left: 4px solid #3B82F6;
        color: #E2E8F0;
    }
    .ai-message {
        background-color: #1E1B4B;
        border-left: 4px solid #818CF8;
        color: #E2E8F0;
    }
    
    /* Streamlit Elements Override */
    .stTextInput > div > div > input {
        background-color: #1E293B;
        color: white;
        border-color: #475569;
    }
    .stButton > button {
        background-color: #334155;
        color: white;
        border: 1px solid #475569;
    }
    .stButton > button:hover {
        background-color: #475569;
        border-color: #64748B;
    }
    strong {
        color: #38BDF8;
    }
    h1, h2, h3, h4, h5, h6 {
        color: #F8FAFC !important;
    }
</style>
""", unsafe_allow_html=True)

def load_business_data():
    """Load business data with fallback to sample data"""
    try:
        # Try to load forecast data
        with open('forecast_summary.json', 'r') as f:
            forecast_data = json.load(f)
    except:
        forecast_data = {
            'growth_percentage': 8.5,
            'total_predicted_sales_7days': 24513.46,
            'average_daily_sales': 3501.92, # Added fallback
            'trend_status': '📈 MODERATE GROWTH',
            'risk_level': '🟡 MODERATE RISK'
        }
    
    try:
        # Try to load pricing data
        with open('pricing_summary.json', 'r') as f:
            pricing_data = json.load(f)
    except:
        pricing_data = {
            'total_products_analyzed': 6,
            'price_increase_opportunities': 2,
            'discount_opportunities': 3,
            'total_revenue_analyzed': 322966.749
        }
    
    return forecast_data, pricing_data

def detect_intent(question):
    """Detect user intent from question"""
    question_lower = question.lower()
    
    if any(word in question_lower for word in ['profit', 'revenue', 'money', 'income']):
        return 'profit_analysis'
    elif any(word in question_lower for word in ['price', 'pricing', 'cost']):
        return 'pricing_strategy'
    elif any(word in question_lower for word in ['forecast', 'predict', 'future', 'next']):
        return 'demand_forecast'
    elif any(word in question_lower for word in ['risk', 'danger', 'problem']):
        return 'risk_analysis'
    elif any(word in question_lower for word in ['inventory', 'stock']):
        return 'inventory_planning'
    elif any(word in question_lower for word in ['discount', 'promotion', 'sale']):
        return 'promotional_strategy'
    else:
        return 'general_insight'

def generate_ai_response(question, intent, forecast_data, pricing_data):
    """Generate AI response based on question and intent"""
    
    growth = forecast_data.get('growth_percentage', 0)
    revenue = forecast_data.get('total_predicted_sales_7days', 0)
    risk = forecast_data.get('risk_level', 'Unknown')
    price_ops = pricing_data.get('price_increase_opportunities', 0)
    discount_ops = pricing_data.get('discount_opportunities', 0)
    
    if intent == 'profit_analysis':
        if growth > 5:
            return f"""📈 **Profit Analysis - Strong Performance**

Your profits are showing excellent momentum with **{growth:+.1f}% growth**. Here's what's driving this:

**What's Happening:**
• Revenue growth is outpacing cost increases
• Strong demand across product categories
• Effective pricing strategies in place

**Key Insights:**
• 7-day revenue forecast: **${revenue:,.0f}**
• Risk level: {risk}

**Recommended Actions:**
1. **Capitalize on momentum** - Consider strategic price increases
2. **Reinvest profits** - Expand inventory for fast-moving categories
3. **Monitor sustainability** - Track daily performance

**Expected Impact:** 15-25% profit increase over next quarter."""

        else:
            return f"""📊 **Profit Analysis - Steady Growth**

Your profits are growing at **{growth:+.1f}%**. Here's the situation:

**What's Happening:**
• Moderate but consistent revenue growth
• Balanced cost management
• Stable market position

**Recommended Actions:**
1. **Optimize pricing** - Test small price increases (2-3%)
2. **Cost efficiency** - Review supplier contracts
3. **Market expansion** - Explore new customer segments

**Expected Impact:** 8-15% profit improvement over next quarter."""

    elif intent == 'pricing_strategy':
        # Extract specific recommendations
        recommendations = pricing_data.get('recommendations', [])
        
        # Build product list string
        product_list = ""
        count = 0
        for rec in recommendations:
            if "increase" in rec.get('Action_Item', '').lower() or "optimize" in rec.get('Recommendation', '').lower():
                if count >= 3: break
                product = rec.get('Product_Line', 'Unknown Product')
                action = rec.get('Action_Item', 'Optimize price')
                price_range = rec.get('Suggested_Price_Range', '')
                product_list += f"{count+1}. **{product}**: {action} ({price_range})\n"
                count += 1
        
        if not product_list:
            product_list = "• No specific product recommendations available at this time."

        return f"""💰 **Pricing Strategy Recommendations**

Based on comprehensive analysis:

**Current Situation:**
• **{price_ops} products** ready for price increases
• **{discount_ops} categories** suitable for strategic discounts
• Current growth: {growth:+.1f}%

**Specific Product Actions:**
{product_list}

**Recommended Strategy:**
• **Phase 1:** Implement price increases on the products listed above
• **Phase 2:** Launch weekend promotional campaigns
• **Phase 3:** Evaluate and scale successful strategies

**Expected Revenue Impact:** +8-15% through optimized pricing"""

    elif intent == 'demand_forecast':
        return f"""🔮 **Demand Forecast Analysis**

**7-Day Prediction:**
• **Total Revenue:** ${revenue:,.0f}
• **Growth Rate:** {growth:+.1f}% vs historical average
• **Daily Average:** ${revenue/7:,.0f}
• **Risk Level:** {risk}

**What This Means:**
{'Strong demand momentum expected - prepare for increased sales' if growth > 5 else 'Steady demand patterns - maintain current inventory levels' if growth > 0 else 'Declining demand - consider promotional activities'}

**Planning Recommendations:**
1. **Inventory:** {'Increase stock by 10-15%' if growth > 5 else 'Maintain current levels' if growth > 0 else 'Focus on promotions'}
2. **Staffing:** {'Consider additional weekend staff' if growth > 5 else 'Current staffing adequate'}
3. **Marketing:** {'Premium positioning' if growth > 5 else 'Aggressive campaigns' if growth < 0 else 'Steady promotional calendar'}

**Success Metric:** Monitor daily sales vs ${revenue/7:,.0f} target"""

    elif intent == 'risk_analysis':
        return f"""⚠️ **Business Risk Assessment**

**Current Risk Level:** {risk}

**Key Risk Factors:**
• Market volatility: {'High' if abs(growth) > 10 else 'Moderate' if abs(growth) > 5 else 'Low'}
• Revenue predictability: Forecast shows {growth:+.1f}% trend
• Competitive pressure: {'Increasing' if growth < 0 else 'Manageable'}

**Risk Mitigation Strategy:**
1. **Diversification** - Spread risk across product categories
2. **Pricing Flexibility** - Maintain {price_ops} pricing levers
3. **Cash Flow** - Monitor weekly vs ${revenue/7:,.0f} daily target

**Contingency Plans:**
• If sales drop 10%: Activate promotional campaigns
• If costs increase 5%: Implement selective price increases
• If competition intensifies: Focus on value differentiation"""

    elif intent == 'inventory_planning':
        return f"""📦 **Inventory Planning Strategy**

With **{growth:+.1f}% growth**, here's your inventory strategy:

**Recommended Approach:**
{'• Increase orders by 15-20% for top categories' if growth > 5 else '• Maintain current levels with selective increases' if growth > 0 else '• Reduce slow-moving inventory, focus on promotions'}

**Weekly Targets:**
• Monitor against ${revenue/7:,.0f} daily sales target
• Adjust orders based on weekly performance
• Maintain appropriate safety stock

**Expected Impact:**
{'High growth requires aggressive scaling' if growth > 5 else 'Balanced approach for steady growth' if growth > 0 else 'Conservative approach during decline'}"""

    elif intent == 'promotional_strategy':
        return f"""🎯 **Promotional Strategy Recommendations**

**Current Market Conditions:**
• Growth rate: {growth:+.1f}%
• {discount_ops} categories identified for promotions

**Optimal Strategy:**
1. **Weekend Flash Sales** - Target high-elasticity products (5-10% discounts)
2. **Bundle Offers** - Combine slow and fast movers
3. **Loyalty Programs** - Reward repeat customers

**Timing:**
• **High growth:** Focus on premium positioning
• **Stable growth:** Balanced promotional calendar
• **Declining:** Aggressive promotional campaigns

**Expected Impact:** 15-25% volume increase"""

    else:
        return f"""🧠 **General Business Insights**

**Current Business Health:**
• **Growth:** {growth:+.1f}% {'(Strong)' if growth > 5 else '(Steady)' if growth > 0 else '(Needs attention)'}
• **Revenue Forecast:** ${revenue:,.0f} (next 7 days)
• **Risk Level:** {risk}

**Key Opportunities:**
• **Pricing:** {price_ops} optimization opportunities
• **Promotions:** {discount_ops} strategic discount categories

**Recommended Focus:**
1. **Revenue Optimization** - Balance pricing and volume
2. **Cost Management** - Maintain healthy margins
3. **Market Intelligence** - Monitor trends and competition

**Next Steps:** Focus on highest-impact opportunities first"""

def main():
    # Initialize session state
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    
    # Load business data
    forecast_data, pricing_data = load_business_data()
    
    # Header
    st.markdown('<h1 class="main-header">🧠 RetailSense AI Copilot</h1>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; font-size: 1.2rem; color: #666;">Your Intelligent Business Decision Partner</p>', unsafe_allow_html=True)
    
    # Dashboard metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <h3>📈 Growth Rate</h3>
            <h2>{forecast_data.get('growth_percentage', 0):+.1f}%</h2>
            <p>vs Historical Average</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        # Dynamic Forecast Calculation
        forecast_days = st.number_input("Forecast Days", min_value=1, max_value=90, value=7, step=1)
        
        # Calculate revenue based on days
        avg_daily = forecast_data.get('average_daily_sales', forecast_data.get('total_predicted_sales_7days', 0) / 7)
        predicted_revenue = avg_daily * forecast_days
        
        st.markdown(f"""
        <div class="metric-card">
            <h3>💰 {forecast_days}-Day Forecast</h3>
            <h2>${predicted_revenue:,.0f}</h2>
            <p>Predicted Revenue</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <h3>🎯 Price Opportunities</h3>
            <h2>{pricing_data.get('price_increase_opportunities', 0)}</h2>
            <p>Products Ready for Increases</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div class="metric-card">
            <h3>⚠️ Risk Level</h3>
            <h2>{forecast_data.get('risk_level', 'Unknown')}</h2>
            <p>Current Assessment</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Main chat interface
    st.markdown("---")
    st.markdown("## 💬 Ask Your Business Questions")
    
    # Sample questions
    st.markdown("### 💡 Try These Sample Questions:")
    
    sample_questions = [
        "Why are my profits increasing?",
        "Should I increase prices on my products?",
        "What's the sales forecast for next week?",
        "Which products are risky investments?",
        "When should I run promotional campaigns?",
        "How much inventory should I order?"
    ]
    
    cols = st.columns(2)
    selected_question = None
    
    for i, question in enumerate(sample_questions):
        col = cols[i % 2]
        if col.button(f"💬 {question}", key=f"sample_{i}"):
            selected_question = question
    
    # Chat input
    user_question = st.chat_input("Ask me anything about your business...")
    
    # Handle question (either from input or button)
    if selected_question:
        user_question = selected_question
    
    # Process user question
    if user_question:
        # Add user message to chat history
        st.session_state.chat_history.append({"role": "user", "content": user_question})
        
        # Detect intent and generate response
        intent = detect_intent(user_question)
        ai_response = generate_ai_response(user_question, intent, forecast_data, pricing_data)
        
        # Add AI response to chat history
        st.session_state.chat_history.append({"role": "assistant", "content": ai_response})
    
    # Display chat history
    for message in st.session_state.chat_history:
        if message["role"] == "user":
            st.markdown(f"""
            <div class="chat-message user-message">
                <strong>👤 You:</strong> {message["content"]}
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="chat-message ai-message">
                <strong>🤖 AI Copilot:</strong><br>{message["content"]}
            </div>
            """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.markdown("## 🎯 RetailSense AI Features")
        
        st.markdown("""
        ### ✅ What I Can Help With:
        - 📊 **Sales Analysis** - Performance trends
        - 💰 **Pricing Strategy** - Optimize prices
        - 🔮 **Demand Forecasting** - Predict sales
        - ⚠️ **Risk Assessment** - Identify risks
        - 📦 **Inventory Planning** - Stock levels
        - 🎯 **Promotional Strategy** - Campaigns
        """)
        
        st.markdown("---")
        
        st.markdown("### 📈 Current Status")
        st.info(f"""
        **Growth:** {forecast_data.get('growth_percentage', 0):+.1f}%
        
        **Forecast:** ${forecast_data.get('total_predicted_sales_7days', 0):,.0f}
        
        **Risk:** {forecast_data.get('risk_level', 'Unknown')}
        """)
        
        if st.button("🔄 Clear Chat"):
            st.session_state.chat_history = []
            st.rerun()

if __name__ == "__main__":
    main()