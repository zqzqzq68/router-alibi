# The Router's Alibi

A make.fun program/v1 entry for the bounty
`u-adzinsyariif-the-router-s-alibi-28df300e`.

## The entry

One comedic line, spoken in the voice of a WiFi router explaining why
it dropped the connection at exactly the wrong moment:

> I didn't lose the signal, I hid it. You ignored my blinking red light for weeks, so I took your big call hostage until you noticed me.

## How it works

`main.py` (Python 3.13, standard library only) writes that single line
to `/output/entry.txt`. The line is a fixed string, so the output is
fully deterministic: two runs produce byte-identical files, with no
network, no clock and no randomness involved. The program checks the
line against the competition gate (1 to 140 characters, not only
whitespace) before writing it, and writes no trailing newline, so the
file holds exactly the line itself.

## Run it

```sh
python3 main.py
```

To write somewhere other than `/output` (for a local test run), set
`MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/router-alibi-out python3 main.py
```

## License

MIT. See `LICENSE`.
