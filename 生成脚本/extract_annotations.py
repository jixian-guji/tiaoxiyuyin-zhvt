# -*- coding: utf-8 -*-
"""从《苕溪漁隱叢話》底本逐条提取四库馆臣校勘夹注（半角括号 696 处）。"""
import collections
import pathlib
import re

SRC = pathlib.Path("D:/git/core-books/笔记/苕溪渔隐丛话-宋-胡仔.txt")
DIST = pathlib.Path(__file__).resolve().parent.parent / "校勘夹注清单.txt"
VOL_RE = re.compile(r"^卷第[一二三四五六七八九十百]+$")
NOTE_RE = re.compile(r"\(([^()]*)\)")


def main():
    lines = SRC.read_text(encoding="utf-8").splitlines()
    part = "前集"
    cur = "提要"
    last_juan = None
    notes = []

    for ln, raw in enumerate(lines, 1):
        t = raw.strip().replace("\ufeff", "")
        if not t:
            continue
        if t == "后卷":
            part = "後集"
            last_juan = None
            continue
        if t == "前卷序":
            cur = "前集序"
            last_juan = None
            continue
        if t == "提要":
            cur = "提要"
            last_juan = None
            continue
        if t == "序" and part == "後集":
            cur = "後集序"
            last_juan = None
            continue
        if VOL_RE.match(t):
            if t == last_juan:
                continue  # 底本每卷题重复两行
            cur = part + t
            last_juan = t
            continue
        for m in NOTE_RE.finditer(raw):
            note = m.group(1)
            a, b = max(0, m.start() - 16), min(len(raw), m.end() + 16)
            ctx = ("…" if a else "") + raw[a:m.start()] + "【" + note + "】" + raw[m.end():b] + ("…" if b < len(raw) else "")
            ctx = ctx.replace("\u3000", " ").strip()
            notes.append((cur, ln, note, ctx))

    out = []
    out.append("《苕溪漁隱叢話》四庫館臣校勘夾注逐條清單")
    out.append("底本：%s" % SRC)
    out.append("共 %d 處（底本半角 () → 成書全角（）保留；以下為底本原文，成書已轉繁體）" % len(notes))
    out.append("=" * 72)
    out.append("")
    for i, (vol, ln, note, ctx) in enumerate(notes, 1):
        out.append("%03d  [%s · 底本第 %d 行]" % (i, vol, ln))
        out.append("    夾注：%s" % note)
        out.append("    上下文：%s" % ctx)
        out.append("")

    # 附：按卷统计 + 校勘依据关键词统计
    by_vol = collections.Counter(v for v, _, _, _ in notes)
    out.append("=" * 72)
    out.append("附一：各卷夾注分佈（共 %d 個卷／部分）" % len(by_vol))
    for v, n in by_vol.items():
        out.append("  %-16s %d" % (v, n))
    out.append("")
    keys = ["元本", "徐钞本", "旧钞本", "宋本", "今本", "原作", "原无", "校改", "校补", "改正", "衍", "脱"]
    out.append("附二：校勘依據／用例關鍵詞（可重複計數）")
    for k in keys:
        n = sum(1 for _, _, note, _ in notes if k in note)
        if n:
            out.append("  %-10s %d" % (k, n))
    out.append("")
    DIST.write_text("\n".join(out), encoding="utf-8")
    print("共 %d 处 → %s" % (len(notes), DIST))


if __name__ == "__main__":
    main()
