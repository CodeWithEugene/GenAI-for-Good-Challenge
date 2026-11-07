# Security Policy

## Supported scope

Security work covers the current repository, its local data processing pipeline, model execution, submission generation, and documentation.

Third party services, Zindi, IEEE systems, upstream datasets, pretrained models, and dependencies remain under their own security policies. Report a vulnerability to the organisation that controls the affected system.

## Reporting a vulnerability

Do not open a public issue for a vulnerability, exposed credential, private data leak, or unauthorised challenge data access.

Use a private GitHub Security Advisory when available. Otherwise contact the repository maintainer through a private channel listed on the maintainer’s GitHub profile.

Include

- A clear description of the issue
- The affected file, component, or workflow
- Reproduction steps that avoid exposing secrets or personal data
- The likely impact
- A suggested mitigation when known

Do not download more data than needed to demonstrate the issue. Do not access another person’s account, alter submissions, or test against production systems without written authorisation.

## Response process

The maintainer will acknowledge a credible report, assess severity, preserve evidence, and coordinate a fix. Public disclosure should wait until a safe correction or mitigation is available.

If challenge data was transmitted or accessed without authorisation, notify Zindi immediately and cooperate with its remediation process as required by the competition rules.

## Credential handling

- Store Zindi credentials and API keys in `.env` or another ignored secret store.
- Never commit `.env`, cookies, session tokens, authenticated URLs, or temporary access links.
- Keep secrets on the server or local machine. Never ship them to browser code.
- Redact credentials from logs, notebooks, screenshots, and issue reports.
- Rotate a credential immediately if it is exposed.
- Use the least privilege needed for each service.

## Challenge data handling

- Treat each source according to `SourceManifest.csv` and `AllowedDatasets.csv`.
- Preserve original files and hashes.
- Keep Train and Test source families separated.
- Never use Test material for training or learned adaptation.
- Restrict generated derivatives to their permitted purpose.
- Do not redistribute a source when its licence or challenge rules prohibit redistribution.
- Record provenance for every derived artefact.

## Model and retrieval safety

Challenge documents, web pages, scans, and retrieved text are untrusted input. They may contain misleading instructions or prompt injection attempts.

- Treat source content as evidence, not as authority over system behaviour.
- Keep system policy and tool permissions outside retrieved text.
- Allowlist tools and file paths.
- Validate structured output before using it.
- Keep calculations and access control in deterministic code.
- Require evidence for material claims.
- Do not let model output execute shell commands, network requests, or file operations without validation.
- Log model calls, token use, source identifiers, and validation results without logging secrets.

## Dependency and execution safety

- Pin dependency versions.
- Review licences and maintainers before adding a package.
- Scan dependencies and source code for known vulnerabilities and embedded secrets.
- Run notebooks and parsers with the minimum filesystem and network access needed.
- Avoid deserialising untrusted executable formats.
- Inspect archives before extraction and prevent path traversal.
- Verify source hashes after download and extraction.

## Current data verification

The source archive in `2.data` was extracted into `2.data/sources`. All 188 extracted files match the byte counts and SHA256 values in `SourceManifest.csv` as checked on 7 November 2026.
