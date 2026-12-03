#!/usr/bin/env python3
"""Refresh the P3 register and page map from both PDFs and tracked sources."""
import argparse
import csv
import re
from collections import Counter
from pathlib import Path

import fitz

AUDIT = Path(__file__).resolve().parent
READING = AUDIT.parents[1]
FIELDS = (
    "audit_id chapter location original_page translated_page content_type "
    "provenance verification_method status severity evidence resolution"
).split()
EN_ITEM = re.compile(
    r"(?m)^\s*(Question|Definition|Theorem|Lemma|Proposition|Corollary|Example|Remark|Addendum|Scholium)"
    r"\s+([A-C0-9]+\.\d+)\b"
)
ZH_ITEM = re.compile(
    r"\*\*(问题|定义|引理|定理|命题|推论|例子?|注|补遗|增补)"
    r"\s*([A-C0-9]+\.\d+)\b[^*\n]*\*\*"
)
EXERCISE = re.compile(r"(?m)^\*\*习题 (\d+\.\d+)\*\*")
EN_EXERCISE = re.compile(r"(?m)^\s*(\d+\.\d+)\.\s")
HEADING = re.compile(r"^(#{1,6})\s+(.*)")
TAG = re.compile(r"^>\s*\*\*【([^】]+)】")


def chapter_key(title):
    number = re.match(r"(?:第\s*)?(\d+)\s*(?:章\b| )", title)
    if number:
        return number[1]
    if title.startswith(("Preface", "导读")):
        return "前言"
    if title.startswith("附录 D"):
        return "D1" if "1–11" in title else "D2"
    appendix = re.match(r"(?:附录 )?([A-D]) ", title)
    return appendix[1] if appendix else title


def book_outline(doc):
    return [(chapter_key(title), page) for level, title, page in doc.get_toc() if level == 1]


def ranges(outline, total):
    ends = [page - 1 for _, page in outline[1:]] + [total]
    return {key: (page, end) for (key, page), end in zip(outline, ends)}


def page_label(doc, page):
    return doc[page - 1].get_label() or str(page)


def page_span(doc, pair):
    if not pair:
        return ""
    return "–".join(page_label(doc, page) for page in dict.fromkeys(pair))


def evidence_rows(name):
    rows = {}
    for line in (AUDIT / name).read_text().splitlines():
        if match := re.match(r"\| (\d+\.\d+) \| (.+) \|$", line):
            rows[match[1]] = match[2].replace("$", "")
    return rows


def translated_item_pages(doc):
    """Find labels at the start of a bold text run, allowing line wraps."""
    found = {}
    label_pattern = re.compile(r"^(问题|定义|引理|定理|命题|推论|例|注|补遗|增补|习题)([A-C0-9]+\.\d+)\b")
    for page in doc:
        for block in page.get_text("dict", flags=fitz.TEXTFLAGS_DICT & ~fitz.TEXT_PRESERVE_IMAGES)["blocks"]:
            for line in block.get("lines", []):
                spans = line["spans"]
                bold = ""
                for span in spans:
                    if span["flags"] & fitz.TEXT_FONT_BOLD:
                        bold += span["text"]
                    else:
                        break
                if match := label_pattern.match("".join(bold.split())):
                    found.setdefault((match[1], match[2]), page.number + 1)
    return found


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("english", type=Path)
    parser.add_argument("chinese", type=Path)
    args = parser.parse_args()
    english = fitz.open(args.english)
    chinese = fitz.open(args.chinese)
    en_ranges = ranges(book_outline(english), len(english))
    zh_ranges = ranges(book_outline(chinese), len(chinese))
    item_pages = translated_item_pages(chinese)
    proof_evidence = evidence_rows("CH01_03_PROOFS.md")
    exercise_evidence = evidence_rows("EXERCISE_AUDIT.md")
    en_items = {}
    en_exercises = {}
    for page in english:
        physical = page.number + 1
        body = page.get_text()
        if 7 <= physical < 243:
            for match in EN_ITEM.finditer(body):
                en_items.setdefault(match[2], physical)
        if 243 <= physical < 283:
            for match in EN_EXERCISE.finditer(body):
                en_exercises.setdefault(match[1], physical)
    rows = []
    source_locations = {}

    def add(audit_id, chapter, location, original_page="", translated_page="", content_type="",
            provenance="来源待定", verification_method="", status="NOT_REVIEWED",
            severity="", evidence="", resolution=""):
        rows.append(dict(zip(FIELDS, map(str, (
            audit_id, chapter, location, original_page, translated_page, content_type,
            provenance, verification_method, status, severity, evidence, resolution
        )))))

    sections = {
        match[1]: page_label(chinese, page)
        for level, title, page in chinese.get_toc()
        if level == 2 and (match := re.match(r"^(\d+\.\d+)(?![.\d])", title))
    }
    for path in sorted(READING.glob("*.md")):
        source = path.read_text()
        title = source.splitlines()[0].removeprefix("# ")
        chapter = chapter_key(title)
        en_key = "D" if chapter in {"D1", "D2"} else chapter
        original_span = {
            "D1": "237–255", "D2": "256–275"
        }.get(chapter, page_span(english, en_ranges.get(en_key)))
        translated_span = page_span(chinese, zh_ranges.get(chapter))
        is_original = en_key in en_ranges
        code = path.name.split("_", 1)[0] if "_" in path.name else "glossary"
        if code == "00":
            code = "notation" if title == "数学记号约定" else "guide"
        add(f"UNIT-{code}", chapter, path.name, original_span, translated_span,
            "章/附录/辅助材料", "混合" if is_original else "译者新增")
        section = ""
        subsection = ""
        found = set()
        current_exercise = ""
        for number, line in enumerate(source.splitlines(), 1):
            location = f"{path.name}:{number}"
            if heading := HEADING.match(line):
                depth, label = len(heading[1]), heading[2]
                if depth == 2:
                    subsection = label
                    section = re.match(r"^\d+\.\d+\b", label)
                    section = section[0] if section else ""
                    add(f"SECTION-{code}-{number}", chapter, f"{location} {label}",
                        "", sections.get(section, ""), "小节", "混合" if is_original else "译者新增")
                elif depth >= 3:
                    source_kind = (
                        "译者例子/练习" if not re.match(r"^(例|定理|引理)\s+\d", label)
                        and re.search("算例|例子|练习|自测|自检|演练", label) else "子节"
                    )
                    add(f"HEADING-{code}-{number}", chapter, f"{location} {label}",
                        "", "", source_kind, "译者新增" if source_kind != "子节" else "来源待定")
            if (item := ZH_ITEM.match(line)) and item[2] in en_items and item[2] not in found and item[2].split(".")[0] == chapter:
                label, item_id = item.groups()
                found.add(item_id)
                orig = page_label(english, en_items[item_id])
                zh = item_pages.get((label, item_id))
                if item_id == "A.1":
                    zh = zh_ranges["A"][0]
                translated = page_label(chinese, zh) if zh else ""
                source_locations[item_id] = translated
                proof = proof_evidence.get(item_id, "")
                add(f"ITEM-{item_id}", chapter, f"{location} {label} {item_id}",
                    orig, translated, label, "原著",
                    "独立推导/算例" if proof else "",
                    "PARTIALLY_VERIFIED" if proof else "NOT_REVIEWED",
                    evidence=f"CH01_03_PROOFS.md，条目 {item_id}。{proof}" if proof else "")
            if chapter in {"D1", "D2"} and (exercise := EXERCISE.match(line)):
                current_exercise = exercise[1]
                original = en_exercises.get(current_exercise)
                zh = item_pages.get(("习题", current_exercise))
                translated = page_label(chinese, zh) if zh else ""
                source_locations[f"D:{current_exercise}"] = translated
                solution = exercise_evidence.get(current_exercise, "")
                add(f"EX-{current_exercise}", current_exercise.split(".")[0], f"{location} 习题 {current_exercise}",
                    page_label(english, original) if original else "", translated,
                    "原书习题", "原著", "独立求解及提示回测" if solution else "",
                    "PARTIALLY_VERIFIED" if solution else "NOT_REVIEWED",
                    evidence=f"EXERCISE_AUDIT.md，{solution}" if solution else "")
            for match in re.finditer(r"\\(?:qquad|quad)\s+\(([A-Z]?\.?\d+[a-z]?)\)\s*[.,]?\s*(?:\$\$)?\s*$", line):
                add(f"EQ-{code}-{number}", chapter, f"{location} 式 ({match[1]})",
                    content_type="编号公式", provenance="来源待定")
            if chapter not in {"D1", "D2"} and (inline_exercise := EXERCISE.match(line)):
                add(f"REPRINT-{code}-{number}", chapter, f"{location} 习题 {inline_exercise[1]}",
                    content_type="正文转述习题", provenance="混合")
            if tag := TAG.match(line):
                label = tag[1]
                if label in {"推导", "例子", "补充", "练习", "提示", "再提示", "译注", "自测", "为什么", "易错点", "直观", "与后文"}:
                    physics = re.search("辛|相空间|哈密顿|物理|动力学|规范场|单摆|能量|磁场", f"{subsection} {line}")
                    exercise_hint = label in {"提示", "再提示"} and current_exercise
                    solution = exercise_evidence.get(current_exercise, "") if exercise_hint else ""
                    add(f"ADD-{code}-{number}", chapter, f"{location} 【{label}】",
                        content_type=f"数学物理/{label}" if physics else label,
                        provenance="译者新增", verification_method="按独立解法回测" if solution else "",
                        status="VERIFIED" if solution else "NOT_REVIEWED",
                        evidence=f"EXERCISE_AUDIT.md 习题 {current_exercise}" if solution else "")

    for line in (AUDIT / "ERRATA.md").read_text().splitlines():
        if line.startswith("| ISSUE-"):
            audit_id, chapter, location, orig, provenance, severity, status, proof, resolution = (
                cell.strip() for cell in line.split("|")[1:-1]
            )
            item_id = re.match(r"(?:定义|定理|例|引理|注|习题) (\d+\.\d+)", location)
            section_id = re.match(r"§(\d+\.\d+)(?![.\d])", location)
            translated = ""
            if item_id:
                key = ("D:" if chapter == "D" else "") + item_id[1]
                translated = source_locations.get(key, "")
            elif section_id and section_id[1] in sections:
                translated = f"{sections[section_id[1]]}（节起）"
            add(audit_id, chapter, location, orig, translated,
                "勘误", provenance, "见证据", status, severity, proof, resolution)
    for code, chapters, record in [
        ("TOOLS", "4–7", "SPACE_CHECKS.md"),
        ("MANIFOLDS", "8–14", "LATER_SPOT_CHECKS.md"),
        ("BUNDLES", "15–21", "LATER_SPOT_CHECKS.md"),
        ("PHYSICS", "跨章", "PHYSICS_AUDIT.md"),
    ]:
        add(f"CHECK-{code}", chapters, record, content_type="专题回测", provenance="混合",
            verification_method="独立推导与算例", status="PARTIALLY_VERIFIED", evidence=record)
    add("QA-PDF", "全书", args.chinese.name, content_type="PDF 构建/目录/书签/分页/字体/链接",
        provenance="构建", verification_method="书签与文本检查、抽页渲染", status="PARTIALLY_VERIFIED",
        evidence="BUILD_QA.md")
    add("SRC-EDITION", "全书", args.english.name, content_type="出版社印本对照",
        provenance="原著", status="BLOCKED", evidence="现有材料为英文重排本")
    assert len({row["audit_id"] for row in rows}) == len(rows), [key for key, count in Counter(row["audit_id"] for row in rows).items() if count > 1]
    item_ids = {row["audit_id"].removeprefix("ITEM-") for row in rows if row["audit_id"].startswith("ITEM-")}
    exercise_ids = {row["audit_id"].removeprefix("EX-") for row in rows if row["audit_id"].startswith("EX-")}
    assert item_ids == set(en_items), sorted(item_ids ^ en_items.keys())
    assert exercise_ids == set(en_exercises), sorted(exercise_ids ^ en_exercises.keys())
    with (AUDIT / "AUDIT_REGISTER.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    mapping = [
        "# 英中章节与页码映射", "",
        "以下为印刷页码。英文从正文第 1 页起，文件页码等于印刷页码加 6。"
        f"中文阶段版正文起点为 PDF 文件第 {zh_ranges['前言'][0]} 页。"
        "原书编号和原书习题的单项页码在登记表。中文页按黑体编号行定位，空项待人工定位。", "",
        "| 部分 | 英文印刷页 | 中文阶段版印刷页 | 中文阶段版文件页 |",
        "|---|---|---|---|",
    ]
    for key, interval in zh_ranges.items():
        original = {"D1": "237–255", "D2": "256–275"}.get(key) or page_span(english, en_ranges.get(key))
        mapping.append(f"| {key} | {original or '—'} | {page_span(chinese, interval)} | {interval[0]}–{interval[1]} |")
    mapping.extend(["", "英文参考文献从印刷第 277 页起，索引从第 279 页起。中文阶段版未单列这两部分。"
                    "新增小节编号用于中文导航。", ""])
    (AUDIT / "SOURCE_MAPPING.md").write_text("\n".join(mapping), encoding="utf-8")
    issues = [row for row in rows if row["audit_id"].startswith("ISSUE-")]
    print("items", len(item_ids), "exercises", len(exercise_ids), "total", len(rows))
    print("mapped Chinese", sum(bool(row["translated_page"]) for row in rows if row["audit_id"].startswith("ITEM-")),
          sum(bool(row["translated_page"]) for row in rows if row["audit_id"].startswith("EX-")))
    print("statuses", Counter(row["status"] for row in rows))
    print("issues", sorted(Counter((row["severity"], row["status"]) for row in issues).items()))
    print("provenance", Counter(row["provenance"] for row in issues))


if __name__ == "__main__":
    main()
