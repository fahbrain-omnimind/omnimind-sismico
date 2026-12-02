# OmniMind Sismológico-Ambiental

Portal estático de transparência sismológica-ambiental e scripts de verificação independente do **OmniMind Seismograph Predictor (Fase 3)**.

## O que está publicado aqui

- `index.html`: Dashboard single-file (Leaflet + Chart.js) com mapa global (M≥4.0, 90d), emissões mensais, desfechos prospectivos (brutos e deduplicados), índices climáticos (NOAA/PSD, sentinelas filtrados) e clima local sanitizado (SJRP/SP).
- `data/*.json`: 7 snapshots estáticos sanitizados gerados em modo read-only a partir dos bancos canônicos (`USGS`, `NOAA`, `Open-Meteo`).
- `verify_calculations.py`: Script independente (sem dependências externas) que implementa as fórmulas de referência (prior de Poisson, PPV bayesiano, SAI, CRI) e valida os invariantes de integridade sobre `data/*.json`.

## Reprodução e Verificação Local

```bash
python3 verify_calculations.py
```

### Fórmulas de Referência

1. **Prior de Poisson (janela $T = 30$ dias):**
   $$p_{\text{base}}(T) = 1 - \exp\left(-\lambda_{\text{anual}} \cdot \frac{T}{365}\right) \in [0, 1)$$
2. **PPV Bayesiano:**
   $$\text{PPV} = \frac{\text{sens} \cdot p_{\text{base}}}{\text{sens} \cdot p_{\text{base}} + (1 - \text{spec})(1 - p_{\text{base}})} \times 100\%$$
3. **Deduplicação Prospectiva:**
   Como janelas diárias de 30 dias se sobrepõem na mesma célula $5^\circ \times 5^\circ$, o portal reporta separadamente:
   - `confirmed_unique_events`: eventos $M \ge 6.5$ distintos que confirmaram ao menos uma janela;
   - `episode_ppv_pct`: PPV calculado sobre episódios deduplicados por `(célula, mês)`;
   - `ppv_pct`: taxa bruta sobre linhas diárias (mantida apenas para transparência).

## Licença e Citação

Distribuído sob **CC-BY-NC-SA-4.0** (ver [`LICENSE`](LICENSE) e [`CITATION.cff`](CITATION.cff)): reprodução, verificação e estudos derivados são permitidos para fins não comerciais **mediante citação obrigatória** dos autores e da cadeia de DOIs Zenodo (`10.5281/zenodo.18395977`).
