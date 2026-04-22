#!/usr/bin/env python3
"""
Return Management Chatbot - Main Entry Point
Complete LangGraph-based chatbot for processing return requests
"""

import asyncio
import sys
from chatbot.graph import process_message
from colorama import init, Fore, Style

# Initialize colorama for colored output
init(autoreset=True)

def print_banner():
    """Print chatbot banner"""
    banner = f"""
{Fore.CYAN}{'='*60}
{Fore.GREEN}🤖 RETURN MANAGEMENT CHATBOT {Fore.YELLOW}v1.0
{Fore.CYAN}{'='*60}
{Fore.WHITE}I can help you with:
  • Processing returns (provide order ID)
  • Checking return eligibility
  • Return policy information

{Fore.YELLOW}Example queries:
  • "I want to return order ORD-12345"
  • "Is my order ORD-67890 eligible for return?"
  • "What's your return policy?"
  • "Return my shirt" (I'll ask for order ID)

{Fore.CYAN}{'='*60}
{Fore.WHITE}Type 'quit', 'exit', or 'bye' to end the conversation
{Fore.CYAN}{'='*60}
    """
    print(banner)

async def main():
    """Main chat loop"""
    print_banner()
    
    while True:
        try:
            # Get user input
            user_input = input(f"\n{Fore.GREEN}You: {Style.RESET_ALL}")
            
            # Check for exit commands
            if user_input.lower() in ['quit', 'exit', 'bye', 'q']:
                print(f"\n{Fore.YELLOW}Bot: Thank you for using our service. Goodbye!{Style.RESET_ALL}")
                break
            
            # Skip empty input
            if not user_input.strip():
                continue
            
            # Process the message
            print(f"\n{Fore.BLUE}Bot: {Style.RESET_ALL}", end="")
            response = await process_message(user_input)
            print(response)
            
        except KeyboardInterrupt:
            print(f"\n\n{Fore.YELLOW}Bot: Goodbye!{Style.RESET_ALL}")
            break
        except Exception as e:
            print(f"{Fore.RED}Error: {str(e)}{Style.RESET_ALL}")
            print("Please try again or contact support.")

def run_cli():
    """Run the chatbot in CLI mode"""
    asyncio.run(main())

def run_test_mode():
    """Run test suite"""
    print("Running test mode...")
    asyncio.run(run_tests())

async def run_tests():
    """Test the chatbot with various queries"""
    test_queries = [
        "I want to return my shirt",
        "Return order ORD-12345",
        "Can I return order ORD-67890?",
        "Return order ORD-99999",
        "What's your return policy?",
        "Is ORD-12345 eligible for return?",
        "Hello, how are you?",
        "Return order ORD-11111",
        "Return order ORD-22222"
    ]
    
    print(f"\n{Fore.CYAN}{'='*60}")
    print(f"{Fore.YELLOW}RUNNING TEST SUITE")
    print(f"{Fore.CYAN}{'='*60}\n")
    
    for i, query in enumerate(test_queries, 1):
        print(f"{Fore.GREEN}Test {i}/{len(test_queries)}")
        print(f"{Fore.WHITE}Query: {query}")
        print(f"{Fore.BLUE}Response:", end=" ")
        
        response = await process_message(query)
        print(f"{Fore.WHITE}{response[:200]}..." if len(response) > 200 else response)
        print(f"{Fore.CYAN}{'-'*60}\n")
        
        await asyncio.sleep(1)  # Rate limiting for demo

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        run_test_mode()
    else:
        run_cli()