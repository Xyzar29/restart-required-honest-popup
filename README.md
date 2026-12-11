[![make.fun](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/Xyzar29/restart-required-honest-popup/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/Xyzar29/restart-required-honest-popup/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

# Restart Required to Update: The Honest One-Line Popup

A one-line entry for the [make.fun bounty](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7): the brutally honest "Restart Required to Install Updates" popup that lands mid-work.

`main.py` writes the popup line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). The line is 154 characters, inside the 199-character gate:

> Restart required. Your 40 unsaved tabs, the 3-hour report, and the password you never wrote down die in 10 minutes. Don't worry - the update will survive.

Run it locally with:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py && cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
