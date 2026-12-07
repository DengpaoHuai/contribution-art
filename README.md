# contribution-art

Pixel art drawn on my GitHub contribution graph, for the years when my work lived elsewhere (2018 to 2023).

| Year | Drawing |
|---|---|
| 2018 | `HELLO WORLD` |
| 2019 | DNA double helix |
| 2020 | Heartbeat (ECG) |
| 2021 | LC-MS chromatogram |
| 2022 | Rocket |
| 2023 | `RUST + TS` |

**These are not real contributions.** Every green square in those years comes from empty commits in this repository, backdated with `GIT_AUTHOR_DATE` / `GIT_COMMITTER_DATE`. Each pixel is a day; its shade is the number of commits that day (1, 3, 6 or 10; four times that in 2020, 2021 and 2023, years that also hold real private commits, so the drawing stays readable).

## How it works

- `dessins.py` holds each drawing as a 7 x 53 grid (Sunday to Saturday, one column per week) and maps every cell to a calendar date.
- `generer.py` turns the grids into a `git fast-import` stream: thousands of dated empty commits, written in under a second.

```bash
git init art && cd art
python3 ../generer.py | git fast-import
git push origin main
```
