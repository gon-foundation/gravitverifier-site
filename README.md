# Gravit Verifier website

Source of https://gravitverifier.space: the pages in 22 languages, the API documentation, and the in-browser sandbox that runs the Gravit Verifier with Pyodide.

## Layout

- `index.html`, `<lang>/`: the site pages; `docs/`: API documentation; `contact/`: contact page.
- `evidence/`, `de/evidence/`, `fr/evidence/`, `it/evidence/`: the chapter on the gap between claim and evidence, built by `tools/make_evidence_page.py` from `tools/evidence_texts.json` and the shell of the start pages.
- `sandbox/`: the in-browser verifier. `sandbox/bundle.json` holds the verifier sources at a pinned release tag, with a SHA-256 for every file, so anyone can compare it with https://github.com/gon-foundation/verifier.
- `tools/make_sandbox_bundle.py`: builds `sandbox/bundle.json` from a verifier checkout:

```bash
python3 tools/make_sandbox_bundle.py /path/to/verifier v0.12.0
```

- `api/index.php`, `api/openapi.json`: the public router and the OpenAPI description of the hosted API. The service library it loads (`verifier-service`) is published at https://github.com/gon-foundation/gravit-verifier-service; keys and data stay on the server, outside this repository.
- `waitlist.php`, `confirm.php`, `key.php`, `waitlist_lib.php`: the free API key form. Addresses people enter are stored on the server outside the web root and are never in this repository.

## Check it yourself

Open the sandbox, press the self test: it runs the golden vectors of the pinned release in your browser. Release v0.12.0: 65 of 65.

## Licence

Apache-2.0, see LICENSE and NOTICE.
