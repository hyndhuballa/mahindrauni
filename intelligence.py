def generate_summary(epi, genomic, therapeutic, classification):
    if not epi.get("cases"):
        return f"{classification['type'].capitalize()} disease with {classification['transmission']} transmission. Limited epidemiological data, but domain knowledge applied."

    if epi["cases"] > 1000000:
        return "High prevalence disease with active spread and ongoing research"

    return "Moderate concern disease under observation"

def generate_insights(epi, genomic, therapeutic, classification):
    insights = []

    # Case-based insights
    if epi.get("cases"):
        if epi["cases"] > 1000000:
            insights.append("High global case burden detected")

    else:
        insights.append("Epidemiological data unavailable; relying on domain intelligence")

    # Genomic insights
    if genomic.get("variants") and genomic["variants"][0] != "Unknown":
        insights.append(f"Known variants present: {', '.join(genomic['variants'])}")

    # Transmission insight
    if classification.get("transmission") == "mosquito-borne":
        insights.append("Vector control is critical to prevent spread")

    if classification.get("transmission") == "airborne":
        insights.append("Airborne transmission increases rapid spread risk")

    # Therapeutic insight
    if therapeutic.get("active_trials", 0) > 0:
        insights.append("Active clinical trials indicate ongoing treatment development")
    else:
        insights.append("Limited therapeutic activity detected")

    return insights

def generate_explanation(epi, genomic, therapeutic):
    explanation = []

    explanation.append("Epidemiology data reflects reported global case counts")
    explanation.append("Genomic data highlights major circulating variants")
    explanation.append("Therapeutic data is based on active clinical trials")

    return explanation
def calculate_risk(classification, epi):
    if classification["transmission"] == "airborne":
        return "HIGH"
    if classification["transmission"] == "mosquito-borne":
        return "MEDIUM"
    return "LOW"