"""Prepare a disposable P-06 workbook without rewriting its source/formula parts.

The added legacy policy sheet avoids a file-chooser dependency during native
acceptance. An explicitly supplied sideload seed may provide its existing pane.
This tool does not register an add-in, open Excel, or establish native evidence.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from finassert.excel import policy_sheet_rows
from finassert.policy import load_policy

MAIN = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
RELS = "http://schemas.openxmlformats.org/package/2006/relationships"
OFFICE = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
TYPES = "http://schemas.openxmlformats.org/package/2006/content-types"
PANE = "http://schemas.microsoft.com/office/2011/relationships/webextensiontaskpanes"


def _xml(element: ET.Element) -> bytes:
    return ET.tostring(element, encoding="utf-8", xml_declaration=True)


def prepare(output: Path, source: Path, policy: Path, sideload_seed: Path | None = None) -> dict:
    """Add only a policy sheet and optional explicitly selected pane parts."""
    inputs = [source, policy, *([sideload_seed] if sideload_seed else [])]
    if output.resolve() in {item.resolve() for item in inputs}:
        raise ValueError("The disposable output must not replace an input or sideload seed")
    if output.exists():
        raise ValueError("Choose a new disposable output; an existing file cannot be replaced")
    policy_text = policy.read_text(encoding="utf-8")
    parsed_policy = load_policy(policy)
    source_bytes = source.read_bytes()
    with ZipFile(source) as archive:
        parts = {name: archive.read(name) for name in archive.namelist()}
    workbook = ET.fromstring(parts["xl/workbook.xml"])
    sheets = workbook.find(f"{{{MAIN}}}sheets")
    if sheets is None or "Audit input" not in {sheet.get("name") for sheet in sheets}:
        raise ValueError("Supply the worked performance workbook with its Audit input sheet")
    if "finassert policy" in {sheet.get("name") for sheet in sheets}:
        raise ValueError("The input already contains a finassert policy sheet")
    relationships = ET.fromstring(parts["xl/_rels/workbook.xml.rels"])
    types = ET.fromstring(parts["[Content_Types].xml"])
    sheet_id = max(int(sheet.get("sheetId", "0")) for sheet in sheets) + 1
    sheet_part = f"xl/worksheets/sheet{sheet_id}.xml"
    relationship_id = "rIdFinassertAcceptancePolicy"
    if sheet_part in parts or relationship_id in {item.get("Id") for item in relationships}:
        raise ValueError("Acceptance policy part or relationship would collide with input")
    ET.SubElement(
        sheets,
        f"{{{MAIN}}}sheet",
        {"name": "finassert policy", "sheetId": str(sheet_id), f"{{{OFFICE}}}id": relationship_id},
    )
    ET.SubElement(
        relationships,
        f"{{{RELS}}}Relationship",
        {
            "Id": relationship_id,
            "Type": OFFICE + "/worksheet",
            "Target": f"worksheets/sheet{sheet_id}.xml",
        },
    )
    ET.SubElement(
        types,
        f"{{{TYPES}}}Override",
        {
            "PartName": "/" + sheet_part,
            "ContentType": (
                "application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"
            ),
        },
    )
    sheet = ET.Element(f"{{{MAIN}}}worksheet")
    data = ET.SubElement(sheet, f"{{{MAIN}}}sheetData")
    for index, values in enumerate(policy_sheet_rows(policy_text), 1):
        row = ET.SubElement(data, f"{{{MAIN}}}row", {"r": str(index)})
        cell = ET.SubElement(row, f"{{{MAIN}}}c", {"r": f"A{index}", "t": "inlineStr"})
        inline = ET.SubElement(cell, f"{{{MAIN}}}is")
        text = ET.SubElement(
            inline, f"{{{MAIN}}}t", {"{http://www.w3.org/XML/1998/namespace}space": "preserve"}
        )
        text.text = str(values[0])
    parts[sheet_part] = _xml(sheet)
    pane_parts = {}
    if sideload_seed is not None:
        with ZipFile(sideload_seed) as seed:
            pane_parts = {
                name: seed.read(name)
                for name in seed.namelist()
                if name.startswith("xl/webextensions/") and not name.endswith("/")
            }
            root_rels = ET.fromstring(seed.read("_rels/.rels"))
            panes = [item for item in root_rels if item.get("Type") == PANE]
            if len(panes) != 1 or panes[0].get("Target", "").lstrip("/") not in pane_parts:
                raise ValueError("Supply a sideload seed with one valid task-pane relationship")
            overrides = [
                item
                for item in ET.fromstring(seed.read("[Content_Types].xml"))
                if item.get("PartName", "").lstrip("/") in pane_parts
            ]
            if not any(
                item.get("ContentType") == "application/vnd.ms-office.webextension+xml"
                for item in overrides
            ):
                raise ValueError("Sideload seed has no web-extension content type")
        if set(pane_parts) & set(parts):
            raise ValueError("The source already contains conflicting web-extension parts")
        root_rels = ET.fromstring(parts["_rels/.rels"])
        if any(item.get("Type") == PANE for item in root_rels):
            raise ValueError("The source already contains a task-pane relationship")
        relation = copy.deepcopy(panes[0])
        relation.set("Id", "rIdFinassertAcceptancePane")
        if relation.get("Id") in {item.get("Id") for item in root_rels}:
            raise ValueError("Acceptance pane relationship would collide with input")
        root_rels.append(relation)
        parts["_rels/.rels"] = _xml(root_rels)
        types.extend(copy.deepcopy(overrides))
        parts.update(pane_parts)
    parts["xl/workbook.xml"] = _xml(workbook)
    parts["xl/_rels/workbook.xml.rels"] = _xml(relationships)
    parts["[Content_Types].xml"] = _xml(types)
    output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output, "x", compression=ZIP_DEFLATED) as archive:
        for name, content in parts.items():
            archive.writestr(name, content)
    return {
        "status": "PREPARED_ONLY_NOT_NATIVE_ACCEPTANCE",
        "source_sha256": hashlib.sha256(source_bytes).hexdigest(),
        "policy_sha256": hashlib.sha256(policy.read_bytes()).hexdigest(),
        "policy_digest": parsed_policy.digest,
        "output_sha256": hashlib.sha256(output.read_bytes()).hexdigest(),
        "preserved_source_parts": (
            "Source sheet/table/style/shared-string/formula/cache parts are byte-identical"
        ),
        "added_policy_sheet": "finassert policy",
        "sideload_seed_sha256": hashlib.sha256(sideload_seed.read_bytes()).hexdigest()
        if sideload_seed
        else None,
        "pane_parts_sha256": {
            name: hashlib.sha256(content).hexdigest() for name, content in pane_parts.items()
        },
        "source": "'Audit input'!A5:K17",
        "seeded_correction": "E15: 0.071520150601 to 0.061520150601",
    }


def main() -> None:
    """Prepare only the explicitly selected disposable acceptance workbook."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--policy", type=Path, required=True)
    parser.add_argument("--sideload-seed", type=Path)
    args = parser.parse_args()
    print(json.dumps(prepare(args.output, args.source, args.policy, args.sideload_seed), indent=2))


if __name__ == "__main__":
    main()
