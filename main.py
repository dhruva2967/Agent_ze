from data import get_market_data
from agents import technical_agent, sentiment_agent, risk_agent
import decision_engine

data = get_market_data()

print("Market Data:", data)

tech = technical_agent.analyze(data)
print("\nTechnical Agent:\n", tech)

sent = sentiment_agent.analyze(data)
print("\nSentiment Agent:\n", sent)

risk = risk_agent.analyze(data)
print("\nRisk Agent:\n", risk)

decision, stock, reason = decision_engine.decide(tech, sent, risk)

print("\nFINAL DECISION:", decision)
print("SELECTED STOCK:", stock)
print("Reason:", reason)
