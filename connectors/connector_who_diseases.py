"""
connectors/connector_who_diseases.py
Live WHO GHO data for Dengue, Malaria, Tuberculosis
No API key required - fully open WHO OData endpoint
"""

import requests
from datetime import datetime, timezone

BASE = "https://ghoapi.azureedge.net/api"


def _fetch(indicator: str, top: int = 300) -> list:
    try:
        r = requests.get(f"{BASE}/{indicator}", params={"$top": top, "$orderby": "TimeDim desc"}, timeout=15)
        r.raise_for_status()
        return r.json().get("value", [])
    except Exception:
        return []


def _summarize(records: list) -> dict:
    if not records:
        return {}
    years = sorted({r.get("TimeDim") for r in records if r.get("TimeDim")}, reverse=True)
    if not years:
        return {}
    latest_year = years[0]
    latest = [r for r in records if r.get("TimeDim") == latest_year and r.get("NumericValue")]
    total = sum(float(r["NumericValue"]) for r in latest)
    by_region = {}
    for r in latest:
        reg = r.get("ParentLocation") or "Unknown"
        by_region[reg] = round(by_region.get(reg, 0) + float(r["NumericValue"]), 1)
    return {"year": latest_year, "total": round(total), "by_region": by_region, "country_count": len(latest)}


def fetch_malaria() -> dict:
    cases  = _summarize(_fetch("MALARIA_EST_INCIDENCE", 300))
    deaths = _summarize(_fetch("MALARIA_EST_DEATHS", 300))
    return {
        "source": "WHO GHO", "fetched_at": datetime.now(tz=timezone.utc).isoformat(),
        "status": "ok" if cases else "error",
        "data": {
            "disease": "Malaria", "icd10": "B50-B54",
            "latest_year": cases.get("year"),
            "estimated_cases": cases.get("total"),
            "estimated_deaths": deaths.get("total"),
            "cases_by_region": cases.get("by_region", {}),
            "countries_reporting": cases.get("country_count"),
        },
    }


def fetch_tuberculosis() -> dict:
    inc    = _summarize(_fetch("MDG_0000000020", 300))
    deaths = _summarize(_fetch("MDG_TB_DEATHS",  300))
    return {
        "source": "WHO GHO", "fetched_at": datetime.now(tz=timezone.utc).isoformat(),
        "status": "ok" if inc else "error",
        "data": {
            "disease": "Tuberculosis", "icd10": "A15-A19",
            "latest_year": inc.get("year"),
            "incidence_per_100k": inc.get("total"),
            "estimated_deaths": deaths.get("total"),
            "incidence_by_region": inc.get("by_region", {}),
            "countries_reporting": inc.get("country_count"),
        },
    }


def fetch_dengue() -> dict:
    data = _summarize(_fetch("NTDDEN001", 300))
    return {
        "source": "WHO GHO", "fetched_at": datetime.now(tz=timezone.utc).isoformat(),
        "status": "ok" if data else "error",
        "data": {
            "disease": "Dengue", "icd10": "A90",
            "latest_year": data.get("year"),
            "reported_cases": data.get("total"),
            "cases_by_region": data.get("by_region", {}),
            "countries_reporting": data.get("country_count"),
        },
    }


def fetch_all() -> dict:
    m = fetch_malaria()
    t = fetch_tuberculosis()
    d = fetch_dengue()
    return {
        "fetched_at": datetime.now(tz=timezone.utc).isoformat(),
        "malaria": m.get("data"), "tuberculosis": t.get("data"), "dengue": d.get("data"),
        "sources": ["WHO GHO MALARIA_EST_INCIDENCE", "WHO GHO MDG_0000000020", "WHO GHO NTDDEN001"],
    }
