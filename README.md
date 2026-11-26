# One Line of Earned Pride

[![make.fun](https://make.fun/badge/u-mang-one-line-of-earned-pride-a0138557.svg)](https://make.fun/c/u-mang-one-line-of-earned-pride-a0138557)
[![Rank](https://make.fun/badge/u-mang-one-line-of-earned-pride-a0138557/intan151/makefun-earned-pride-01/rank.svg)](https://make.fun/c/u-mang-one-line-of-earned-pride-a0138557)
[![Reward](https://make.fun/badge/u-mang-one-line-of-earned-pride-a0138557/intan151/makefun-earned-pride-01/reward.svg)](https://make.fun/c/u-mang-one-line-of-earned-pride-a0138557)

Entry for the [One Line of Earned Pride](https://make.fun/c/u-mang-one-line-of-earned-pride-a0138557) bounty on [make.fun](https://make.fun): one line, 1 to 240 characters, that gives the judge a quiet, earned moment of pride for someone in a scene.

## The line

> The boy who carried water up three flights every morning for his grandmother finally heard her tell the neighbour, 'He never once complained,' and climbed the last flight with the bucket suddenly lighter in his hand.

## How it works

`main.py` deterministically writes that single line (216 characters) to `/output/entry.txt`, then self-checks that the file on disk is byte-for-byte the entry text and within the 1–240 character gate.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
