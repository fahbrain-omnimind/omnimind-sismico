#!/usr/bin/env python3
"""Cálculo de referência e verificação independente do Portal Sismológico OmniMind.

Permite reproduzir e auditar as fórmulas matemáticas (prior de Poisson,
PPV bayesiano, SAI, CRI) e validar os invariantes de integridade dos
snapshots JSON em ./data/.
"""
import json
import math
import re
import sys
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent / "data"


def poisson_prior(base_rate_anual: float, window_days: float = 30.0) -> float:
    """Probabilidade a priori de >=1 mega-sismo na janela [0, 1)."""
    if base_rate_anual <= 0.0 or window_days <= 0.0:
        return 0.0
    return min(1.0, max(0.0, 1.0 - math.exp(-base_rate_anual * (window_days / 365.0))))


def bayesian_ppv(
    base_rate_anual: float,
    sensitivity: float = 0.3627,
    specificity: float = 0.8250,
    window_days: float = 30.0,
) -> float:
    """Teorema de Bayes com prior de Poisson, limitado a [0.0, 100.0]%."""
    p = poisson_prior(base_rate_anual, window_days)
    num = sensitivity * p
    den = num + (1.0 - specificity) * (1.0 - p)
    if den <= 0.0:
        return 0.0
    return max(0.0, min(100.0, (num / den) * 100.0))


def stress_accumulation_index(
    c_plit_sum: float,
    epsilon_sum: float,
    delta_lambda: float,
    sism_count: int,
    baseline_monthly: float,
    w1: float = 0.5,
    w2: float = 0.3,
    w3: float = 0.2,
) -> float:
    """Stress Accumulation Index (SAI) normalizado pelo baseline regional."""
    if sism_count <= 0:
        return 0.0
    denom = max(0.1, baseline_monthly)
    return (w1 * c_plit_sum + w2 * epsilon_sum + w3 * max(0.0, delta_lambda) * sism_count) / denom


def cmt_regime_index(compress_count: int, transcorrente_count: int) -> float:
    """CMT Regime Index (razão compressivo / transcorrente regularizada)."""
    if compress_count + transcorrente_count <= 0:
        return 0.0
    return compress_count / (transcorrente_count + 0.1)


def verify_math_invariants() -> None:
    # Caso extremo Tonga/Kermadec (base_rate = 8.36/ano) nunca pode exceder 100%
    ppv_extreme = bayesian_ppv(8.36, 0.3627, 0.8250, 30.0)
    assert 0.0 <= ppv_extreme <= 100.0, f"PPV fora de [0,100]: {ppv_extreme}"
    assert abs(bayesian_ppv(0.0) - 0.0) < 1e-12
    # Caso piso (base_rate = 0.02/ano)
    ppv_floor = bayesian_ppv(0.02, 0.3627, 0.8250, 30.0)
    assert 0.0 < ppv_floor < 5.0, f"PPV floor inesperado: {ppv_floor}"


def verify_snapshots() -> list[str]:
    errors: list[str] = []
    required = [
        "meta.json",
        "events_90d.json",
        "events_monthly.json",
        "predictions.json",
        "climate_indices.json",
        "geo_hazards.json",
        "weather_sjrp.json",
        "orbital_signals.json",
    ]
    for name in required:
        if not (DATA_DIR / name).exists():
            errors.append(f"Arquivo ausente: {name}")
    if errors:
        return errors

    ev = json.loads((DATA_DIR / "events_90d.json").read_text(encoding="utf-8"))
    if ev["count"] != len(ev["events"]):
        errors.append(f"events_90d count ({ev['count']}) != len(events) ({len(ev['events'])})")
    for e in ev["events"]:
        if e["m"] < 4.0:
            errors.append(f"Evento abaixo de M4.0 em events_90d: {e['id']} M{e['m']}")
            break
        if not (-90 <= e["lat"] <= 90 and -180 <= e["lon"] <= 180):
            errors.append(f"Coordenada inválida em events_90d: {e['id']}")
            break

    pred = json.loads((DATA_DIR / "predictions.json").read_text(encoding="utf-8"))
    for a in pred["alerts"]:
        ppv = a.get("ppv_bayesiano", 0.0)
        if not (0.0 <= ppv <= 100.0):
            errors.append(f"Alerta com ppv_bayesiano inválido ({ppv}): {a['cell_lat']},{a['cell_lon']}")
            break
    st = pred["stats"]
    if st.get("confirmed_unique_events", 0) > st.get("confirmed", 0):
        errors.append("confirmed_unique_events > confirmed")

    cli = json.loads((DATA_DIR / "climate_indices.json").read_text(encoding="utf-8"))
    for sname, series in cli.get("indices", {}).items():
        for ym, val in series.items():
            if val <= -9.8 or val >= 99.0:
                errors.append(f"Sentinela não filtrado em {sname} ({ym}={val})")
                break

    wth = json.loads((DATA_DIR / "weather_sjrp.json").read_text(encoding="utf-8"))
    if wth.get("pressure_status") == "omitted_constant_fallback":
        if any("pres_hpa" in d and d["pres_hpa"] is not None for d in wth.get("days", [])):
            errors.append("pres_hpa presente apesar de pressure_status=omitted_constant_fallback")

    leak_re = re.compile(r"(/home/|/var/|/mnt/|BEGIN .* PRIVATE KEY|hf_[A-Za-z0-9]{10,})")
    for name in required:
        txt = (DATA_DIR / name).read_text(encoding="utf-8")
        if leak_re.search(txt):
            errors.append(f"Possível vazamento interno detectado em {name}")

    return errors


def main() -> int:
    verify_math_invariants()
    errors = verify_snapshots()
    if errors:
        print("FALHA NA VERIFICAÇÃO:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    print("OK: invariantes matemáticos e integridade dos 7 snapshots verificados.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
