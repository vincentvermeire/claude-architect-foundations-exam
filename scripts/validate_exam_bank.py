#!/usr/bin/env python3
"""Validate structure, blueprint alignment, answer-key consistency, letter balance, and option-length leveling in exam-bank.md."""

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

DEFAULT_EXAM_PATH = Path(__file__).resolve().parent.parent / "references" / "exam-bank.md"
EXPECTED_TOTAL = 128
OFFICIAL_WEIGHTS = {"D1": 27.0, "D2": 18.0, "D3": 20.0, "D4": 20.0, "D5": 15.0}
EXPECTED_TASKS = {
    "1.1", "1.2", "1.3", "1.4", "1.5", "1.6", "1.7",
    "2.1", "2.2", "2.3", "2.4", "2.5",
    "3.1", "3.2", "3.3", "3.4", "3.5", "3.6",
    "4.1", "4.2", "4.3", "4.4", "4.5", "4.6",
    "5.1", "5.2", "5.3", "5.4", "5.5", "5.6",
}
BLUEPRINT_LEAK_RE = re.compile(
    r"\b(Task\s*\d+\.\d+|Domain\s*\d+|v1\.2|v0\.1|Scenario\s*S?\d+|Exam Guide)\b",
    flags=re.I,
)


def expand_q_tokens(token_str: str) -> list[int]:
    """Expand 'Q1, Q7-Q9, Q13-Q29' into a list of integer question numbers."""
    nums: list[int] = []
    for token in token_str.split(","):
        token = token.strip()
        range_m = re.match(r"^Q(\d+)-Q(\d+)$", token)
        if range_m:
            start, end = int(range_m.group(1)), int(range_m.group(2))
            nums.extend(range(start, end + 1))
        else:
            single_m = re.match(r"^Q(\d+)$", token)
            if single_m:
                nums.append(int(single_m.group(1)))
    return nums


def parse_domain_map(src: str) -> dict[int, str]:
    """Extract question -> domain mapping from the Content Domains & Weightings table."""
    domain_map: dict[int, str] = {}
    table_match = re.search(
        r"## Content Domains & Weightings\s*\n(.*?)\n---", src, flags=re.S
    )
    if not table_match:
        return domain_map

    for line in table_match.group(1).splitlines():
        m = re.match(r"^\|\s*(\d+)\s*\|[^|]+\|[^|]+\|\s*([^|]+)\|", line.strip())
        if not m:
            continue
        domain = f"D{m.group(1)}"
        for q in expand_q_tokens(m.group(2)):
            domain_map[q] = domain
    return domain_map


def parse_scenario_map(src: str) -> dict[int, str]:
    """Extract question -> scenario mapping from the Scenario Mapping table."""
    scenario_map: dict[int, str] = {}
    table_match = re.search(
        r"## Scenario Mapping\s*\n(.*?)\n---", src, flags=re.S
    )
    if not table_match:
        return scenario_map

    for line in table_match.group(1).splitlines():
        m = re.match(r"^\|\s*(S\d+)\s*\|[^|]+\|[^|]+\|\s*([^|]+)\|", line.strip())
        if not m:
            continue
        scenario = m.group(1)
        for q in expand_q_tokens(m.group(2)):
            scenario_map[q] = scenario
    return scenario_map


def parse_task_map(src: str) -> dict[int, str]:
    """Extract question -> task statement mapping from the Domain-Task Index tables."""
    task_map: dict[int, str] = {}
    section_match = re.search(
        r"## Domain-Task Index\s*\n(.*?)\n---", src, flags=re.S
    )
    if not section_match:
        return task_map

    for line in section_match.group(1).splitlines():
        m = re.match(r"^\|\s*(\d+\.\d+)\s*\|[^|]+\|\s*([^|]+)\|", line.strip())
        if not m:
            continue
        task = m.group(1)
        for q in expand_q_tokens(m.group(2)):
            task_map[q] = task
    return task_map


def parse_answer_key_table(src: str) -> dict[int, str]:
    """Extract question -> letter mapping from the ## Answer Key section at the bottom."""
    key_match = re.search(r"## Answer Key\s*\n(.*)", src, flags=re.S)
    if not key_match:
        return {}
    key_map: dict[int, str] = {}
    for m in re.finditer(r"\|\s*(\d+)\s*\|\s*([A-D])\s*\|", key_match.group(1)):
        key_map[int(m.group(1))] = m.group(2)
    return key_map


def parse_questions(src: str) -> list[dict]:
    """Parse all **Q<n>.** blocks from exam-bank.md."""
    questions = []
    parts = re.split(r"(?m)^(\*\*Q\d+\.\*\*)", src)
    for i in range(1, len(parts), 2):
        marker = parts[i]
        body = parts[i + 1] if i + 1 < len(parts) else ""
        qnum = int(re.search(r"\d+", marker).group(0))
        ans_m = re.search(r"^\*\*Correct Answer:\s*([A-D])\*\*$", body, flags=re.M)
        correct = ans_m.group(1) if ans_m else None

        opt_matches = list(re.finditer(r"^([A-D])\)\s+", body, flags=re.M))
        stem = body[:opt_matches[0].start()].strip() if opt_matches else body.strip()
        options: dict[str, str] = {}
        for idx, om in enumerate(opt_matches):
            letter = om.group(1)
            start = om.end()
            if idx + 1 < len(opt_matches):
                end = opt_matches[idx + 1].start()
            elif ans_m:
                end = ans_m.start()
            else:
                end = len(body)
            options[letter] = body[start:end].strip()

        questions.append(
            {
                "num": qnum,
                "correct": correct,
                "stem": stem,
                "options": options,
                "body": body,
            }
        )
    return questions


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate CCAR-F v1.2 exam bank.")
    parser.add_argument("path", nargs="?", default=str(DEFAULT_EXAM_PATH), help="Path to exam-bank.md")
    parser.add_argument("--stats-only", action="store_true", help="Print stats without failing assertions")
    args = parser.parse_args()

    exam_path = Path(args.path)
    src = exam_path.read_text(encoding="utf-8")

    domain_map = parse_domain_map(src)
    scenario_map = parse_scenario_map(src)
    task_map = parse_task_map(src)
    key_table = parse_answer_key_table(src)
    questions = parse_questions(src)

    errors: list[str] = []
    if len(questions) != EXPECTED_TOTAL:
        errors.append(f"Expected {EXPECTED_TOTAL} questions, found {len(questions)}")

    seen_nums = [q["num"] for q in questions]
    dups = [n for n, c in Counter(seen_nums).items() if c > 1]
    if dups:
        errors.append(f"Duplicate question numbers: {sorted(dups)}")
    expected_set = set(range(1, EXPECTED_TOTAL + 1))
    missing_nums = sorted(expected_set - set(seen_nums))
    if missing_nums:
        errors.append(f"Missing question numbers: {missing_nums}")

    letter_counts: Counter[str] = Counter()
    domain_counts: dict[str, Counter[str]] = {f"D{d}": Counter() for d in range(1, 6)}
    scenario_counts: Counter[str] = Counter()
    task_counts: Counter[str] = Counter()
    longest_correct = 0
    shortest_correct = 0
    correct_lengths: list[int] = []
    distractor_lengths: list[int] = []
    longest_qnums: list[int] = []

    for q in questions:
        qnum = q["num"]
        correct = q["correct"]
        opts = q["options"]

        if set(opts.keys()) != {"A", "B", "C", "D"}:
            errors.append(f"Q{qnum}: missing options, got {sorted(opts.keys())}")
            continue
        if correct not in {"A", "B", "C", "D"}:
            errors.append(f"Q{qnum}: invalid or missing Correct Answer ({correct})")
            continue
        if key_table.get(qnum) != correct:
            errors.append(f"Q{qnum}: inline answer {correct} != Answer Key table {key_table.get(qnum)}")

        stem_leaks = BLUEPRINT_LEAK_RE.findall(q["stem"])
        if stem_leaks:
            errors.append(f"Q{qnum}: blueprint reference leaked into stem ({stem_leaks})")
        for letter, opt_text in opts.items():
            opt_leaks = BLUEPRINT_LEAK_RE.findall(opt_text)
            if opt_leaks:
                errors.append(f"Q{qnum}({letter}): blueprint reference leaked into option ({opt_leaks})")

        letter_counts[correct] += 1
        dom = domain_map.get(qnum)
        if dom in domain_counts:
            domain_counts[dom][correct] += 1
        else:
            errors.append(f"Q{qnum}: not found in Content Domains mapping")

        scen = scenario_map.get(qnum)
        if scen:
            scenario_counts[scen] += 1
        else:
            errors.append(f"Q{qnum}: not found in Scenario Mapping table")

        task = task_map.get(qnum)
        if task:
            task_counts[task] += 1
        else:
            errors.append(f"Q{qnum}: not found in Domain-Task Index")

        lengths = {k: len(v) for k, v in opts.items()}
        max_len = max(lengths.values())
        min_len = min(lengths.values())
        if lengths[correct] == max_len:
            longest_correct += 1
            longest_qnums.append(qnum)
        if lengths[correct] == min_len:
            shortest_correct += 1

        correct_lengths.append(lengths[correct])
        for k, v in lengths.items():
            if k != correct:
                distractor_lengths.append(v)

    total = len(questions)
    longest_pct = (longest_correct / total * 100) if total else 0.0
    mean_correct = sum(correct_lengths) / len(correct_lengths) if correct_lengths else 0.0
    mean_dist = sum(distractor_lengths) / len(distractor_lengths) if distractor_lengths else 0.0

    print(f"Total questions: {total}")
    print(f"Answer Key table entries: {len(key_table)}")
    print("Overall letter distribution:")
    for L in "ABCD":
        c = letter_counts[L]
        print(f"  {L}: {c:2d} ({(c / total * 100) if total else 0:.1f}%)")

    print("\nPer-domain distribution & blueprint alignment:")
    for dom in ["D1", "D2", "D3", "D4", "D5"]:
        dc = domain_counts[dom]
        dom_total = sum(dc.values())
        share = (dom_total / total * 100) if total else 0.0
        target = OFFICIAL_WEIGHTS[dom]
        parts = " ".join(f"{L}={dc[L]}" for L in "ABCD")
        print(f"  {dom} (n={dom_total:2d}, {share:4.1f}% vs {target:4.1f}%): {parts}")
        if abs(share - target) > 1.5:
            errors.append(f"{dom} bank share {share:.1f}% deviates >1.5% from official {target:.1f}%")

    print("\nPer-scenario distribution:")
    for s in ["S1", "S2", "S3", "S4", "S5", "S6"]:
        print(f"  {s}: {scenario_counts[s]:2d} questions")
        if scenario_counts[s] < 10:
            errors.append(f"Scenario {s} has fewer than 10 questions ({scenario_counts[s]})")

    missing_tasks = sorted(EXPECTED_TASKS - set(task_counts.keys()))
    print(f"\nTask Statements covered: {len(task_counts)}/{len(EXPECTED_TASKS)}")
    if missing_tasks:
        errors.append(f"Uncovered Task Statements: {missing_tasks}")

    print(f"\nLongest-option-is-correct: {longest_correct}/{total} ({longest_pct:.1f}%)")
    print(f"Shortest-option-is-correct: {shortest_correct}/{total} ({(shortest_correct / total * 100) if total else 0:.1f}%)")
    print(f"Mean option length: correct={mean_correct:.1f} chars, distractors={mean_dist:.1f} chars")

    # Assertions
    for L in "ABCD":
        if total and (letter_counts[L] / total) > 0.30:
            errors.append(f"Letter {L} exceeds 30% ({letter_counts[L]}/{total})")
    for dom, dc in domain_counts.items():
        for L in "ABCD":
            if dc[L] == 0:
                errors.append(f"{dom} has 0% for letter {L}")
    shortest_pct = (shortest_correct / total * 100) if total else 0.0
    if longest_pct > 35.0:
        errors.append(
            f"Longest-is-correct {longest_pct:.1f}% exceeds 35% threshold "
            f"(new Qs where correct is longest: {[q for q in longest_qnums if q >= 78]})"
        )
    if shortest_pct > 35.0:
        errors.append(f"Shortest-is-correct {shortest_pct:.1f}% exceeds 35% threshold")

    if errors:
        print("\nValidation issues:")
        for e in errors:
            print(f"  - {e}")
        return 0 if args.stats_only else 1

    print("\nALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
