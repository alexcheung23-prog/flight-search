from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import os

app = Flask(__name__)
CORS(app) # Allow frontend to call backend

# Mock data for fallback
MOCK_FLIGHTS = [
    {
        "id": "1",
        "airline": "Global Airways",
        "origin": "JFK",
        "destination": "LHR",
        "departure_date": "2024-06-01",
        "price": 450,
        "currency": "USD",
        "duration": "7h 15m"
    },
    {
        "id": "2",
        "airline": "SkyHigh Airlines",
        "origin": "LAX",
        "destination": "NRT",
        "departure_date": "2024-06-05",
        "price": 850,
        "currency": "USD",
        "duration": "11h 30m"
    },
    {
        "id": "3",
        "airline": "EuroConnect",
        "origin": "LHR",
        "destination": "CDG",
        "departure_date": "2024-06-10",
        "price": 120,
        "currency": "USD",
        "duration": "1h 15m"
    }
]

@app.route('/api/search', methods=['GET'])
def search_flights():
    origin = request.args.get('origin', '').upper()
    destination = request.args.get('destination', '').upper()
    departure_date = request.args.get('departure_date', '')

    # In a real app, you would use API keys from environment variables
    # AMADEUS_API_KEY = os.environ.get('AMADEUS_API_KEY')
    # AMADEUS_API_SECRET = os.environ.get('AMADEUS_API_SECRET')
    
    # For this task, we provide a placeholder for the real API call
    # if AMADEUS_API_KEY and AMADEUS_API_SECRET:
    #     try:
    #         # Real API integration logic would go here
    #         # results = call_amadeus_api(origin, destination, departure_date)
    #         # return jsonify(results)
    #         pass
    #     except Exception as e:
    #         print(f"API Error: {e}")

    # Fallback to filtered mock data
    results = [f for f in MOCK_FLIGHTS if 
               (not origin or f['origin'] == origin) and 
               (not destination or f['destination'] == destination)]
    
    # If no specific matches, return all as "deals"
    if not results and not origin and not destination:
        results = MOCK_FLIGHTS
    elif not results:
        # Generate some pseudo-data if requested route isn't in mock but origin/dest are provided
        if origin and destination:
            results = [
                {
                    "id": "dynamic-1",
                    "airline": "Dynamic Air",
                    "origin": origin,
                    "destination": destination,
                    "departure_date": departure_date or "2024-06-15",
                    "price": 599,
                    "currency": "USD",
                    "duration": "Variable"
                }
            ]

    return jsonify({"status": "success", "data": results, "source": "mock_fallback"})

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({"status": "ok"})

if __name__ == '__main__':
    # Bind to 0.0.0.0 to be visible to the user
    app.run(host='0.0.0.0', port=5000, debug=True)
