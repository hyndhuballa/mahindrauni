def get_classification_data(disease: str):
    d = disease.lower()

    if "covid" in d:
        return {"type": "viral", "transmission": "airborne"}

    if "dengue" in d:
        return {"type": "viral", "transmission": "mosquito-borne"}

    if "malaria" in d:
        return {"type": "parasitic", "transmission": "mosquito-borne"}

    if "tuberculosis" in d or "tb" in d:
        return {"type": "bacterial", "transmission": "airborne"}

    return {"type": "unknown", "transmission": "unknown"}