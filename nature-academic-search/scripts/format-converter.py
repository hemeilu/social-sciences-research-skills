# -*- coding: utf-8 -*-
"""
Citation downloader with format conversion (CrossRef only).
Outputs: .ris, .bib, .enw.

Usage:
  python format-converter.py --doi 10.1257/aer.20161500
  python format-converter.py --doi 10.1257/aer.20161500,10.1093/qje/qjy006 --format ris
  python format-converter.py --input refs.txt
  python format-converter.py --input refs.txt --format bib
  python format-converter.py --interactive

refs.txt format:
  DOI:10.1257/aer.20161500
  DOI:10.1093/qje/qjy006
  DOI:10.1017/S0003055418000357
  # Lines starting with # are comments
"""

import os
import sys
import time
import json
import argparse
from urllib.request import urlopen
from urllib.parse import urlencode

from converters import (
    convert_from_crossref,
    get_extension,
)

CROSSREF_BASE = "https://api.crossref.org/works"
DELAY = 0.5


# ── CrossRef ────────────────────────────────────────────────────

def download_crossref(doi, output_dir, fmt, retries=1):
    """Download citation by DOI from CrossRef. Returns (success, filename_or_error)."""
    doi = doi.strip()
    if not doi:
        return False, "Empty DOI"

    print(f"  Downloading DOI: {doi}")
    time.sleep(DELAY)
    url = f"{CROSSREF_BASE}/{doi}"
    for attempt in range(retries):
        try:
            with urlopen(url, timeout=30) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            break
        except Exception as e:
            if attempt == retries - 1:
                return False, f"CrossRef API error for DOI {doi}: {e}"
            time.sleep(DELAY * (attempt + 1))

    content = convert_from_crossref(data, fmt)
    ext = get_extension(fmt)
    safe_doi = doi.replace("/", "_").replace(".", "_")[:60]
    filename = f"crossref-{safe_doi}{ext}"
    filepath = os.path.join(output_dir, filename)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

    msg = data.get("message", data)
    title = msg.get("title", [])
    if title:
        print(f"  Title: {title[0][:100]}")

    print(f"  Saved: {filename} (format: {fmt})")
    return True, filename


# ── Input parsing ───────────────────────────────────────────────

def parse_input_line(line):
    """Parse a single input line into (type, value)."""
    line = line.strip()
    if not line or line.startswith("#"):
        return None, None

    upper = line.upper()
    if upper.startswith("DOI:"):
        return "doi", line[4:].strip()

    # Default: treat as DOI if it starts with 10.
    if line.startswith("10.") and "/" in line:
        return "doi", line

    return None, None


def process_entry(entry_type, value, output_dir, fmt, retries=1):
    if entry_type == "doi":
        return download_crossref(value, output_dir, fmt, retries=retries)
    return False, f"Unknown entry type: {entry_type}"


def process_file(input_file, output_dir, fmt, retries=1):
    if not os.path.exists(input_file):
        print(f"Error: Input file not found: {input_file}")
        return 0, 0, [f"File not found: {input_file}"]

    with open(input_file, "r", encoding="utf-8") as f:
        lines = f.readlines()

    success, failed, errors = 0, 0, []
    for i, line in enumerate(lines, 1):
        entry_type, value = parse_input_line(line)
        if entry_type is None:
            continue
        print(f"\n[Line {i}] Processing: {line.strip()[:60]}")
        ok, result = process_entry(entry_type, value, output_dir, fmt, retries=retries)
        if ok:
            success += 1
        else:
            failed += 1
            errors.append(f"Line {i}: {result}")
    return success, failed, errors


def interactive_mode(output_dir, fmt, retries=1):
    print(f"Interactive mode (format: {fmt}) - enter DOIs (one per line, empty line to finish):")
    print("Format: DOI:10.xxx or just 10.xxx/...")
    print("-" * 60)

    success, failed, errors = 0, 0, []
    while True:
        try:
            line = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not line:
            break
        entry_type, value = parse_input_line(line)
        if entry_type is None:
            print("  Skipped: only DOI input is supported.")
            continue
        ok, result = process_entry(entry_type, value, output_dir, fmt, retries=retries)
        if ok:
            success += 1
        else:
            failed += 1
            errors.append(result)
    return success, failed, errors


# ── Main ────────────────────────────────────────────────────────

def self_test():
    """Run self-check on format converter pipeline."""
    print("FORMAT CONVERTER SELF-TEST (Social Science)")
    print("-" * 40)

    # 1. Module import check
    try:
        from converters import convert_from_crossref
        print("  [OK] Module imports")
    except Exception as e:
        print(f"  [FAIL] Module imports: {e}")
        return

    # 2. CrossRef endpoint (known economics DOI)
    doi = "10.1257/aer.20161500"
    print(f"  Testing CrossRef (DOI {doi})...")
    try:
        time.sleep(0.5)
        url = f"https://api.crossref.org/works/{doi}"
        with urlopen(url, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        ris_content = convert_from_crossref(data, "ris")
        bib_content = convert_from_crossref(data, "bib")
        enw_content = convert_from_crossref(data, "enw")
        if ris_content.strip() and bib_content.strip() and enw_content.strip():
            print(f"  [OK] CrossRef endpoint (RIS: {len(ris_content)}B, BibTeX: {len(bib_content)}B, ENW: {len(enw_content)}B)")
        else:
            print(f"  [FAIL] CrossRef conversion produced empty output")
    except Exception as e:
        print(f"  [FAIL] CrossRef endpoint: {e}")

    print("-" * 40)
    print("Self-test complete.")


def main():
    parser = argparse.ArgumentParser(
        description="CrossRef citation downloader with format conversion (.ris/.bib/.enw) for social science",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""\
Examples:
  %(prog)s --doi 10.1257/aer.20161500
  %(prog)s --doi 10.1257/aer.20161500,10.1093/qje/qjy006 --format ris
  %(prog)s --input refs.txt
  %(prog)s --input refs.txt --format bib
  %(prog)s --interactive

refs.txt format:
  DOI:10.1257/aer.20161500
  DOI:10.1093/qje/qjy006
  # Lines starting with # are comments
        """,
    )
    parser.add_argument("--doi", help="DOI(s), comma-separated")
    parser.add_argument("--input", help="Input file with DOIs")
    parser.add_argument("--interactive", action="store_true", help="Interactive mode")
    parser.add_argument(
        "--format", choices=["ris", "bib", "enw"], default="ris",
        help="Output format: ris (default, EndNote/Zotero), bib (BibTeX/LaTeX), enw (EndNote tagged)",
    )
    parser.add_argument(
        "--output", default="./references/",
        help="Output directory (default: ./references/)",
    )
    parser.add_argument("--version", action="version", version="format-converter 2.0.0 (social-science)")
    parser.add_argument("--test", action="store_true", help="Run self-test on format converter pipeline")
    parser.add_argument("--retry", type=int, default=1, help="Retry count for HTTP calls")
    parser.add_argument("--preflight", action="store_true", help="Run connectivity check on API endpoints")

    args = parser.parse_args()

    if args.test:
        self_test()
        return

    if args.preflight:
        import sys as _sys
        _sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from preflight import check_endpoints
        results = check_endpoints()
        print("PRE-FLIGHT REPORT (Social Science)")
        all_ok = True
        for name, info in results.items():
            status = "OK" if info["ok"] else "FAIL"
            detail = f"({info['time']:.1f}s)" if info["ok"] else f"({info['error']})"
            print(f"  {name:25s}: {status} {detail}")
            if not info["ok"]:
                all_ok = False
        reachable = sum(1 for v in results.values() if v["ok"])
        total = len(results)
        print(f"  {reachable}/{total} endpoints reachable.")
        if not all_ok:
            _sys.exit(1)
        return

    if not any([args.doi, args.input, args.interactive]):
        parser.error("Specify at least one input method: --doi, --input, or --interactive")

    fmt = args.format
    output_dir = os.path.abspath(args.output)
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"Created output directory: {output_dir}")

    print(f"Output directory: {output_dir}")
    print(f"Format: {fmt}")
    print("=" * 60)

    total_success, total_failed, all_errors = 0, 0, []

    def handle_list(ids_str, handler, retries=1):
        nonlocal total_success, total_failed
        ids = [x.strip() for x in ids_str.split(",") if x.strip()]
        for item_id in ids:
            print(f"\nProcessing: {item_id}")
            ok, result = handler(item_id, output_dir, fmt, retries=retries)
            if ok:
                total_success += 1
            else:
                total_failed += 1
                all_errors.append(result)

    # --doi
    if args.doi:
        handle_list(args.doi, download_crossref, retries=args.retry)

    # --input
    if args.input:
        print(f"\nProcessing file: {args.input}")
        s, f, e = process_file(args.input, output_dir, fmt, retries=args.retry)
        total_success += s
        total_failed += f
        all_errors.extend(e)

    # --interactive
    if args.interactive:
        s, f, e = interactive_mode(output_dir, fmt, retries=args.retry)
        total_success += s
        total_failed += f
        all_errors.extend(e)

    # Summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print(f"  Success: {total_success}")
    print(f"  Failed:  {total_failed}")
    if all_errors:
        print("  Errors:")
        for err in all_errors:
            print(f"    - {err}")
    print(f"  Output:  {output_dir}")
    print("=" * 60)


if __name__ == "__main__":
    main()
