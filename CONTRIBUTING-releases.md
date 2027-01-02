# Release process

The release version lives in `VERSION`. A push to `main` that changes this file starts the GitHub Actions release workflow. If a release with that version already exists, the workflow skips it.

## Publish a release

1. Update `releases/basic.json` with the languages and design to include.
2. Check the package configuration with `python3 scripts/build-release.py --dry-run`.
3. Set `VERSION` to a new version, such as `0.3.0`.
4. Push the change to `main`, then check the run in Actions and the published assets in Releases.

The workflow publishes two text-clock ZIPs per language: `one-quote` contains one quote per minute and is smaller; `all-quotes` contains every available variant. It also publishes `literatureclock-koplugin-v<VERSION>.zip` and `SHA256SUMS` for all ZIP files. The website build reads `VERSION` and links to the matching plugin asset.

## Package size

GitHub documents a limit of 1,000 files per release and less than 2 GiB per file. Release assets are uploaded directly to GitHub Releases. GitHub Actions artifact storage has separate quotas and billing rules.

The workflow checks the size of each ZIP. Estimates depend on the selected languages and the actual quote data. Use the generated packages to inspect the final size before publishing when changing the default release configuration.

References: [GitHub Releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases) and [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions).
