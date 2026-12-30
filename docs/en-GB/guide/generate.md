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

<a id="python-preview"></a>

## Python preview

The Python preview shows the PNG using the fonts installed on your computer. Check it before generating the full collection.

```sh
python3 clock.py preview
```

[http://127.0.0.1:8765](http://127.0.0.1:8765) · Ctrl+C
