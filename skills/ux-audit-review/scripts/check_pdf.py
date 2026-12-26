"""Inspect a PDF locally. Report page numbers and issue types without revealing content."""
import argparse
import sys
from collections import Counter
from urllib.parse import urlsplit


def inspect(path):
    from pypdf import PdfReader

    reader = PdfReader(path, strict=False)
    pages = list(reader.pages)
    stats = Counter(pages=len(pages))
    issues = []
    page_ids = {page.indirect_reference.idnum for page in pages if page.indirect_reference}
    if not pages:
        issues.append("No pages.")
    named = reader.named_destinations

    def valid_page(no):
        return isinstance(no, int) and 0 <= no < len(pages)

    def valid_target(target):
        if hasattr(target, "get_object"):
            target = target.get_object()
        if isinstance(target, str):
            if target not in named:
                return False
            return valid_page(reader.get_destination_page_number(named[target]))
        if isinstance(target, list) and len(target) >= 2:
            args = {"/Fit": 0, "/FitB": 0, "/FitH": 1, "/FitV": 1, "/FitBH": 1,
                    "/FitBV": 1, "/XYZ": 3, "/FitR": 4}
            return (getattr(target[0], "idnum", None) in page_ids
                    and args.get(str(target[1])) == len(target) - 2)
        return False

    def count_outline(entries):
        for item in entries:
            if isinstance(item, list):
                count_outline(item)
            else:
                stats["bookmarks"] += 1
                if not valid_page(reader.get_destination_page_number(item)):
                    issues.append(f'Bookmark {stats["bookmarks"]} has no verified page.')

    count_outline(reader.outline)
    for num, page in enumerate(pages, 1):
        content = page.extract_text() or ""
        if not content.strip():
            issues.append(f"Page {num}. Check for a missing text layer.")
        elif "\ufffd" in content:
            issues.append(f"Page {num}. Replacement character in text.")
        annotations = page.get("/Annots")
        for annotation in (annotations.get_object() if annotations else []):
            link = annotation.get_object()
            if link.get("/Subtype") != "/Link":
                continue
            stats["links"] += 1
            act = link.get("/A")
            act = act.get_object() if act else {}
            kind = act.get("/S")
            label = f'Page {num}, link {stats["links"]}.'
            if kind == "/URI":
                stats["external"] += 1
                uri = str(act.get("/URI", ""))
                try:
                    parsed = urlsplit(uri)
                    port = parsed.port
                    ok = (parsed.username is None and parsed.password is None
                          and ((parsed.scheme in ("https", "http") and parsed.hostname
                                and port != 0 and not parsed.netloc.endswith(":"))
                               or (parsed.scheme in ("tel", "mailto") and parsed.path
                                   and not parsed.netloc)))
                except ValueError:
                    ok = False
                if not ok or not uri.isprintable() or any(c.isspace() for c in uri):
                    issues.append(f"{label} Check the URL.")
            elif kind == "/GoTo" or (not kind and "/Dest" in link):
                stats["internal"] += 1
                if not valid_target(act.get("/D", link.get("/Dest"))):
                    issues.append(f"{label} Unverified internal destination.")
            else:
                issues.append(f"{label} Check the action manually.")
    return stats, issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf")
    args = parser.parse_args()
    try:
        stats, issues = inspect(args.pdf)
    except ImportError:
        print("Check incomplete. Verify that pypdf is available in this Python environment.", file=sys.stderr)
        return 2
    except Exception as exc:
        print(f"Check incomplete ({type(exc).__name__}). Open the file in a PDF viewer.", file=sys.stderr)
        return 2
    print(f'Pages {stats["pages"]}, bookmarks {stats["bookmarks"]}, links {stats["links"]}, '
          f'internal {stats["internal"]}, external {stats["external"]}.')
    for problem in issues:
        print(problem)
    print("Manually check rendering, destination relevance and access. No external URLs were opened.")
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
