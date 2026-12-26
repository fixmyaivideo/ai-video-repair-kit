"""Measure a video's opening from its subtitles. No installs, no internet, nothing is uploaded.

python check_srt.py subtitles.srt --title "Your video title" [--words zombie,outbreak] [--retention "0:10=72,0:31=36"]
"""
import argparse, re, sys
from pathlib import Path

STOP = set("a an the of in on at to for and or is are was were be this that it its has have with your you my i we our how why what when who most way".split())


def sec(s):
    out = 0.0
    for part in s.replace(",", ".").split(":"):
        out = out * 60 + float(part)
    return out


def clock(s):
    return f"{int(s // 60)}:{int(s % 60):02d}"


def read_srt(path):
    text = Path(path).read_text(encoding="utf-8-sig", errors="replace").replace("\r", "")
    pat = r"(\d+:\d\d:\d\d[,.]\d+) --> (\d+:\d\d:\d\d[,.]\d+)[^\n]*\n(.*?)(?=\n\s*\n|\Z)"
    return [(sec(a), sec(b), " ".join(t.split())) for a, b, t in re.findall(pat, text, re.S)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("srt")
    ap.add_argument("--title", default="")
    ap.add_argument("--words", default="", help="extra words the title promises, comma separated")
    ap.add_argument("--retention", default="", help='points from YouTube Studio, e.g. "0:10=72,0:31=36"')
    a = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    cues = read_srt(a.srt)
    if not cues:
        sys.exit("No subtitle lines found. Is this a real .srt file?")
    end = cues[-1][1]
    gaps = [(max(0, n[0] - c[1]), c[1]) for c, n in zip(cues, cues[1:])]
    words = sum(len(c[2].split()) for c in cues)
    print(f"Length (last subtitle): {clock(end)}")
    print(f"First spoken word: {cues[0][0]:.1f}s")
    print(f"Speaking speed: {words / end * 60:.0f} words per minute")
    print(f"Pauses longer than 0.5s: {sum(g > .5 for g, _ in gaps)}, all pauses together: {sum(g for g, _ in gaps):.0f}s")
    print("Longest pauses: " + ", ".join(f"{g:.1f}s at {clock(t)}" for g, t in sorted(gaps, reverse=True)[:3]))
    keys = [w for w in re.findall(r"[a-z0-9']+", a.title.lower()) if w not in STOP and len(w) > 2]
    keys = list(dict.fromkeys(keys + [w.strip().lower() for w in a.words.split(",") if w.strip()]))
    if keys:
        print("\nWords the title promises:")
        for k in keys:
            hits = [c for c in cues if re.search(rf"\b{re.escape(k)}(s|es)?\b", c[2].lower())]
            print(f"  {k}: " + (f"{len(hits)} lines, first at {clock(hits[0][0])}: \"{hits[0][2]}\"" if hits else "NEVER SAID"))
    if a.retention:
        pts = sorted((sec(p.split("=")[0]), float(p.split("=")[1].strip(" %"))) for p in a.retention.split(","))
        print("\nWhat was being said while viewers left:")
        for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
            print(f"  {clock(t0)} to {clock(t1)}: {v0:.0f}% to {v1:.0f}%")
            for c in cues:
                if t0 <= c[0] < t1:
                    print(f"    [{clock(c[0])}] {c[2]}")
    print("\nThese are measurements, not causes. Timing alone does not prove why people left.")


if __name__ == "__main__":
    main()
