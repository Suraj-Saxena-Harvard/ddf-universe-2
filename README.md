# Who funds alongside the Doris Duke Foundation?

A zoomable visual story about the 80 funders who co-fund programs with the Doris Duke Foundation (DDF), from 2008 to 2026.

DDF is the sun. Each funding area is a galaxy, each program is a solar system and each partner funder is a planet. The reader scrolls through a guided story and then explores freely.

## The story

| Part | What the reader sees |
|---|---|
| Opening | The question: "Who funds alongside the Doris Duke Foundation?" |
| 1 · Growth | The universe forms in four events: 2008, 2020, 2021–24 and 2025–26. |
| 2 · Findings | Six numbered findings, each with one headline and a small bar chart. |
| 3 · Explore | Click to zoom, search a funder and compare two funders. |

**The six findings**

1. Arts is the giant galaxy. It holds 74% of the $756M.
2. One program, Humanity AI, holds two-thirds of all the money.
3. Crowds join the smallest funds. Mosaic has 25 partners for $4.5M.
4. Humanity AI's nine partners hold $43.6B in endowments, about 20 times DDF's own.
5. Ford and Mellon keep coming back. Each joins 5 of the 13 programs.
6. The network is wide but shallow. 69 of the 80 partners joined only once.

## Files

```
index.html               The app (built file; open it in a browser)
how-claude-helped.html   How I designed the project with Claude, with my prompts
src/index.src.html       App source, with a placeholder for the data
data/ddf_network.json    The dataset: 13 programs, 80 partners, endowments, sources
data/verify.py           Recomputes all 30 numbers used in the story
build.py                 Embeds the dataset into index.html
```

## Run it

Open `index.html` in a browser. It needs an internet connection for D3.js and the fonts.

To change the data or the source:

```bash
python3 build.py         # rebuild index.html from src/ and data/
python3 data/verify.py   # check every story number (all must PASS)
```

## Publish with GitHub Pages

1. Push this folder to a GitHub repository.
2. Go to **Settings → Pages**.
3. Under **Source**, choose **Deploy from a branch**, then pick `main` and `/ (root)`.
4. The site appears at `https://<your-username>.github.io/<repo-name>/` after a minute or two.

## Data and limits

- **Source:** [DDF Funders Network](https://ddf-constellation.vercel.app/), research as of Nov 12, 2026. Each program in the JSON file links to its announcement where one was found.
- **Program total is not a gift.** Each amount is the announced size of the whole program, shared by all its funders.
- **Two programs have no known amount.** They count toward partner numbers but not money totals.
- **Endowments exist for 23 of 80 partners** (FY23 assets under management or 2023–24 total assets). Nothing was estimated.
- **Years are announcement years**, not the years money moved.
- **Not a complete record.** Partnerships without a public announcement naming DDF are missing.

## Credits

Built with [D3.js](https://d3js.org/). Designed by me with help from Claude. See `how-claude-helped.html` for the full process. The storyline was improved after studying [another student's version](https://singhkulvinder.github.io/Data-Visualization---ddf-constellation/) of the same assignment.
