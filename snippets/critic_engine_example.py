"""Filtro ilustrativo Fail-Closed; solo valida JSON local."""
import json
from typing import Any, Dict


def accept_evidence(payload: str) -> bool:
    """Acepta solo evidencia estructurada que cumple criterios explícitos."""
    try:
        evidence: Dict[str, Any] = json.loads(payload)
    except (TypeError, json.JSONDecodeError):
        return False

    required = {"authorized", "evidence_type", "impact", "confidence", "raw_evidence"}
    if not isinstance(evidence, dict) or not required.issubset(evidence):
        return False
    if evidence["authorized"] is not True:
        return False
    if evidence["evidence_type"] != "observed_error":
        return False
    if evidence["impact"] != "material":
        return False

    confidence = evidence["confidence"]
    if isinstance(confidence, bool) or not isinstance(confidence, (int, float)):
        return False
    if not 0.0 <= confidence <= 1.0 or confidence < 0.90:
        return False

    raw = evidence["raw_evidence"]
    if not isinstance(raw, str) or not raw.strip():
        return False
    return True


if __name__ == "__main__":
    sample = json.dumps({
        "authorized": True,
        "evidence_type": "observed_error",
        "impact": "material",
        "confidence": 0.95,
        "raw_evidence": "Respuesta de ejemplo redactada; sin datos sensibles.",
    })
    print(accept_evidence(sample))
