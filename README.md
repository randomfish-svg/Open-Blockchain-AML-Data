# Open Blockchain AML Data

**Blockchain address labels for local research, wallet screening and transaction analysis.** Look up the entity, category and role associated with an address using SQLite. Once downloaded, the database works offline.

[Download the latest release](https://github.com/randomfish-svg/Open-Blockchain-AML-Data/releases/latest) · [Look up an address](#look-up-an-address) · [Explore the AML app](https://github.com/randomfish-svg/Open-Blockchain-AML) · [Attribution](ATTRIBUTION.md)

## Dataset at a glance

<!-- release-summary:start -->
| Address records | Entities | Chain codes | Entity categories |
| ---: | ---: | ---: | ---: |
| **101,149,135** | **458** | **76** | **12** |

[v2026.12.30](https://github.com/randomfish-svg/Open-Blockchain-AML-Data/releases/tag/v2026.12.30) · SQLite schema v5 · 3.10 GB compressed · 5.55 GB unpacked

This snapshot includes **87,898,765 Bitcoin**, **9,619,287 Ethereum** and **2,787,281 TRON** records. Allow **9 GB** of free space for installation.
<!-- release-summary:end -->

Each record links an address and chain code to an entity. The same address can appear on multiple chains or have more than one attribution.

> [!IMPORTANT]
> Some labels come from address clustering. A cluster match is an estimate of association. It cannot establish ownership, illegal activity or sanctions status on its own. Review the source and supporting evidence before drawing conclusions.

## Get the database

The SQLite snapshots live in [GitHub Releases](https://github.com/randomfish-svg/Open-Blockchain-AML-Data/releases). Cloning this repository gives you the documentation and license.

### Automatic installation

If you use [Open Blockchain AML](https://github.com/randomfish-svg/Open-Blockchain-AML#quick-start), start the desktop app or local API. Both install wallet labels on first launch and check for updates on subsequent launches.

For a **database-only download**, run the same installer from the application repository. These commands use Git and Python 3.14 on Linux or macOS.

```bash
git clone https://github.com/randomfish-svg/Open-Blockchain-AML.git
cd Open-Blockchain-AML
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install -r src/api/requirements.txt
python -c "from src.services.label_updates import update_labels; update_labels()"
```

The installer verifies the signed manifest, checks the downloaded parts and validates the SQLite database before installing `data/databases/labels.db`. The command exits when finished. Run it again from the same environment to check for updates.

### Release files

| File | Purpose |
| --- | --- |
| [`manifest.json`](https://github.com/randomfish-svg/Open-Blockchain-AML-Data/releases/latest/download/manifest.json) | Release version, schema, record counts, file sizes and SHA-256 checksums |
| [`manifest.sig`](https://github.com/randomfish-svg/Open-Blockchain-AML-Data/releases/latest/download/manifest.sig) | Ed25519 signature checked by the [installer](https://github.com/randomfish-svg/Open-Blockchain-AML/blob/main/src/services/label_updates.py) |
| `labels.db.zst.001`, `.002`, … | Ordered parts of one Zstandard archive |

For manual installation, download every numbered part from the same release. Verify the manifest signature and part checksums, concatenate the parts in numeric order, then decompress the combined archive. Check the SHA-256 of `labels.db` against `database.sha256`. Keep the installed file unchanged so automatic updates can verify it.

## Look up an address

Open `data/databases/labels.db` with a SQLite client. Use the `addresses` view for lookups. This example looks for an active Ethereum record by chain and address.

```sql
SELECT a.chain, e.name AS entity, c.name AS category, a.role
FROM addresses AS a
JOIN entities AS e ON e.id = a.entity_id
JOIN categories AS c ON c.id = e.category_id
WHERE a.chain = 'eth'
  AND a.address = '0x28c6c06298d514db089934071355e5743bf21d60'
  AND a.is_active = 1;
```

<!-- lookup-result:start -->
Result in v2026.12.30

| chain | entity | category | role |
| --- | --- | --- | --- |
| eth | binance | exchange | hot |
<!-- lookup-result:end -->

Use lowercase for EVM addresses and preserve the case of Bitcoin Base58 addresses. The query above uses an exact chain match. The [application lookup](https://github.com/randomfish-svg/Open-Blockchain-AML/blob/main/src/services/labels.py) also considers records explicitly marked `is_evm_shared` when an exact EVM match is missing.

## Reading the data

| SQLite object | What it contains |
| --- | --- |
| `addresses` | Chain, address, entity ID, role, active status, EVM sharing flag and source ID |
| `entities` and `categories` | Entity names and classifications such as exchange, mining pool or mixer |
| `entity_tags` and `tags` | Additional labels assigned to an entity and optional default risk scores |
| `sources` | Source names and references where available |
| `metadata` | Installed data version, schema version and release notice |

A role such as `hot` describes how an address is used. A category such as `exchange` describes the entity. Default scores are screening rules. A missing label or score gives no assurance that an address is safe.

The [AML engine](https://github.com/randomfish-svg/Open-Blockchain-AML#risk-scores) handles transaction history, first-hop analysis and separate sanctions-list checks. Its supported networks cover a subset of the chain codes in the dataset.

## Corrections and reuse

[Report a label issue](https://github.com/randomfish-svg/Open-Blockchain-AML-Data/issues/new) with the release version, chain code, public address, disputed label and supporting public evidence. Keep private keys, seed phrases and personal information out of public issues.

CitrusAML publishes its original contributions under [CC BY 4.0](LICENSE). See [attribution guidance](ATTRIBUTION.md) for suggested credit and how to identify modifications. Third-party data retains its own terms. Source notices appear in the [release notes](https://github.com/randomfish-svg/Open-Blockchain-AML-Data/releases).
