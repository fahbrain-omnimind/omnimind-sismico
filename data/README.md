# Dicionário dos Snapshots (`data/`)

Todos os arquivos JSON neste diretório são **snapshots estáticos sanitizados**, extraídos em modo *read-only* a partir de fontes científicas públicas e do monitor local OmniMind, sem paths internos, PIDs, hostnames, credenciais ou coordenadas residenciais privadas.

| Arquivo | Origem | Conteúdo e Campos Principais |
|---|---|---|
| `events_90d.json` | USGS FDSN (via `seismograph_history.sqlite`) | Sismos globais `M >= 4.0` dos últimos 90 dias (`id`, `m`, `place`, `t`, `lat`, `lon`, `depth`). |
| `events_monthly.json` | USGS FDSN | Contagem mensal (24 meses) de eventos `M >= 4.0` agrupados em faixas `m40_45`, `m45_55`, `m55_65`, `m65+`. |
| `predictions.json` | OmniMind Predictor Fase 3 | Métricas brutas (`total`, `confirmed`, `falsified`, `pending`, `ppv_pct`), métricas deduplicadas (`confirmed_unique_events`, `episodes_*`, `episode_ppv_pct`), série mensal de desfechos e até 200 alertas ativos deduplicados por célula `5°×5°` com `ppv_bayesiano` via prior de Poisson 30d (`[0, 100]%`). |
| `climate_indices.json` | NOAA/PSD | Séries mensais de índices climáticos (`PDO`, `AMO`, `TNI`, `NAO`, `AO`, `PNA`, `NINO34_*`, `SOI`) + `MEI` e `ONI`. Sentinelas NOAA (`-9.9`, `-999.0`) são filtrados na exportação. |
| `geo_hazards.json` | Catálogos históricos (NGDC/WDS, Global CMT) | Totais catalogados de erupções vulcânicas, eventos de tsunami e top mecanismos de falha CMT (`Strike-Slip`, `Reverse`, `Normal`). |
| `weather_sjrp.json` | Open-Meteo (São José do Rio Preto/SP) | Médias diárias sanitizadas (`temp_c`, `hum_pct`, `wind_kmh`, `rain_mm`, `samples`). Telemetria interna de chassi é omitida; `pres_hpa` é omitida automaticamente se detectado fallback constante (`pressure_status`). |
| `orbital_signals.json` | NASA/JPL Horizons & Efemérides locais | Resumo de alvos orbitais rastreados (`target_codes_n`, `target_track_points_total`, `nasa_catalog_ok_n`), cards de alta coerência (`PK10U55H`, `PK09Y020`, etc.) e posições celestes (`alt_deg`, `az_deg`, `ra_deg`, `dec_deg`, `above_horizon`), sem coordenadas privadas. |
| `meta.json` | Gerado pelo exportador | Timestamp UTC da geração, lista de fontes e nota de honestidade metodológica. |
