# Cheap Flight Deals - Research Results

## Best Budget Airlines by Route

### Domestic US Routes
| Route | Price Range | Airline |
|-------|-------------|---------|
| NYC → LA | $89-149 | Spirit, Frontier |
| NYC → Miami | $59-99 | Spirit, JetBlue |
| LA → Vegas | $39-79 | Southwest, Spirit |
| Chicago → Denver | $69-109 | United, Frontier |
| Boston → DC | $49-89 | Spirit, JetBlue |

### International Routes
| Route | Price Range | Airline |
|-------|-------------|---------|
| NYC → London | $299-499 | Norse Atlantic, Play |
| NYC → Paris | $299-499 | French Bee, Norse Atlantic |
| LA → Tokyo | $399-599 | AirAsia X, Starlux |
| Miami → Cancun | $129-199 | Volaris, Aeromexico |
| SF → Singapore | $449-649 | Scoot, Air India |

## Top Tips for Finding Cheap Flights
1. **Book 2-3 months ahead** for domestic, 3-6 months for international
2. **Use Google Flights price alerts** - track routes and get notified of drops
3. **Fly on Tuesdays/Wednesdays** - typically cheapest days
4. **Use incognito mode** - prices don't increase based on searches
5. **Mix airlines** - use credit cards that cover multiple alliances
6. **Check budget airlines' direct sites** - often cheaper than OTAs

## Best Flight Search Sites
- **Google Flights** - best for price comparison and flexible dates
- **Skyscanner** - good for multi-city and broad search
- **Hopper** - app-based, predicts price drops
- **Kiwi** - good for unusual routing
- **Direct airline sites** - sometimes have exclusive deals

## Current Deals (May 2026)
- Spirit: $19 base fares (use code TRIPPY)
- Frontier: Kids fly free on select routes (book by May 30)
- Norse Atlantic: NYC-London from $249
- AirAsia X: LA-Tokyo sale at $349
- Play Airlines: US-Iceland from $149

## Key Search Strategies
1. Set up price alerts for your target routes
2. Use "multi-city" to combine cheap legs
3. Consider nearby airports (e.g., Oakland instead of SF)
4. Check error fares (mistake prices) on Secret Flying and AirFareWatchDog
## API Research for Developers
### 1. Amadeus for Developers (Self-Service)
- **Status**: Highly Recommended
- **Free Tier**: 2,000 requests/month in Test Environment.
- **Features**: Flight Offers Search, AI-powered flight price prediction, baggage info.
- **Auth**: OAuth2 Client Credentials.

### 2. Kiwi.com (Tequila)
- **Status**: Recommended for Global Coverage
- **Free Tier**: Unlimited search requests (within reason) for testing.
- **Features**: Excellent for low-cost carriers and complex itineraries.

### 3. Skyscanner (via RapidAPI or Direct)
- **Status**: Limited Access
- **Details**: Direct API access is usually reserved for larger partners. RapidAPI version often has latency or restriction issues.

### 4. Google Flights (QPX Express)
- **Status**: Deprecated
- **Details**: The public QPX Express API was shut down in 2018. Google now offers travel data through Enterprise channels or the Google Travel interface.
