# SnowmanWaitingForCoffee

[![make.fun competition](https://make.fun/badge/u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588.svg)](https://make.fun/c/u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588)
[![rank](https://make.fun/badge/u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588/nonicon/SnowmanWaitingForCoffee/rank.svg)](https://make.fun/c/u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588)
[![reward](https://make.fun/badge/u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588/nonicon/SnowmanWaitingForCoffee/reward.svg)](https://make.fun/c/u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588)

One square 1024x1024 picture for the make.fun bounty "One Image: A
Snowman Waiting in Line for Hot Coffee".

## The picture

A cheerful snowman in a red scarf and a holly-trimmed top hat waits
patiently at the back of a coffee-shop queue, his empty mug held ready
in both twig hands, a melt drip on his belly and a puddle at his base. Ahead of him two
bundled-up customers stand between brass stanchions and a red velvet
rope, and at the wooden counter a barista hands over a steaming cup
under a "HOT COFFEE" sign. The joke lands in one glance: a creature
made of snow, politely queuing for the one drink that could melt him.

## How it runs

`main.py` is standard-library only. It verifies that the shipped
`entry.png` is a 1024x1024 PNG of at most 1 MiB (parsing the IHDR
chunk with `struct`), then copies its bytes to `/output/entry.png`
(or `$OUTPUT_DIR/entry.png` when that variable is set), cleaning only
the output directory's contents so a mounted `/output` stays intact.

```sh
python3 -P -s main.py
```
