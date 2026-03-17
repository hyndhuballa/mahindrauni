import logging
from datetime import datetime
from connectors.epidemiology import get_epidemiology_data
from connectors.genomic import get_genomic_data
from connectors.therapeutic import get_therapeutic_data
from connectors.classification import get_classification_data
# from medfusion_integrated.medfusion.backend.intelligence import generate_summary, generate_insights, generate_explanation
from intelligence import calculate_risk, generate_summary, generate_insights, generate_explanation

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

def run_pipeline(disease: str):
    logger.info(f"--- Running pipeline for disease: {disease} ---")
    
    epi = get_epidemiology_data(disease)
    genomic = get_genomic_data(disease)
    therapeutic = get_therapeutic_data(disease)
    classification = get_classification_data(disease)
    # summary = generate_summary(epi, genomic, therapeutic, classification)

    logger.info("Aggregated data from all sources successfully.")

    return {
        "disease": disease,
        "summary": generate_summary(epi, genomic, therapeutic, classification),
        "insights": generate_insights(epi, genomic, therapeutic, classification),
        "explanation": generate_explanation(epi, genomic, therapeutic),
        "epidemiology": epi,
        "genomic": genomic,
        "therapeutic": therapeutic,
        "classification": classification,
        "risk_level": calculate_risk(classification, epi),
        "last_updated": datetime.utcnow().isoformat()
    }