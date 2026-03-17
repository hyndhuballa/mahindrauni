import requests

def get_therapeutic_data(disease: str):
    try:
        url = f"https://clinicaltrials.gov/api/query/study_fields?expr={disease}&fields=NCTId&min_rnk=1&max_rnk=10&fmt=json"
        res = requests.get(url, timeout=5).json()

        trials = res.get("StudyFieldsResponse", {}).get("StudyFields", [])

        return {
            "active_trials": len(trials),
            "source": "ClinicalTrials.gov"
        }
    except:
        return {
            "active_trials": 0,
            "source": "ClinicalTrials.gov",
            "status": "unavailable"
        }