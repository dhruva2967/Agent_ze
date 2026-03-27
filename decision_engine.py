def extract(text, key):
    for line in text.split("\n"):
        if key in line:
            return line.split(":")[1].strip()
    return None

def decide(tech, sent, risk):
    tech_stock = extract(tech, "Stock")
    tech_dec = extract(tech, "Decision")

    sent_stock = extract(sent, "Stock")
    sent_dec = extract(sent, "Decision")

    risk_stock = extract(risk, "Stock")
    risk_dec = extract(risk, "Decision")

    if risk_dec == "HOLD":
        return "HOLD", None, "All stocks risky"

    if tech_stock == sent_stock and tech_dec == sent_dec:
        return tech_dec, tech_stock, "Strong consensus"

    return "BUY", risk_stock, "Risk-adjusted decision"
