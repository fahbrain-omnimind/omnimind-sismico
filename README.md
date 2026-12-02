# OmniMind — Observatório Sismológico, Ambiental & Orbital (`omnimind-sismico`)

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Live Observatory](https://img.shields.io/badge/GitHub_Pages-Live_Observatory-FBBC05?logo=github)](https://fahbrain-omnimind.github.io/omnimind-sismico/)
[![Verify Snapshots](https://github.com/fahbrain-omnimind/omnimind-sismico/actions/workflows/verify.yml/badge.svg)](https://github.com/fahbrain-omnimind/omnimind-sismico/actions/workflows/verify.yml)
[![Sponsor](https://img.shields.io/badge/Sponsor-fahbrain--omnimind-ea4aaa?logo=githubsponsors)](https://github.com/sponsors/fahbrain-omnimind)

> ### 🌐 Acesso Direto ao Observatório ao Vivo / Live Observatory Access
> **👉 https://fahbrain-omnimind.github.io/omnimind-sismico/**
>
> - **Ecossistema `omni_worker` (Lab-Agent Coworker):** https://github.com/fahbrain-omnimind/omni_worker · [GitHub Pages](https://fahbrain-omnimind.github.io/omni_worker/)
> - **Kernel Base (`Doxihewu-OmniMind-Kernel`):** https://github.com/fahbrain-omnimind/Doxihewu-OmniMind-Kernel · [GitHub Pages](https://fahbrain-omnimind.github.io/Doxihewu-OmniMind-Kernel/) · [Wiki](https://github.com/fahbrain-omnimind/Doxihewu-OmniMind-Kernel/wiki)
> - **Autoria, Apoio & Patrocínio / Authorship & Support:** [AUTHORS.md](AUTHORS.md) · [GitHub Sponsors](https://github.com/sponsors/fahbrain-omnimind) · [Ko-fi](https://ko-fi.com/fahbrain_doxihewu)

---

## Visão Geral (PT-BR)

Portal científico e suíte de verificação independente do motor sismológico-ambiental-orbital do **OmniMind (Fase 3)**. Publica snapshots estáticos sanitizados a cada 15 minutos (via `omnimind-seismograph-daemon` + gate de integridade) com:

- **Sismicidade Global (USGS FDSN):** mapa vetorial interativo de eventos $M \ge 4.0$ (90 dias) e série mensal de 24 meses.
- **Previsões Prospectivas (30 dias, $M \ge 6.5$):** cálculo de **PPV Bayesiano com prior de Poisson** em células $5^\circ \times 5^\circ$, **deduplicação por episódio** (`célula × mês`) e contagem de **eventos únicos confirmados** (eliminando pseudo-replicação de janelas sobrepostas).
- **Clima & Índices Oceânico-Atmosféricos (NOAA/PSD & Open-Meteo):** séries mensais filtradas contra sentinelas (`ONI`, `NAO`, `PDO`, `MEI`) e agregados diários locais sanitizados (sem telemetria de chassi).
- **Sinais Orbitais & Efemérides (NASA/JPL Horizons):** objetos rastreados de alta coerência e domo celeste em tempo real de captura.

## Overview (English)

Scientific transparency portal and independent verification suite for **OmniMind's Seismic-Environmental-Orbital Engine (Phase 3)**. Publishes sanitized static snapshots every 15 minutes (via `omnimind-seismograph-daemon` + automated integrity gate) featuring:

- **Global Seismicity (USGS FDSN):** interactive vector map of $M \ge 4.0$ events (90-day window) and 24-month magnitude breakdown.
- **Prospective Forecasts (30-day window, $M \ge 6.5$):** **Poisson-prior Bayesian PPV** on $5^\circ \times 5^\circ$ grid cells, **episode-level deduplication** (`cell × month`), and **unique confirmed events** count (eliminating overlapping-window pseudo-replication).
- **Climate & Atmospheric Indices (NOAA/PSD & Open-Meteo):** sentinel-filtered monthly indices (`ONI`, `NAO`, `PDO`, `MEI`) and sanitized daily local weather aggregates (chassis telemetry omitted).
- **Orbital Signals & Ephemeris (NASA/JPL Horizons):** high-coherence tracked objects and celestial dome positions.

---

## Verificação Local / Local Verification (Quickstart)

```bash
python3 verify_calculations.py
python3 -m unittest discover -s tests -v
```

## Estrutura do Repositório / Repository Layout

| Caminho / Path | Descrição (PT-BR) | Description (English) |
|---|---|---|
| [`index.html`](index.html) | Observatório interativo single-file (auto-sync 1/5/15m, mapa vetorial, modal de saúde dos feeds, abas dedicadas). | Single-file interactive observatory (1/5/15m auto-sync, vector map, feed health modal, dedicated tabs). |
| [`data/README.md`](data/README.md) | Dicionário completo dos 8 snapshots JSON sanitizados em `data/*.json`. | Full data dictionary for all 8 sanitized JSON snapshots in `data/*.json`. |
| [`verify_calculations.py`](verify_calculations.py) | Implementação de referência (`poisson_prior`, `bayesian_ppv`, SAI, CRI) e auditoria automática dos snapshots. | Reference implementation (`poisson_prior`, `bayesian_ppv`, SAI, CRI) and automated snapshot integrity audit. |
| [`tests/test_verify_calculations.py`](tests/test_verify_calculations.py) | Testes unitários executados no GitHub Actions em todo push. | Unit tests executed on GitHub Actions on every push. |

## Fórmulas de Referência / Reference Formulas

1. **Poisson Prior (operational window $T = 30$ days):**
   $$p_{\text{base}}(T) = 1 - \exp\left(-\lambda_{\text{annual}} \cdot \frac{T}{365}\right) \in [0, 1)$$
2. **Bayesian PPV:**
   $$\text{PPV} = \text{clamp}_{[0, 100]}\!\left(\frac{\text{sens} \cdot p_{\text{base}}}{\text{sens} \cdot p_{\text{base}} + (1 - \text{spec})(1 - p_{\text{base}})} \times 100\%\right)$$
3. **Prospective Deduplication:**
   Daily overlapping 30-day windows per $5^\circ \times 5^\circ$ cell are separated into `confirmed_unique_events` (distinct $M \ge 6.5$ earthquakes), `episode_ppv_pct` (`cell × month` episodes), and `ppv_pct` (raw daily rows).

## Licença & Citação / License & Citation

Licensed under **[Apache License 2.0](LICENSE)** — reproduction, independent verification, and derivative works are permitted with attribution (see [`CITATION.cff`](CITATION.cff) and [`AUTHORS.md`](AUTHORS.md)).

- **Zenodo DOIs:** `10.5281/zenodo.18395977` · `10.5281/zenodo.18392000` · `10.5281/zenodo.18264479`
- **ORCID:** https://orcid.org/0009-0002-0911-5464
