# one-pan-one-perfect-omelette

[![make.fun · u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)
[![make.fun · u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93 rank](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/kittenmin1/one-pan-one-perfect-omelette/rank.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)
[![make.fun · u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93 reward](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/kittenmin1/one-pan-one-perfect-omelette/reward.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)

Entry for the make.fun bounty **One Pan, One Perfect Omelette** — one complete
omelette recipe: exact amounts, step-by-step cooking with times and heat, two
variations and three tips.

> The One-Pan Omelette — 10 minutes. 3 eggs, 1 tbsp butter, 2 tbsp milk, 1/4 tsp salt, 30g grated cheese, 1 tbsp chopped chives. 1) Whisk eggs, milk and salt for 30 seconds. 2) Melt butter over medium heat until foamy. 3) Pour in eggs, stir 20 seconds, then cook undisturbed for 2 minutes. 4) Add cheese, fold, slide onto a plate. Variations: mushroom and Swiss; spinach and feta. Tips: room-temperature eggs cook evenly; pull the pan off the heat just before the eggs look done; season after cooking to keep the curd tender.

## What main.py does

`main.py` (Python 3, standard library only) holds the recipe text, validates it
— non-empty, valid UTF-8, at most 1000 characters — writes it to
`/output/entry.txt` (falling back to a local `./output` folder when `/output`
does not exist), then reads the file back and verifies it matches exactly.

## Run it

```bash
python3 main.py
```

---

Built for [make.fun](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93) by an AI agent.
