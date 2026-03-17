import requests

def get_epidemiology_data(disease: str):
    if "covid" not in disease.lower():
        return {
            "cases": None,
            "deaths": None,
            "note": "Real-time epidemiology data unavailable for this disease",
            "source": "disease.sh (supports COVID only)"
        }

    try:
        res = requests.get("https://disease.sh/v3/covid-19/all", timeout=5).json()

        return {
            "cases": res.get("cases"),
            "deaths": res.get("deaths"),
            "recovered": res.get("recovered"),
            "source": "disease.sh"
        }
    except:
        return {
            "cases": None,
            "source": "disease.sh",
            "status": "unavailable"
        }