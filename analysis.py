import json

def analyze_watchlist():
    with open("watchlist.json") as f:
        watchlist = json.load(f)

    print("\n analysing watchlist... \n")

    recommendations = []

    for symbol in watchlist:
        recommendation = {
            "symbol": symbol,
            "action": "BUY", # temporary
            "score" : 100, # temporary
            "reason" : [
                "Analysis is good based on all the metrics"
            ]
        }

        recommendations.append(recommendation)

        print(f"{symbol:<15} BUY")

    return recommendations


# Actual Production Strategy
# -------------
# Company Fianacials - quterly , yearly results
# News
# Earning Call Transcripts
# all the analysis of above things with AI 

