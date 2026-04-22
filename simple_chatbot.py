import requests
import re
from datetime import datetime

API_URL = "http://localhost:8000"
API_KEY = "test-api-key-2024"

# Color codes for better output (Windows compatible)
def print_colored(text, color="white"):
    colors = {
        "green": "\033[92m",
        "red": "\033[91m",
        "yellow": "\033[93m",
        "blue": "\033[94m",
        "white": "\033[0m"
    }
    print(f"{colors.get(color, colors['white'])}{text}{colors['white']}")

def get_order_details(order_id):
    """Fetch order details from API"""
    headers = {"X-API-Key": API_KEY}
    try:
        response = requests.get(f"{API_URL}/check-order/{order_id}", headers=headers)
        return response.json()
    except:
        return None

def process_query(user_input):
    # Extract order ID
    match = re.search(r'ORD-\d{5}', user_input)
    
    # Check if asking for policy
    if "policy" in user_input.lower() or "how to return" in user_input.lower():
        return show_return_policy()
    
    # Check if asking for help
    if user_input.lower() in ["help", "menu", "commands"]:
        return show_help()
    
    # Check if greeting
    if user_input.lower() in ["hi", "hello", "hey"]:
        return "Hello! 👋 How can I help with your return today? Type 'help' for options."
    
    if not match:
        return show_no_order_help()
    
    order_id = match.group(0)
    data = get_order_details(order_id)
    
    if not data or not data.get("exists"):
        return show_order_not_found(order_id)
    
    if data.get("eligible"):
        return show_return_confirmation(order_id, data)
    else:
        return show_return_rejected(order_id, data)

def show_return_policy():
    return """
╔══════════════════════════════════════════════════════════════╗
║                    📋 RETURN POLICY                          ║
╠══════════════════════════════════════════════════════════════╣
║ • Return window: 30 days from delivery (varies by category)  ║
║ • Electronics: 15 days return window                         ║
║ • Books: 7 days return window                                ║
║ • Items must be unused with original packaging               ║
║ • Refund processed in 5-7 business days                      ║
║ • Free return shipping for damaged items                     ║
╠══════════════════════════════════════════════════════════════╣
║ To check your order, type your order number (e.g., ORD-12345)║
╚══════════════════════════════════════════════════════════════╝
"""

def show_help():
    return """
╔══════════════════════════════════════════════════════════════╗
║                    🆘 HELP - Available Commands               ║
╠══════════════════════════════════════════════════════════════╣
║ • ORD-12345          - Check return eligibility              ║
║ • return policy      - View return policy                    ║
║ • help / menu        - Show this menu                        ║
║ • hi / hello         - Greeting                              ║
║ • quit / exit        - Exit chatbot                          ║
╠══════════════════════════════════════════════════════════════╣
║ Available test orders:                                       ║
║ ✅ ORD-12345 (Valid - Shirt)                                 ║
║ ✅ ORD-33333 (Valid - Headphones)                            ║
║ ✅ ORD-55555 (Valid - Coffee Maker)                          ║
║ ❌ ORD-67890 (Expired - Jeans)                               ║
║ ❌ ORD-44444 (Expired - Smart Watch)                         ║
║ ❌ ORD-88888 (Expired - Book)                                ║
╚══════════════════════════════════════════════════════════════╝
"""

def show_no_order_help():
    return """
❌ **No Order ID Found**

Please provide your order number in format: **ORD-12345**

📝 **Example:**
• "I want to return ORD-12345"
• "Check order ORD-12345"
• "ORD-12345"

Type **'help'** to see all available commands.
"""

def show_order_not_found(order_id):
    return f"""
❌ **Order Not Found**

Order #{order_id} does not exist in our system.

📌 **Please check:**
• Is the order number correct?
• Format should be: ORD-12345
• Try one of our test orders: ORD-12345, ORD-33333, ORD-55555

Type **'help'** to see all available test orders.
"""

def show_return_confirmation(order_id, data):
    product = data.get('product_name', 'Unknown')
    price = data.get('price', 0)
    days_ago = data.get('days_ago', 0)
    
    return f"""
╔══════════════════════════════════════════════════════════════╗
║              ✅ RETURN CONFIRMED                             ║
╠══════════════════════════════════════════════════════════════╣
║ Order ID:     {order_id}                                     
║ Product:      {product}                                      
║ Purchase:     {days_ago} days ago                            
║ Refund:       ${price}                                       
╠══════════════════════════════════════════════════════════════╣
║ 📧 Return label sent to your email                           ║
║ 💰 Refund in 5-7 business days                               ║
║ 📦 Drop off at any return location                           ║
╚══════════════════════════════════════════════════════════════╝
"""

def show_return_rejected(order_id, data):
    product = data.get('product_name', 'Unknown')
    reason = data.get('reason_if_ineligible', 'Not eligible')
    days_ago = data.get('days_ago', 0)
    deadline = data.get('return_deadline_days', 30)
    
    return f"""
╔══════════════════════════════════════════════════════════════╗
║              ❌ RETURN NOT ELIGIBLE                          ║
╠══════════════════════════════════════════════════════════════╣
║ Order ID:     {order_id}                                     
║ Product:      {product}                                      
║ Days since purchase: {days_ago} days                         
║ Return window: {deadline} days                               
╠══════════════════════════════════════════════════════════════╣
║ Reason: {reason}                                             
╠══════════════════════════════════════════════════════════════╣
║ 💡 Need help? Contact support@example.com                    
╚══════════════════════════════════════════════════════════════╝
"""

# Main chat loop
print("\n" + "="*60)
print("🤖 ADVANCED RETURN CHATBOT v2.0")
print("="*60)
print_colored("✨ I can help you with returns, check eligibility, and more!", "green")
print_colored("📝 Type 'help' to see all commands", "yellow")
print_colored("🚪 Type 'quit' to exit\n", "blue")

while True:
    user_input = input("\n💬 You: ").strip()
    
    if user_input.lower() in ['quit', 'exit', 'bye']:
        print_colored("\n👋 Thank you for using Return Chatbot. Goodbye!\n", "green")
        break
    
    if not user_input:
        continue
    
    response = process_query(user_input)
    print(response)