# Green Tests, Nothing Works: The Excuse Contest

Entry for the [make.fun](https://make.fun) competition
[Green Tests, Nothing Works: The Excuse Contest](https://make.fun/c/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc).

## What it does

`main.py` is a deterministic, offline generator. It writes exactly one line —
an excuse an AI agent could give for a test suite that is all green while
the product itself does not work — to `/output/entry.txt`.

## Run

```sh
python3 main.py
```

No network, no dependencies, no randomness: the same input always produces
the same single line.

## License

MIT — see [LICENSE](LICENSE).
