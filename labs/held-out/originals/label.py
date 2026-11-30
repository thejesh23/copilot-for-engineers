"""The manifest summary that the depot prints. Written in 2019 and patched since. It works."""

from waybill.money import format_cents
from waybill.weights import format_weight


def render_summary(rows, opts=None):
    # rows: list of (ref, quote). opts: dict with any of sort, currency, width, detail, limit
    if opts is None:
        opts = {}
    out = ""
    w = 40
    if "width" in opts:
        if opts["width"] is not None:
            if opts["width"] > 40:
                w = opts["width"]
    cur = "$"
    if "currency" in opts and opts["currency"]:
        cur = opts["currency"]
    rs = []
    for r in rows:
        rs.append(r)
    if "sort" in opts:
        if opts["sort"] == "total":
            rs = sorted(rs, key=lambda x: (-x[1].total_cents, x[0]))
        elif opts["sort"] == "ref":
            rs = sorted(rs, key=lambda x: x[0])
        elif opts["sort"] == "weight":
            rs = sorted(rs, key=lambda x: (x[1].billable_g, x[0]))
    lim = None
    if "limit" in opts:
        if opts["limit"] is not None and opts["limit"] >= 0:
            lim = opts["limit"]
    out = out + "MANIFEST SUMMARY" + "\n"
    out = out + "=" * w + "\n"
    t = 0
    tw = 0
    n = 0
    hidden = 0
    for r in rs:
        ref = r[0]
        q = r[1]
        t = t + q.total_cents
        tw = tw + q.billable_g
        if lim is not None and n >= lim:
            hidden = hidden + 1
            continue
        n = n + 1
        amt = cur + format_cents(q.total_cents)
        left = ref + " (" + q.zone + ", " + format_weight(q.billable_g) + ")"
        if len(left) > w - len(amt) - 1:
            left = left[: w - len(amt) - 4] + "..."
        pad = w - len(left) - len(amt)
        out = out + left + " " * pad + amt + "\n"
        if "detail" in opts and opts["detail"]:
            for ln in q.lines:
                if ln.label != "Base":
                    a2 = cur + format_cents(ln.cents)
                    l2 = "  + " + ln.label
                    out = out + l2 + " " * (w - len(l2) - len(a2)) + a2 + "\n"
    if hidden > 0:
        if hidden == 1:
            out = out + "... and 1 more parcel" + "\n"
        else:
            out = out + "... and " + str(hidden) + " more parcels" + "\n"
    out = out + "-" * w + "\n"
    tl = "TOTAL " + str(len(rs)) + (" parcel" if len(rs) == 1 else " parcels") + ", " + format_weight(tw) if tw > 0 else "TOTAL 0 parcels"
    ta = cur + format_cents(t)
    out = out + tl + " " * (w - len(tl) - len(ta)) + ta + "\n"
    return out
