# Generate images

## Generate with the base design

To generate images with the default design, run this command in the project folder. It creates one image per minute for the selected language inside images/.

Generation opens one temporary sample in your browser and prints its file path. Press Enter to continue; enter n to cancel and remove the sample. Use --no-review to skip this step.

```sh
python3 clock.py generate --locales en-GB
```

## Optional · Customise the design

[Design your clock](/en-GB/design-your-clock)

Choose a design in the showcase and copy the command. It generates one image per minute and language.

<a id="interactive-preview"></a>

## Interactive local preview

Alongside the quick sample in `generate`, `python3 clock.py preview` opens an interactive local preview for trying settings and viewing the actual PNG.

```sh
python3 clock.py preview
```

[http://127.0.0.1:8765](http://127.0.0.1:8765) · Ctrl+C
