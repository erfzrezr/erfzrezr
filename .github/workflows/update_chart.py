"""Refresh the contribution chart in assets/contrib-dark.svg and assets/contrib-light.svg.

    GITHUB_TOKEN=... python3 update_chart.py --login NAME    fetch the last year and update both files
    python3 update_chart.py --from-json saved.json           the same from a saved response, offline
    python3 update_chart.py --dump-json saved.json           fetch, check and save the response; draw nothing
    python3 update_chart.py --selftest                       synthetic calendars, no network, no files touched

Standard library only. The frame, the colours and the motion of the chart are fixed in the SVG files. This script
rewrites only what sits between its marker comments, <!--CELLS-->...<!--/CELLS--> and likewise WIDE and PHONE, and
leaves every other byte alone. The API's answer is checked first, and only numbers, dates and month names worked out
from it are ever written: no text from the API is copied into a file.
"""
import argparse
import http.client
import json
import os
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import date, timedelta
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[2] / "assets"
FILES = ("contrib-dark.svg", "contrib-light.svg")
BLOCKS = ("CELLS", "WIDE", "PHONE")
LEVELS = ("NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE")
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
QUERY = """query($login: String!) { user(login: $login) { contributionsCollection { contributionCalendar {
  totalContributions weeks { contributionDays { date contributionCount contributionLevel } } } } } }"""

# Geometry, in SVG units on a sheet 846 wide. The grid is aligned on its right edge, so the newest week never moves.
# The phone layout shows the same grid, scaled about that edge by PHONE_SCALE and placed at PHONE_TOP.
# There is room for COLUMNS weeks. A leap year can touch one more: its oldest days are counted but not drawn.
RIGHT, TOP, PITCH, CELL, COLUMNS = 818, 42, 14, 11, 53
PHONE_TOP, PHONE_SCALE = 56, 1.065
WIDE_MONTHS, WIDE_FIGURES, WIDE_DATE = (32, 13), (170, 14), (202, 13)      # base line, type size
PHONE_MONTHS, PHONE_FIGURES = (42, 32), (201, 32)


# ---------- data ----------
def need(ok, message):
    if not ok:
        raise ValueError(message)


def fetch(login, token):
    need(token, "GITHUB_TOKEN is not set")
    need(re.fullmatch(r"[A-Za-z0-9-]{1,39}", login or ""), "no valid login: set GITHUB_REPOSITORY_OWNER or use --login")
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        {"Authorization": f"Bearer {token}", "Content-Type": "application/json", "User-Agent": "profile-chart"})
    with urllib.request.urlopen(request, timeout=30) as answer:
        return json.loads(answer.read(2_000_000))


def validate(response):
    """The weeks as lists of (date, count, level 0 to 4), or ValueError if anything is not as expected."""
    try:
        calendar = response["data"]["user"]["contributionsCollection"]["contributionCalendar"]
        total = calendar["totalContributions"]
        raw = [[(d["date"], d["contributionCount"], d["contributionLevel"]) for d in w["contributionDays"]]
               for w in calendar["weeks"]]
    except (KeyError, TypeError, IndexError):
        raise ValueError("the response holds no contribution calendar") from None
    need(52 <= len(raw) <= 54, "expected 52 to 54 weeks")
    weeks, last = [], None
    for i, days in enumerate(raw):
        need(1 <= len(days) <= 7, "a week without 1 to 7 days")
        week = []
        for text, count, level in days:
            need(isinstance(text, str) and re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", text), "a date is not YYYY-MM-DD")
            day = date.fromisoformat(text)
            need(last is None or day == last + timedelta(1), "the days do not follow one another")
            need(type(count) is int and 0 <= count < 1_000_000, "a count is not a non-negative integer")
            need(isinstance(level, str) and level in LEVELS, "an unknown contribution level")
            week.append((day, count, LEVELS.index(level)))
            last = day
        need(i == 0 or row(week[0][0]) == 0, "a week does not start on Sunday")
        need(i == len(raw) - 1 or row(week[-1][0]) == 6, "a week does not end on Saturday")
        weeks.append(week)
    need(type(total) is int and total == sum(c for w in weeks for _, c, _ in w), "the total does not match the days")
    need(total < 1_000_000, "the total is out of range")
    return weeks


def as_response(weeks):
    """The checked calendar in the shape of the API's answer."""
    return {"data": {"user": {"contributionsCollection": {"contributionCalendar": {
        "totalContributions": sum(c for w in weeks for _, c, _ in w),
        "weeks": [{"contributionDays": [{"date": d.isoformat(), "contributionCount": c, "contributionLevel": LEVELS[q]}
                                        for d, c, q in w]} for w in weeks]}}}}}


def figures(weeks):
    """(contributions, active days, longest streak in days)."""
    counts = [c for w in weeks for _, c, _ in w]
    best = run = 0
    for c in counts:
        run = run + 1 if c else 0
        best = max(best, run)
    return sum(counts), sum(c > 0 for c in counts), best


# ---------- drawing ----------
def row(day):
    """0 for Sunday to 6 for Saturday, as in GitHub's own chart."""
    return (day.weekday() + 1) % 7


def num(v):
    return f"{v:.1f}".removesuffix(".0")


def column(i, weeks):
    return RIGHT - CELL - (len(weeks) - 1 - i) * PITCH


def mono(parts, x, base, size):
    """One line of monospace text, 0.6 em per character. parts: (text, colour class) pairs, all made in this file."""
    length = .6 * size * sum(len(s) for s, _ in parts)
    spans = "".join(f'<tspan class="{c}">{s}</tspan>' for s, c in parts) if len(parts) > 1 else parts[0][0]
    return f'<text class="{parts[0][1]} mo" x="{num(x)}" y="{num(base)}" font-size="{size}" textLength="{length:.1f}">{spans}</text>'


def cells(weeks):
    """One path per level; a day is one square in it."""
    d = [""] * len(LEVELS)
    for i, week in enumerate(weeks):
        for day, _, level in week:
            d[level] += f"M{column(i, weeks)} {TOP + row(day) * PITCH}h{CELL}v{CELL}h-{CELL}z"
    return "".join(f'<path class="q{q}" d="{p}"/>' for q, p in enumerate(d) if p)


def months(weeks, at, base, size, gap):
    """Month names over the week in which the month starts, thinned out where they would touch."""
    first = [w[0][0].month for w in weeks]
    starts = [i for i in range(1, len(weeks)) if first[i] != first[i - 1]]
    if starts[0] >= 3:                                  # the month already running, if enough of it is shown
        starts.insert(0, 0)
    out, free = "", 0
    for i in starts:
        x, width = at(column(i, weeks)), 3 * .6 * size
        if x >= free and x + width <= RIGHT:             # a month that starts in the newest week waits for its second
            out += mono([(MONTHS[first[i] - 1], "mute")], x, base, size)
            free = x + width + gap
    return out


def marker(weeks, x0, y0, scale, gap, arm):
    """Corner brackets round the most recent day."""
    day = weeks[-1][-1][0]
    x, y, w = x0 - gap, y0 + row(day) * PITCH * scale - gap, CELL * scale + 2 * gap
    a, b = num(arm), num(-arm)
    return (f'<path class="now" d="M{num(x)} {num(y + arm)}v{b}h{a}M{num(x + w - arm)} {num(y)}h{a}v{a}'
            f'M{num(x + w)} {num(y + w - arm)}v{a}h{b}M{num(x + arm)} {num(y + w)}h{b}v{b}"/>')


def many(count, word):
    return [(f"{count:,}", "ink"), (f" {word}{'' if count == 1 else 's'}", "mute")]


def render(weeks):
    """The text of every marked block."""
    total, active, streak = figures(weeks)
    weeks = weeks[-COLUMNS:]
    total, last = many(total, "contribution"), weeks[-1][-1][0].isoformat()
    phone_x = lambda x: RIGHT + (x - RIGHT) * PHONE_SCALE
    return {
        "CELLS": cells(weeks),
        "WIDE": (months(weeks, lambda x: x, *WIDE_MONTHS, 8) + marker(weeks, RIGHT - CELL, TOP, 1, 3, 4)
                 + mono(total + [(" in the last year   active on ", "mute")] + many(active, "day") + [("   longest streak ", "mute")] + many(streak, "day"),
                        28, *WIDE_FIGURES)
                 + mono([("> ", "mute"), ("chart up to ", "blue"), (last, "blue")], 28, *WIDE_DATE)),
        "PHONE": (months(weeks, phone_x, *PHONE_MONTHS, 24) + marker(weeks, phone_x(RIGHT - CELL), PHONE_TOP, PHONE_SCALE, 4, 6)
                  + mono(total + [(f" to {last}", "mute")], 28, *PHONE_FIGURES)),
    }


def marked(name, content):
    return f"<!--{name}-->{content}<!--/{name}-->"


def rewrite(svg, blocks):
    """svg with the content of every marked block replaced. Refuses unless each marker is there exactly once."""
    for name, content in blocks.items():
        a, b = f"<!--{name}-->", f"<!--/{name}-->"
        need(svg.count(a) == 1 and svg.count(b) == 1 and svg.index(a) < svg.index(b), f"the {name} markers are missing, repeated or out of order")
        svg = svg[:svg.index(a)] + marked(name, content) + svg[svg.index(b) + len(b):]
    try:
        ET.fromstring(svg)
    except ET.ParseError:
        raise ValueError("the result is not valid XML") from None
    return svg


def update(folder, weeks):
    """Check and write both new files before replacing either. Returns the names of the files that changed."""
    blocks, todo = render(weeks), []
    for name in FILES:
        path = Path(folder) / name
        old = path.read_bytes()
        new = rewrite(old.decode("utf-8"), blocks).encode("utf-8")
        if new != old:
            todo.append((path, path.with_name(path.name + ".tmp"), new))
    try:
        for _, temporary, new in todo:
            temporary.write_bytes(new)
        for path, temporary, _ in todo:
            os.replace(temporary, path)
    finally:
        for _, temporary, _ in todo:
            temporary.unlink(missing_ok=True)
    return [path.name for path, _, _ in todo]


# ---------- checks ----------
def synthetic(first, days, count):
    """A calendar from `first`, with count(i) contributions on day i, in the shape of the API's answer."""
    weeks = []
    for i in range(days):
        day = first + timedelta(i)
        if not weeks or row(day) == 0:
            weeks.append([])
        weeks[-1].append((day, count(i), min(4, count(i))))
    return as_response(weeks)


def selftest():
    import copy
    import tempfile

    def refused(call):
        try:
            call()
        except ValueError:
            return True
        return False

    blank = "<svg xmlns='http://www.w3.org/2000/svg'>\n" + "\n".join(marked(b, "") for b in BLOCKS) + "\n</svg>\n"
    empty = synthetic(date(2025, 1, 5), 365, lambda i: 0)
    leap = synthetic(date(2023, 3, 5), 368, lambda i: i % 5)
    midweek = synthetic(date(2025, 1, 1), 366, lambda i: 1 if 10 <= i < 17 else 0)
    longest = synthetic(date(2022, 1, 1), 372, lambda i: 2000)
    for name, response in dict(empty=empty, leap=leap, midweek=midweek, longest=longest).items():
        weeks = validate(json.loads(json.dumps(response)))
        assert as_response(weeks) == response, name
        out = rewrite(blank, render(weeks))
        assert out.count("h-11z") == sum(map(len, weeks[-COLUMNS:])), name
        assert rewrite(out, render(weeks)) == out, name
        assert all(28 <= float(x) <= 838 for x in re.findall(r'(?:x="|M)([-\d.]+)', out)), name
    assert figures(validate(empty)) == (0, 0, 0) and "0 contributions" in re.sub("<[^>]+>", "", render(validate(empty))["PHONE"])
    assert any(d == date(2024, 2, 29) for w in validate(leap) for d, _, _ in w)
    assert figures(validate(midweek)) == (7, 7, 7) and len(validate(midweek)[0]) == 4
    assert len(validate(longest)) == 54 and "744,000 contributions to 2023-01-07" in re.sub("<[^>]+>", "", render(validate(longest))["PHONE"])
    newest = synthetic(date(2026, 5, 3), 365, lambda i: 1)         # May starts in the newest week: no room for its name yet
    assert validate(newest)[-1][0][0] == date(2027, 5, 2) and render(validate(newest))["WIDE"].count(">May<") == 1

    def broken(key, value):
        bad = copy.deepcopy(leap)
        bad["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"][9]["contributionDays"][2][key] = value
        return bad
    hostile = [broken("date", '2023-05-09"/><script>x</script>'), broken("date", "2023-05-09\n"), broken("date", "2023-02-30"), broken("date", 20230509),
               broken("date", "2023-05-20"), broken("contributionCount", "<b>1</b>"), broken("contributionCount", -1), broken("contributionCount", True),
               broken("contributionCount", 1.5), broken("contributionCount", 10 ** 9), broken("contributionCount", 99),
               broken("contributionLevel", '"><script/>'), broken("contributionLevel", []),
               synthetic(date(2025, 1, 5), 40, lambda i: 0), synthetic(date(2025, 1, 5), 500, lambda i: 0),
               {"data": {"user": None}, "errors": [{"message": "x"}]}, {}, [], None]
    for bad in hostile:
        assert refused(lambda: validate(bad)), bad

    good = render(validate(leap))
    for bad in (blank.replace("<!--CELLS-->", ""), blank + "<!--WIDE-->", blank.replace("<!--PHONE--><!--/PHONE-->", "<!--/PHONE--><!--PHONE-->"), blank.replace("</svg>", "")):
        assert refused(lambda: rewrite(bad, good)), bad
    with tempfile.TemporaryDirectory() as folder:
        for name in FILES:
            (Path(folder) / name).write_bytes(blank.encode())
        assert update(folder, validate(leap)) == list(FILES) and update(folder, validate(leap)) == []
        assert b"\r" not in (Path(folder) / FILES[0]).read_bytes()
        (Path(folder) / FILES[1]).write_bytes(b"<svg/>")          # one bad file: the good one stays as it is
        before = (Path(folder) / FILES[0]).read_bytes()
        assert refused(lambda: update(folder, validate(midweek))) and (Path(folder) / FILES[0]).read_bytes() == before
        (Path(folder) / FILES[1]).write_bytes(blank.encode())
        (Path(folder) / (FILES[1] + ".tmp")).mkdir()              # the second file cannot be written: the first stays as it is
        try:
            update(folder, validate(midweek))
            raise AssertionError("a failed write went unnoticed")
        except OSError:
            assert (Path(folder) / FILES[0]).read_bytes() == before
    print("selftest ok")


def main():
    parser = argparse.ArgumentParser(description="Refresh the contribution chart in assets/.")
    parser.add_argument("--login", default=os.environ.get("GITHUB_REPOSITORY_OWNER"), help="account to read (default: GITHUB_REPOSITORY_OWNER)")
    parser.add_argument("--assets", default=ASSETS, help="folder that holds the two SVG files")
    parser.add_argument("--from-json", metavar="FILE", help="use a saved response instead of the API")
    parser.add_argument("--dump-json", metavar="FILE", help="save the checked response and stop")
    parser.add_argument("--selftest", action="store_true")
    args = parser.parse_args()
    if args.selftest:
        return selftest()
    try:
        response = json.loads(Path(args.from_json).read_bytes()) if args.from_json else fetch(args.login, os.environ.get("GITHUB_TOKEN"))
        weeks = validate(response)
        if args.dump_json:
            Path(args.dump_json).write_text(json.dumps(as_response(weeks), indent=1) + "\n", encoding="utf-8", newline="\n")
            return print("response checked and saved")
        print("updated: " + (", ".join(update(args.assets, weeks)) or "nothing, the chart is current"))
    except (ValueError, OSError, http.client.HTTPException) as error:
        sys.exit(f"update_chart: {error}")


if __name__ == "__main__":
    main()
