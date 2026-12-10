# LEADERS-STUDY: training-ledger-explorer (tranche t13, 2026-12-10)

Status: PROPOSE-ONLY research card. This file is a study proposal, not an approved plan and not an implementation. Nothing here authorizes any change to this repository. Merge or close is an owner decision. Scope: public-surface study (GitHub + published standards). Detection rule: every technique carries a source + an applicability test. Unverifiable claims are marked unverified and are not adopted.

## Repository under study (measured 2026-12-10)

training-ledger-explorer: live explorer for the SZL Holdings training ledger. Self-labels (verbatim, requester-supplied from the README): "Live explorer for the SZL Holdings training ledger: enumerates and sha-verifies lap receipts published to the SZLHOLDINGS/wave-logs dataset. Every training lap, eval verdict, and governed action in the estate publishes a receipt. This tool makes the ledger human-r..." (quote truncated at capture, truncation disclosed). Substantive tool, not a mere Space mirror: package + tests + pyproject + szl_router.yaml present. No docs/ existed at qualification time (fresh raw root listing 2026-12-10: .github, .gitignore, LICENSE, README.md, pyproject.toml, szl_router.yaml, szl_training_ledger_explorer, tests); no study of any name existed; 0 open PRs (raw: {"result":[]}).

## Domain leaders (receipt-ledger verification / human-readable provenance)

L1. IETF RATS Attested Inference Receipt (AIR), COSE/CWT profile. Source: https://datatracker.ietf.org/doc/html/draft-tsyrulnikov-rats-attested-inference-receipt-00 (estate round-2 pack). Absorb candidate: align the explorer's sha-verify path to an AIR-shaped profile WITHOUT weakening deny-first semantics. Test: negative conformance vectors per defect class - the verifier rejects every mutated receipt class; AIR profile fields map one-to-one and every unmapped field fails closed.
L2. DSSE PAE byte-stability. Source: https://github.com/secure-systems-lab/dsse/blob/master/protocol.md (estate round-2 pack). Absorb candidate: canonical-bytes sha-verify of ledger entries so the human-readable view and the hash check land on the same frozen bytes. Test: byte-identical re-serialization of every rendered entry.
W1. (watch only) Raucle Provenance Receipt v1. Source: https://cloud.raucle.com/spec/provenance/v1/ (estate round-2 pack, unverified depth). Watch reason: spec page unverified by this study; applicability test unrunnable until independently read; not adopted.

## UNAPPROVED absorb candidates (none approved by this card)

A1. AIR-profile alignment with negative conformance vectors (L1). A2. Canonical-bytes entry rendering (L2). A3. (watch) Raucle Receipt v1, pending independent spec verification.

## Honest gaps

The explorer's enumeration completeness over the full wave-logs tree is a README claim, not re-crawled by this study. Upstream IETF drafts are internet-drafts, not ratified standards; alignment is semantic, not conformance. Energy/carbon: UNAVAILABLE (not measured). This study is UNSIGNED and is not an authorization artifact, not a merge approval. Observations are same-day and can drift; re-verify before any use.

## Doctrine preserves

Fail-closed stays the default; deny-first must not be weakened by any absorb. MEASURED-only claims. NO_RANKING. Research pilot only; this card creates no obligation and no deadline.
