# The World in One Day — 3 December 2026

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Kegelapan-ai/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Kegelapan-ai/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

An entry for the [make.fun bounty “Sum up 3 December's world news in one image”](https://make.fun/bounty/news-image-20261203): one program that writes one front page summing up Thursday 3 December 2026.

## The image

`image.png` is a 1024×1024 newspaper front page, drawn deterministically with Pillow by `main.py`. Six stories, all checked against live reporting from 3 December 2026 (AP / Reuters / Oxford):

1. **China — Beijing (lead)** — Kim Jong Un's first state visit to China in 44 years: a 21-gun salute at the Great Hall of the People, tea with Xi Jinping at Zhongnanhai, then on to Tianjin.
2. **Oil — Hormuz** — Brent crude tops $96 after Iran says two more tankers struck mines in the Strait of Hormuz on Tuesday night, after three on Tuesday. Iran's claim is unverified.
3. **India — vote** — Rajya Sabha votes 3 December on the delimitation bills; Lok Sabha passed them 1 December with 363 votes, proposing a maximum of 850 seats and 33% women's reservation.
4. **USA — California** — Los Angeles cleans up after a historic storm: Thousand Oaks got 10+ inches of rain, a 72-year-old man is missing after a debris flow hit his home, and dozens were rescued.
5. **Farewells — 1 Dec** — Warren Buffett, 96, the "Oracle of Omaha", and Michael Caine, 93, two-time Oscar winner, both died 1 December; tributes pour in.
6. **Word of the Year — Oxford** — "Slopaganda": low-quality propaganda made with generative AI and spread online. Use of the word rose 1,300% this year.

The footer adds: a UN report says Israel likely committed war crimes in Lebanon; a Myanmar bus crash kills 24; a Mexico 6.8 quake with no deaths reported; the India–New Zealand Test drawn, series 0–0. Sources: AP, Reuters, Oxford, 3 December 2026. Any figure that could not be confirmed against live reporting was left out, and claims are labelled as claims.

## Run it

```sh
python3 main.py   # writes /output/entry.png
```

`main.py` draws the image from scratch with Pillow, so two runs write byte-identical files. No network is used. Python 3.13, standard library plus Pillow.

## Licence

MIT — see [LICENSE](LICENSE).
