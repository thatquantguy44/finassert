"""Fixture controls only. These checks cannot establish native Excel acceptance."""

import importlib.util
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

import pytest

pytest.importorskip("openpyxl")
from openpyxl import load_workbook

from finassert.excel import policy_text_from_rows
from finassert.loaders import load_input
from finassert.policy import load_policy, parse_policy_text

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "examples/monthly-performance/monthly-performance-audit.xlsx"
POLICY = ROOT / "examples/monthly-performance/policy.yml"
SEED = ROOT / "specs/0016/artifacts/e06-filtered-1904-input.xlsx"


def tool():
    location = ROOT / "specs/0020/artifacts/prepare_p06_fixture.py"
    spec = importlib.util.spec_from_file_location("prepare_p06_fixture", location)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.mark.parametrize("with_pane", [False, True])
def test_p06_preserves_source_parts_cached_values_and_seeded_failure(tmp_path, with_pane):
    output = tmp_path / "native.xlsx"
    source_before, seed_before = SOURCE.read_bytes(), SEED.read_bytes()
    metadata = tool().prepare(output, SOURCE, POLICY, SEED if with_pane else None)
    assert metadata["status"] == "PREPARED_ONLY_NOT_NATIVE_ACCEPTANCE"
    assert SOURCE.read_bytes() == source_before and SEED.read_bytes() == seed_before
    allowed_changes = {"xl/workbook.xml", "xl/_rels/workbook.xml.rels", "[Content_Types].xml"}
    if with_pane:
        allowed_changes.add("_rels/.rels")
    with ZipFile(SOURCE) as source, ZipFile(output) as actual:
        for name in set(source.namelist()) - allowed_changes:
            assert actual.read(name) == source.read(name), name
        if with_pane:
            with ZipFile(SEED) as seed:
                for name in metadata["pane_parts_sha256"]:
                    assert actual.read(name) == seed.read(name)
            relations = ET.fromstring(actual.read("_rels/.rels"))
            assert (
                sum(item.get("Type", "").endswith("/webextensiontaskpanes") for item in relations)
                == 1
            )
    book = load_workbook(output, data_only=False)
    assert book.sheetnames == [
        "Summary",
        "Assumptions",
        "Reference",
        "Audit input",
        "finassert policy",
    ]
    assert book["Audit input"]["E15"].value == pytest.approx(0.071520150601)
    assert book["Audit input"].tables["MonthlyPerformanceAuditInput"].ref == "A5:K17"
    yaml = policy_text_from_rows(list(book["finassert policy"].values))
    assert (
        parse_policy_text(yaml, format="yaml").digest
        == load_policy(POLICY).digest
        == metadata["policy_digest"]
    )
    book.close()
    data = load_input(output, format="xlsx", sheet="Audit input", header_row=5, max_row=17)
    report = load_policy(POLICY).check(data)
    assert not report.passed
    assert report.results[0].observed["comparison_count"] == 24
    findings = report.results[0].diagnostics[1].observations
    assert len(findings) == 1 and findings[0]["source_row"] == "src-2024-06"


def test_p06_rejects_overwriting_source_or_existing_output(tmp_path):
    original = SOURCE.read_bytes()
    with pytest.raises(ValueError, match="must not replace an input"):
        tool().prepare(SOURCE, SOURCE, POLICY)
    existing = tmp_path / "keep.xlsx"
    existing.write_bytes(b"keep this file")
    with pytest.raises(ValueError, match="existing file cannot be replaced"):
        tool().prepare(existing, SOURCE, POLICY)
    assert existing.read_bytes() == b"keep this file"
    assert SOURCE.read_bytes() == original


def test_p06_rejects_seed_without_a_pane_before_creating_output(tmp_path):
    output = tmp_path / "native.xlsx"
    with pytest.raises(ValueError, match="valid task-pane relationship"):
        tool().prepare(output, SOURCE, POLICY, SOURCE)
    assert not output.exists()


def test_p06_rejects_existing_policy_sheet_without_overwriting_it(tmp_path):
    once = tmp_path / "once.xlsx"
    tool().prepare(once, SOURCE, POLICY)
    original = once.read_bytes()
    with pytest.raises(ValueError, match="already contains a finassert policy"):
        tool().prepare(tmp_path / "twice.xlsx", once, POLICY)
    assert once.read_bytes() == original


def test_p06_rejects_a_colliding_policy_relationship(tmp_path):
    source = tmp_path / "collision.xlsx"
    with ZipFile(SOURCE) as original, ZipFile(source, "w", compression=ZIP_DEFLATED) as altered:
        for name in original.namelist():
            content = original.read(name)
            if name == "xl/_rels/workbook.xml.rels":
                root = ET.fromstring(content)
                ET.SubElement(
                    root,
                    "{http://schemas.openxmlformats.org/package/2006/relationships}Relationship",
                    {"Id": "rIdFinassertAcceptancePolicy", "Type": "test", "Target": "test"},
                )
                content = ET.tostring(root)
            altered.writestr(name, content)
    with pytest.raises(ValueError, match="relationship would collide"):
        tool().prepare(tmp_path / "native.xlsx", source, POLICY)
    assert not (tmp_path / "native.xlsx").exists()
