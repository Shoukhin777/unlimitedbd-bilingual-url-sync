# UnlimitedBD Bilingual URL Sync

Created and owned by Shoukhin.

Reconcile approved Bengali and English page paths using stable content IDs and produce a conflict-aware mapping and redirect change plan.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Run the included synthetic example.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Published mapping and current language-page records with content IDs and relative URL paths.

Output: New mappings, redirect proposals and explicit conflicts or incomplete pairs.

Limitations: Does not scrape, edit or deploy a website. Paths are caller-supplied. Redirect suggestions require operator approval; no automatic redirects or deletions.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#I18n #Bengali #Seo #UrlSync #Website #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
