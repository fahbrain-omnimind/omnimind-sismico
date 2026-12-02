# OmniMind — Observatório Sismológico, Ambiental & Orbital (`omnimind-sismico`)

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Live Observatory](https://img.shields.io/badge/GitHub_Pages-Live_Observatory-FBBC05)](https://fahbrain-omnimind.github.io/omnimind-sismico/)
[![Verify Snapshots](https://github.com/fahbrain-omnimind/omnimind-sismico/actions/workflows/verify.yml/badge.svg)](https://github.com/fahbrain-omnimind/omnimind-sismico/actions/workflows/verify.yml)
[![Sponsor](https://img.shields.io/badge/Sponsor-fahbrain--omnimind-ea4aaa?logo=githubsponsors)](https://github.com/sponsors/fahbrain-omnimind)

> - **Observatório ao Vivo (GitHub Pages):** https://fahbrain-omnimind.github.io/omnimind-sismico/
> - **Ecossistema `omni_worker` (Lab-Agent Coworker):** https://github.com/fahbrain-omnimind/omni_worker · [GitHub Pages](https://fahbrain-omnimind.github.io/omni_worker/)
> - **Kernel Base (`Doxihewu-OmniMind-Kernel`):** https://github.com/fahbrain-omnimind/Doxihewu-OmniMind-Kernel · [GitHub Pages](https://fahbrain-omnimind.github.io/Doxihewu-OmniMind-Kernel/) · [Wiki](https://github.com/fahbrain-omnimind/Doxihewu-OmniMind-Kernel/wiki)
> - **Apoio, Autoria & Patrocínio:** [Autoria](AUTHORS.md) · [GitHub Sponsors](https://github.com/sponsors/fahbrain-omnimind) · [Ko-fi](https://ko-fi.com/fahbrain_doxihewu)

---

**pt-BR:** Portal científico e suíte de verificação independente do motor sismológico-ambiental-orbital do **OmniMind (Fase 3)**. Publica snapshots estáticos sanitizados de sismicidade global (USGS), previsões prospectivas com **PPV Bayesiano via prior de Poisson (30d)**, deduplicação de episódios (`célula × mês`), índices climáticos (NOAA/PSD), clima local sanitizado (Open-Meteo) e sinais orbitais/efemérides (NASA/JPL Horizons).

**English:** Scientific transparency portal and independent verification suite for **OmniMind's Seismic-Environmental-Orbital Engine (Phase 3)**. Ships sanitized static snapshots from USGS, prospective forecasts with **Poisson-prior Bayesian PPV (30d)**, episode-level deduplication (`cell × month`), NOAA/PSD climate indices, sanitized local weather (Open-Meteo), and NASA/JPL Horizons orbital/ephemeris signals.

---

## Rápido / Quickstart

```bash
python3 verify_calculations.py
python3 -m unittest discover -s tests -v
```

## O que está incluído / Repository Layout

- [`index.html`](index.html) — Dashboard single-file (Leaflet com seletor de camadas OpenStreetMap Dark/Oficial/Relevo + Chart.js + Domo Celeste SVG).
- [`data/`](data/README.md) — 8 snapshots JSON sanitizados + dicionário completo de campos e regras de higiene ([`data/README.md`](data/README.md)).
- [`verify_calculations.py`](verify_calculations.py) — Implementação de referência (zero dependências externas) de `poisson_prior`, `bayesian_ppv`, `stress_accumulation_index` (SAI), `cmt_regime_index` (CRI) e auditoria automática de integridade dos snapshots.
- [`tests/test_verify_calculations.py`](tests/test_verify_calculations.py) — Testes unitários automatizados (executados no GitHub Actions em todo push).

## Fórmulas de Referência

1. **Prior de Poisson (janela operacional $T = 30$ dias):**
   $$p_{\text{base}}(T) = 1 - \exp\left(-\lambda_{\text{anual}} \cdot \frac{T}{365}\right) \in [0, 1)$$
2. **PPV Bayesiano:**
   $$\text{PPV} = \text{clamp}_{[0, 100]}\!\left(\frac{\text{sens} \cdot p_{\text{base}}}{\text{sens} \cdot p_{\text{base}} + (1 - \text{spec})(1 - p_{\text{base}})} \times 100\%\right)$$
3. **Honestidade Estatística (Deduplicação):**
   Como janelas móveis diárias de 30d se sobrepõem na mesma célula $5^\circ \times 5^\circ$, o portal reporta separadamente `confirmed_unique_events` (eventos $M \ge 6.5$ distintos), `episode_ppv_pct` (episódios `célula × mês`) e `ppv_pct` (linhas diárias brutas).

## Licença & Citação / License & Citation

Licenciado sob **[Apache License 2.0](LICENSE)** — reprodução, verificação independente e trabalhos derivados são bem-vindos mediante atribuição e citação (ver [`CITATION.cff`](CITATION.cff) e [`AUTHORS.md`](AUTHORS.md)).

- **DOIs Zenodo:** `10.5281/zenodo.18395977` · `10.5281/zenodo.18392000` · `10.5281/zenodo.18264479`
- **ORCID:** https://orcid.org/0009-0002-0911-5464
