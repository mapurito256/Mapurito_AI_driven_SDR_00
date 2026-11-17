---
name: dp-normative-sources
description: Catalogues and verifies the normative sources and obligations governing the project, searching the web when needed; loaded by define-problem, not invoked directly.
---

# dp-normative-sources

## Purpose

Catalogue the norms, regulations and technical sources that govern the project,
and confirm that every citation to a source is real and verifiable. No source
enters from memory.

## Inputs

- Sections 1 to 5 of `output/problem-definition.md` and `output/intake.md`.
- Web search, when the rules below call for it.
- `../../references/record-schema.md` for **Working files**, **Citation grammar** and **Provenance marks**.

## Procedure

1. Identify the normative sources named in the material.
2. Verify each exists: first in the material provided; if it is not there, search the web.
3. For each verified source, save its governing passage as `output/sources/SRC-nn.md` — this exact name is mandatory, because citation verification reads it — and record in section 6 its issuer, identifier, version or date, the concrete obligation that applies, and the mark `verified`.
4. If a source named in the material cannot be verified (it does not exist, is miscited, or cannot be found), record it in section 6 as an unverified source and raise an open question of type `normative` through `dp-gap-search`.
5. If the scope implies applicable obligations the client did not mention, search the web and present them as suggested obligations marked `suggested`, each with the reason you believe it applies — never as confirmed facts.
6. Where no source applies, record it explicitly in section 6: `No normative source identified for <topic>. If a regulation applies, include it.`
7. Run `dp-verify-citations` over section 6, against the source copies.
8. Run `dp-gap-search` in section mode over section 6.

Never cite a norm or regulation from memory. If you believe one applies, find
it on the web and confirm its issuer and identifier; if you cannot, do not cite
it — raise the question instead. An obligation whose answer is in a public
source is resolved by you and written as a `[R]` statement with its citation,
not as an open question.

## When to search the web

- The material names a norm and you need to confirm it exists and get its correct identifier.
- The scope covers a typically regulated domain (telecommunications, personal data, emissions, regulatory evidence) and the material does not mention the applicable regulations.
- An obligation in the material seems to derive from a norm it does not cite.

A valid source has an identifiable issuer (a regulator, standards body or
competent authority), a verifiable identifier, and content that was confirmed
on the web or provided by the client.

## Output

Section 6 written: verified sources with their obligation and a saved
`output/sources/SRC-nn.md` each, unverified sources each with a `normative`
open question, and suggested obligations marked `suggested`.

## Exit condition

Every source named in the material is verified or marked unverified with an
open question, every saved source copy is named `output/sources/SRC-nn.md`, and
`dp-verify-citations` over section 6 is `GREEN`.

## If it fails

If a source citation fails, correct it as `dp-verify-citations` directs; if the
source cannot be confirmed, mark it unverified and raise the `normative`
question rather than keeping an unconfirmed citation. Never present a
memory-cited norm as verified.
