"""Refresh release figures using the signed snapshot installed by Open Blockchain AML."""

import math
import sqlite3
from contextlib import closing
from datetime import date
from pathlib import Path

from src.database.label_snapshot import CHUNK_SIZE
from src.database.labels import DATABASE_PATH
from src.services.label_updates import RELEASES, load_manifest, update_labels

README = Path(__file__).resolve().parents[1] / "README.md"


def replace_section(text: str, name: str, content: str) -> str:
    start = f"<!-- {name}:start -->"
    end = f"<!-- {name}:end -->"
    if text.count(start) != 1 or text.count(end) != 1 or text.index(start) >= text.index(end):
        raise ValueError(f"Check the {name} markers in README.md.")
    return text.split(start)[0] + f"{start}\n{content}\n{end}" + text.split(end)[1]


def render_readme(text: str, snapshot: Path, manifest: dict) -> str:
    version = manifest["version"]
    tag = date.fromisoformat(version).strftime("v%Y.%m.%d")
    schema = manifest["schema_version"]
    counts = manifest["counts"]
    query = text.split("```sql\n", 1)[1].split("```", 1)[0]
    with closing(sqlite3.connect(snapshot.resolve().as_uri() + "?mode=ro", uri=True)) as db:
        db.execute("PRAGMA trusted_schema = OFF")
        metadata = dict(db.execute("SELECT key, value FROM metadata"))
        if metadata["data_version"] != version or metadata["schema_version"] != str(schema):
            raise ValueError("The installed snapshot and the signed release do not match.")
        records, chains, btc, eth, trx = db.execute("""
            SELECT COUNT(*), COUNT(DISTINCT chain),
                   SUM(chain = 'btc'), SUM(chain = 'eth'), SUM(chain = 'trx')
            FROM address_entries
        """).fetchone()
        entities, categories = db.execute("SELECT COUNT(*), COUNT(DISTINCT category_id) FROM entities").fetchone()
        if records != counts["addresses"] or entities != counts["entities"]:
            raise ValueError("The snapshot counts do not match the release manifest.")
        rows = db.execute(query).fetchall()

    archive = manifest["archive"]["size"]
    database = manifest["database"]["size"]
    space = math.ceil((archive + database + 64 * CHUNK_SIZE) / 1e9)
    summary = (
        "| Address records | Entities | Chain codes | Entity categories |\n"
        "| ---: | ---: | ---: | ---: |\n"
        f"| **{records:,}** | **{entities:,}** | **{chains:,}** | **{categories:,}** |\n\n"
        f"[{tag}]({RELEASES}/tag/{tag}) · SQLite schema v{schema} · "
        f"{archive / 1e9:.2f} GB compressed · {database / 1e9:.2f} GB unpacked\n\n"
        f"This snapshot includes **{btc:,} Bitcoin**, **{eth:,} Ethereum** and **{trx:,} TRON** records. "
        f"Allow **{space} GB** of free space for installation."
    )
    result = f"Result in {tag}\n\n"
    if rows:
        result += "| chain | entity | category | role |\n| --- | --- | --- | --- |"
        for row in rows:
            values = [str(value).replace("|", "&#124;").replace("\n", " ") for value in row]
            result += "\n| " + " | ".join(values) + " |"
    else:
        result += "No active record matched this address."
    text = replace_section(text, "release-summary", summary)
    return replace_section(text, "lookup-result", result)


if __name__ == "__main__":
    update_labels()
    manifest = load_manifest(f"{RELEASES}/latest/download", lambda: False)
    original = README.read_text(encoding="utf-8")
    updated = render_readme(original, DATABASE_PATH, manifest)
    if updated != original:
        README.write_text(updated, encoding="utf-8")
    print(f"Checked README.md against the signed release for {manifest['version']}.")
