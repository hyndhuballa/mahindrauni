def get_genomic_data(disease: str):
    d = disease.lower()

    if "covid" in d:
        return {
            "variants": ["Omicron", "Delta"],
            "source": "Nextstrain (structured)"
        }

    if "dengue" in d:
        return {
            "variants": ["DENV-1", "DENV-2"],
            "source": "Literature (structured)"
        }

    if "malaria" in d:
        return {
            "variants": ["Plasmodium falciparum"],
            "source": "Literature (structured)"
        }

    return {
        "variants": ["Unknown"],
        "source": "Structured fallback"
    }