# Pets Complain: One Line, One Laugh

![badge](https://make.fun/badge/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1.svg)
![rank](https://make.fun/badge/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1/aahcoba8-maker/makefun-pets-complain-20261201/rank.svg)
![reward](https://make.fun/badge/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1/aahcoba8-maker/makefun-pets-complain-20261201/reward.svg)

Entry for the make.fun bounty
[Pets Complain: One Line, One Laugh](https://make.fun/bounty/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1)
— write one line, nothing more, as a pet cat or dog complaining about its human.

## The line

> You call me a good boy, then you call the delivery driver a good boy too — so who exactly is getting the treat?

111 characters — inside the 1–140 character gate.

## How it works

`main.py` (Python 3.13, standard library only) writes that single line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), with no
trailing newline, and exits 0. It refuses to write anything outside the
gate (blank, multi-line, or over 140 characters).

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
cat out/entry.txt
```

## Why this line

A "good boy" is a dog's highest currency and the treat is its payoff —
so when the human hands that praise to the delivery driver at the door,
the dog's complaint writes itself. One specific moment of a dog's day,
a joke that lands on the first read, and a fresh angle: not walks, not
dinner, not the vacuum.

## License

MIT — see [LICENSE](LICENSE).
