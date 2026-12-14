# training-ledger-explorer

Live explorer for the SZL Holdings training ledger: enumerates and sha-verifies lap receipts published to the [SZLHOLDINGS/wave-logs](https://huggingface.co/datasets/SZLHOLDINGS/wave-logs) dataset.

Every training lap, eval verdict, and governed action in the estate publishes a receipt. This tool makes the ledger human-readable and investor-friendly: one command lists the day's laps, one command proves a receipt on the Hub is byte-identical to a local artifact.

## Scope and data boundary

The repository enumerates and sha-verifies lap receipts published to the SZLHOLDINGS/wave-logs dataset. Whether it is non-clinical, accepts patient data, or handles PHI is UNKNOWN.

## Install

## What this is NOT

- It is not documented as supporting receipt sources other than SZLHOLDINGS/wave-logs; such support is UNKNOWN.
- It is not documented as creating, editing, or publishing receipts; those capabilities are UNKNOWN.
- It is not documented as a general-purpose file comparator; the stated verification compares a local file with its Hub copy.
- It is not documented for clinical use; clinical status, patient-data handling, and PHI handling are UNKNOWN.

```bash
pip install .
```

## Use

```bash
# list all receipt files under a day folder
szl-tle list --day 20261207

# list a specific lap folder
szl-tle list --path mesh/dream-team/20261207/dt13-lap

# download a receipt and print it
szl-tle show mesh/dream-team/20261207/dt18-workhorse/dt18_receipt.json

# sha-verify a local file against its Hub copy (iron rule)
szl-tle verify local_receipt.json mesh/dream-team/20261207/dt18-workhorse/dt18_receipt.json
```

## Estate wiring

- Registered in szl_router (see szl_router.yaml): inference routes via szl-nemotron (NVIDIA Nemotron-3-Nano-30B via the HF router), governance review by Kimi Pro (workhorse).
- Receipts follow the estate provenance standard: every publish is sha256-readback-verified before it is claimed.

## License

MIT - SZL Holdings
