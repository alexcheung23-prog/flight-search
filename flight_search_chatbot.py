#!/usr/bin/env python3
"""
Flight Deal Chatbot
A conversational interface for finding cheap airline tickets.
"""

import json
import re
from datetime import datetime

# Flight deals database
FLIGHT_DEALS = [
    {"from": "NYC", "to": "LA", "price": 89, "airline": "Spirit Airlines", "note": "Base fare, taxes extra"},
    {"from": "NYC", "to": "Miami", "price": 59, "airline": "Spirit Airlines", "note": "Flash sale"},
    {"from": "LA", "to": "Las Vegas", "price": 39, "airline": "Southwest", "note": "One-way"},
    {"from": "NYC", "to": "London", "price": 299, "airline": "Norse Atlantic", "note": "Round-trip"},
    {"from": "LA", "to": "Tokyo", "price": 399, "airline": "AirAsia X", "note": "Sale fare"},
    {"from": "Miami", "to": "Cancun", "price": 129, "airline": "Volaris", "note": "International"},
    {"from": "Chicago", "to": "Denver", "price": 69, "airline": "United", "note": "Basic Economy"},
    {"from": "SF", "to": "Singapore", "price": 449, "airline": "Scoot", "note": "Long-haul deal"},
    {"from": "Boston", "to": "DC", "price": 49, "airline": "JetBlue", "note": "Blue Basic"},
    {"from": "NYC", "to": "Paris", "price": 299, "airline": "French Bee", "note": "Premium deal"},
    {"from": "NYC", "to": "Dublin", "price": 199, "airline": "Aer Lingus", "note": "Transatlantic"},
    {"from": "LA", "to": "Seoul", "price": 379, "airline": "Korean Air", "note": "Sale available"},
    {"from": "SF", "to": "Bali", "price": 529, "airline": "Garuda Indonesia", "note": "Via Jakarta"},
    {"from": "Miami", "to": "Bogota", "price": 149, "airline": "Avianca", "note": "South America"},
    {"from": "Denver", "to": "Phoenix", "price": 49, "airline": "Southwest", "note": "Quick hop"},
]

TIPS = [
    "Book 2-3 months ahead for domestic flights, 3-6 months for international.",
    "Tuesday and Wednesday are typically the cheapest days to fly.",
    "Use Google Flights price alerts to track routes and get notified of price drops.",
    "Check nearby airports - Oakland, Burbank, or Newark often have cheaper fares.",
    "Clear your cookies or use incognito mode to avoid dynamic pricing.",
    "Consider budget airlines but factor in extra fees for bags and seat selection.",
    "Mix airlines using credit cards that cover multiple alliances.",
    "Error fares sometimes appear - check Secret Flying for mistake prices.",
]


def find_flights(origin=None, destination=None, max_price=None):
    """Find flights matching criteria."""
    results = FLIGHT_DEALS
    
    if origin:
        origin = origin.upper()
        results = [f for f in results if origin in f['from'] or origin in f['to']]
    
    if destination:
        destination = destination.upper()
        results = [f for f in results if destination in f['from'] or destination in f['to']]
    
    if max_price:
        results = [f for f in results if f['price'] <= max_price]
    
    return results


def parse_message(message):
    """Parse user message and extract intent."""
    message = message.lower()
    
    # Check for specific intents
    if any(word in message for word in ['cheap', 'deal', 'low price', 'budget']):
        return 'cheap_flights'
    if any(word in message for word in ['find', 'search', 'look', 'show']):
        return 'search'
    if any(word in message for word in ['tip', 'advice', 'suggest', 'recommend']):
        return 'tips'
    if any(word in message for word in ['hello', 'hi', 'hey', 'help']):
        return 'greeting'
    if any(word in message for word in ['thanks', 'thank']):
        return 'thanks'
    
    return 'general'


def format_flight(flight):
    """Format a flight for display."""
    return f"✈️ **{flight['from']} → {flight['to']}** — ${flight['price']}\n   {flight['airline']} ({flight['note']})"


def chatbot_response(message):
    """Generate a response to user message."""
    message_lower = message.lower()
    
    # Extract cities mentioned
    cities = re.findall(r'\b([a-z]{4,})\b', message_lower)
    origin = None
    destination = None
    max_price = None
    
    # Look for price mentions
    price_match = re.search(r'\$?(\d+)', message)
    if price_match:
        max_price = int(price_match.group(1))
    
    # Simple city detection
    city_keywords = ['new york', 'nyc', 'los angeles', 'la', 'london', 'paris', 'tokyo', 
                     'miami', 'chicago', 'denver', 'boston', 'dc', 'vegas', 'las vegas',
                     'cancun', 'singapore', 'dublin', 'seoul', 'bali', 'bogota', 'phoenix']
    
    found_cities = [c for c in cities if c in ['york', 'los', 'angeles', 'angeles'] or 
                    any(c in kw for kw in city_keywords)]
    
    if len(found_cities) >= 1:
        origin = found_cities[0]
    if len(found_cities) >= 2:
        destination = found_cities[1]
    
    intent = parse_message(message)
    
    # Handle different intents
    if intent == 'greeting':
        return """👋 Hello! I'm your flight deal assistant!

I can help you find cheap flights. Try asking me things like:
• "Find flights from NYC to London"
• "What's the cheapest flight under $200?"
• "Show me some flight deals"
• "Any tips for finding cheap flights?"

What are you looking for?"""
    
    elif intent == 'cheap_flights' or intent == 'search':
        flights = find_flights(origin, destination, max_price)
        
        if flights:
            header = "🔥 **Best Flight Deals Found:**\n\n"
            flights_text = "\n\n".join([format_flight(f) for f in flights[:5]])
            footer = "\n\n💡 *Prices are base fares and may vary. Check airline sites for total cost.*"
            return header + flights_text + footer
        else:
            return f"""😕 I couldn't find flights matching "{message}".

Try a broader search or check these popular routes:
• NYC → LA, Miami, London
• LA → Vegas, Tokyo
• Miami → Cancun

Just say "show me deals" to see all available flights!"""
    
    elif intent == 'tips':
        tips_text = "\n\n".join([f"{i+1}. {tip}" for i, tip in enumerate(TIPS[:5])])
        return f"""💡 **Flight Booking Tips:**

{tips_text}

Want me to search for specific flights?"""
    
    elif intent == 'thanks':
        return "You're welcome! ✈️ Happy travels! Let me know if you need help finding flights."
    
    else:
        # General query - show all deals
        flights = find_flights(origin, destination, max_price)
        if flights:
            return "Here's what I found:\n\n" + "\n\n".join([format_flight(f) for f in flights[:5]])
        return """I can help you find cheap flights! Just tell me:
• Where you want to fly from/to
• Your budget (e.g., under $200)
• Or just say "show me deals" to see all available flights!"""


def run_chatbot():
    """Run the interactive chatbot."""
    print("=" * 50)
    print("✈️ FLIGHT DEAL CHATBOT")
    print("=" * 50)
    print()
    print("Hello! I'm your flight deal assistant.")
    print("Type 'quit' to exit, 'tips' for booking advice.")
    print()
    print("-" * 50)
    
    while True:
        try:
            user_input = input("\n👤 You: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("\n✈️ Safe travels! Come back when you need flight deals.")
                break
            
            response = chatbot_response(user_input)
            print(f"\n✈️ Bot: {response}")
            
        except KeyboardInterrupt:
            print("\n\n✈️ Chatbot closed. Safe travels!")
            break
        except Exception as e:
            print(f"\nError: {e}. Try again!")


if __name__ == "__main__":
    run_chatbot()