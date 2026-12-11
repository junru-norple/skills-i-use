#!/usr/bin/env python3
"""Stream a UTF-8 CSV/TSV into auditable descriptive statistics; never infer units/significance."""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
import sys
import time


def profile(path, delimiter=",", max_rows=None):
    before = path.stat()
    started = time.monotonic()
    csv.field_size_limit(1024 * 1024)
    rows = 0
    complete = True
    with path.open("r", encoding="utf-8-sig", newline="", errors="strict") as f:
        reader = csv.reader(f, delimiter=delimiter, strict=True)
        header = next(reader, None)
        if not header or len(header) > 2048 or len(set(header)) != len(header) or any(not h.strip() for h in header):
            raise ValueError("Require 1–2048 unique nonempty column names; normalize schema explicitly.")
        stats = [dict(name=n, blank=0, finite_numeric=0, nonnumeric=0, nonfinite=0,
                      minimum=None, maximum=None, mean=0.0, m2=0.0) for n in header]
        for row in reader:
            if max_rows is not None and rows >= max_rows:
                complete = False
                break
            if len(row) != len(header):
                raise ValueError(f"CSV record {rows + 2} has {len(row)} fields, expected {len(header)}; no silent row skipping.")
            rows += 1
            for value, s in zip(row, stats):
                value = value.strip()
                if not value:
                    s["blank"] += 1
                    continue
                try:
                    number = float(value)
                except ValueError:
                    s["nonnumeric"] += 1
                    continue
                if not math.isfinite(number):
                    s["nonfinite"] += 1
                    continue
                s["finite_numeric"] += 1
                s["minimum"] = number if s["minimum"] is None else min(s["minimum"], number)
                s["maximum"] = number if s["maximum"] is None else max(s["maximum"], number)
                delta = number - s["mean"]
                s["mean"] += delta / s["finite_numeric"]
                s["m2"] += delta * (number - s["mean"])
        for s in stats:
            n = s["finite_numeric"]
            m2 = s.pop("m2")
            s["sample_sd"] = math.sqrt(max(0.0, m2) / (n - 1)) if n > 1 else None
            if not n: s["mean"] = None
            if any(isinstance(s[k], float) and not math.isfinite(s[k]) for k in ("mean", "sample_sd")):
                raise ValueError("Floating point overflow; use scaled units or a precision-aware analysis.")
    # Separate streaming checksum: provenance is the entire source, including unprofiled rows.
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""): h.update(block)
    after = path.stat()
    if (before.st_size, before.st_mtime_ns, before.st_ctime_ns) != (after.st_size, after.st_mtime_ns, after.st_ctime_ns):
        raise ValueError("Source changed during analysis; discard result and rerun on a stable snapshot.")
    return {"source": str(path.resolve()), "source_sha256": h.hexdigest(), "source_bytes": after.st_size,
            "parser": "table_profile/1", "delimiter": delimiter, "encoding": "utf-8-sig", "header_record": 1,
            "rows_profiled": rows, "complete_rows": complete, "max_rows": max_rows,
            "filters": "none", "columns": stats, "elapsed_seconds": round(time.monotonic() - started, 3),
            "limitations": ["Numeric summaries include finite numeric cells only; inspect all exclusion counts.",
                            "No grouping, unit inference, independence checks, hypothesis tests or causal conclusions.",
                            "First-row sampling when max_rows is set is not representative sampling.",
                            "A full-source checksum entails a second sequential read; it does not mean all rows were analyzed."]}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("--delimiter", choices=["comma", "tab"], default="comma")
    p.add_argument("--max-rows", type=int)
    a = p.parse_args()
    if a.max_rows is not None and a.max_rows <= 0: p.error("max-rows must be positive")
    try:
        result = profile(a.source, "\t" if a.delimiter == "tab" else ",", a.max_rows)
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
        return 0
    except (Exception, KeyboardInterrupt) as exc:
        print(json.dumps({"error": str(exc) or "Interrupted; no complete profile produced."}, ensure_ascii=False))
        return 2


if __name__ == "__main__":
    sys.exit(main())
