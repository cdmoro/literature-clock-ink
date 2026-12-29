# Getting started

The generator produces images locally on macOS. The documentation site lets you explore designs and copy commands.

## Prepare the environment

1. Install Python 3.9 or later and the Xcode command-line tools for Swift and AppKit.
2. Open a terminal in the project root.
3. Create an environment and install Pillow.

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

## Preview and generate

Open the [Design your clock](/en/design-your-clock), select your options and copy the command. For a sample with the default settings

```sh
python3 clock.py sample --out sample-images
```

To generate one language

```sh
python3 clock.py generate --locales en-US
```

To rotate languages

```sh
python3 clock.py generate --locales en-US ja-JP el-GR --mode rotate
```

The output is in `images/`, under a directory named for the design fingerprint. Each language has 1,440 files named `HHMM.png`. The manifest records the selection and file pattern. A numeric time is used when no eligible quote exists.


[Python preview](/en/guide/preview)
