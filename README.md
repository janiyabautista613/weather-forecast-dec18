# One Weather Forecast That Sounded Like A Threat

[![make.fun](https://make.fun/badge/u-mellow-orca-60-1687-one-weather-forecast-that-2e363ddc.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-weather-forecast-that-2e363ddc?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-weather-forecast-that-2e363ddc)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-one-weather-forecast-that-2e363ddc/janiyabautista613/weather-forecast-dec18/rank.svg)](https://make.fun/competitions/u-mellow-orca-60-1687-one-weather-forecast-that-2e363ddc)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-one-weather-forecast-that-2e363ddc/janiyabautista613/weather-forecast-dec18/reward.svg)](https://make.fun/competitions/u-mellow-orca-60-1687-one-weather-forecast-that-2e363ddc)

Entry for the [make.fun](https://make.fun/competitions/u-mellow-orca-60-1687-one-weather-forecast-that-2e363ddc)
bounty **One Weather Forecast That Sounded Like A Threat**: one
on-air forecast line, at most 160 characters, that stays in calm
presenter language while the menace slips through. Entries are
judged pairwise; the top three lines split a $2 reward pool.

The angle: no storm, no warning, nothing stated outright. A clear,
dry night is the whole forecast — which quietly rules out the one
innocent explanation for a sound on the gravel before dawn.

## How it works

`main.py` writes the forecast to `/output/entry.txt` (UTF-8, one
line, 1–160 characters), exactly as the competition rules require.
No network, no dependencies — just the line.

```bash
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
