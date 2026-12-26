# -*- coding: utf-8 -*-
r"""《苕溪漁隱叢話》竖排雕版 1 册 + 独立总目 生成器（2026-12-26）。

定稿版式（与《劇談錄》《北夢瑣言》《陶庵夢憶》《搜神記》《唐詩紀事》同套）：
  · 每段只写一行 \hspace*{2em}…\\，折列全交 class；末段 \par 收尾。
  · 宫墙红 #9A2E2E 版框 + class 原生 title 框钤印 + 书口 18pt/16pt \hfil 居中。
  · 封面标题 2.0 倍（54.4pt）；提要/序/卷题独占列并换页；门类/人物小标题独占列不换页。
  · 底本：D:/git/core-books/笔记/苕溪渔隐丛话-宋-胡仔.txt
    （UTF-8，简体为主，四库提要 + 前集序 + 前集六十卷 + 后集序 + 后集四十卷）。
  · 清洗：opencc s2t（保护说义「云」）、PUA→□、OCR 噪声→□、字体缺字形→□；
    现代标点 → 圆圈句读，四库馆臣 696 处校勘夹注由半角 () 转全角（）保留，
    便于与正文区分；引号按系列既定口径剥除。
  · 目录：提要 + 前集序 + 前集卷一~六十 + 後集序 + 後集卷一~四十，共 103 条；
    252 个门类/人物小标题作卷内小标题（\shiren），不换页、不入总目。
"""
import collections
import pathlib
import re
import shutil
import subprocess

import opencc

BASE = pathlib.Path(__file__).resolve().parent
ROOT = BASE.parent
OUT = ROOT / "源码"
DIST = ROOT / "成品"
SRC = pathlib.Path("D:/git/core-books/笔记/苕溪渔隐丛话-宋-胡仔.txt")
SEAL = ROOT / "模板" / "yshs.png"
MAIN_FONT_PATH = "C:/Users/Administrator/texmf/fonts/opentype/public/GenRyuMin2TW/"
XIELATEX = "xelatex"

CN = "一二三四五六七八九十"
BOX = "□"
HOLD = "\x02"
HOLD_YU = "\x03"
CC = opencc.OpenCC("s2t")
KEEP_SYMBOLS = set("，。、：；？！《》【】○◇·□（）“”‘’﹔")
NO_TITLE_PUNCT = set("，。、：；？！“”‘’「」『』（）()《》【】—…·")
VOL_RE = re.compile(r"^卷第[一二三四五六七八九十百]+$")
TITLE_MAX_HAN = 16

PREAMBLE = r"""\documentclass{zhvt-classic}
\usepackage{xcolor}
\usepackage{graphicx}
\definecolor{gongqianghong}{HTML}{9A2E2E}
\ExplSyntaxOn
\color_set:nnn { gongqianghong } { HTML } { 9A2E2E }
\ExplSyntaxOff
\zhvtset{
  grid color       = gongqianghong,
  main font        = GenRyuMin2TW-SB,
  main font path   = @MAIN_FONTPATH@,
  jiazhu font      = GenRyuMin2TW-M,
  jiazhu font path = @MAIN_FONTPATH@,
  shukou page number chars = 3,
  shukou title chars = 4,
}

\title{苕溪漁隱叢話}[@DISPLAY@][2.0]
\author{宋·胡仔　撰}
\maker{闲叟漫记·重製}

\ExplSyntaxOn
\AtBeginDocument{
  \dim_set:Nn \l__zhvt_shukou_chapter_title_start_dim
    { \l__zhvt_shukou_title_height_dim + \l__zhvt_font_size_dim * 2 }
  \dim_set:Nn \l__zhvt_shukou_page_number_start_dim
    { \l__zhvt_shukou_chapter_title_start_dim + \l__zhvt_shukou_chapter_title_height_dim }
}
\NewDocumentCommand { \smartclear } { } {
  \int_compare:nNnTF { \value{thisframe} } = { 2 }
    { \newpage\newpage }
    { \clearpage }
}
\ExplSyntaxOff

\ExplSyntaxOn
% 卷/提要/序题命令：#1=书口短题，#2=卷端完整题；目录单列
\NewDocumentCommand { \juan } { mm } {
  \smartclear
  \tl_set:Nn \l__zhvt_chapter_title_tl { #1 }
  \tl_set:Nn \l_tmpa_tl { #2 }
  \tl_set:Nx \l_tmpb_tl { \zhnum { page } }
  \tl_put_left:Nn \l_tmpb_tl { \hspace { 1em } }
  \tl_put_left:Nn \l_tmpb_tl { #2 }
  \tl_put_left:Nn \l_tmpb_tl { \par \hspace { 2em } \fontsize{27.2pt}{14.4mm}\selectfont }
  \addtocontents { toc } { \l_tmpb_tl }
  \skip_horizontal:n { \l__zhvt_font_size_dim * 4 }
  \l_tmpa_tl
  \par
  \thispagestyle { empty }
}
% 门类/人物小标题：独占一列，不换页、不入总目
\NewDocumentCommand { \shiren } { m } {
  \skip_horizontal:n { \l__zhvt_font_size_dim * 4 }
  #1
  \par
}
\ExplSyntaxOff

\begin{document}
\xeCJKDeclareCharClass{CJK}{"25A1,"25CB,"25C7,"25CE}

\ExplSyntaxOn
\cs_set_protected:Npn \__zhvt_set_shukou_content: {
  \setstaticcontents * { title } {
    \vbox_to_ht:nn { \l__zhvt_baseline_skip_dim } {
      \vskip 14.2pt
      \hbox_to_wd:nn { \l__zhvt_shukou_title_height_dim } {
        \hfil
        \rotatebox [ origin = c ] { 90 } {
          \includegraphics [ width = 7mm , height = 33.8mm ] { yshs.png }
        }
        \hfil
      }
    }
  }
  \setdynamiccontents * { chapter }
  { \color{gongqianghong} \vbox { \vskip 8.2pt \hbox to \l__zhvt_shukou_chapter_title_height_dim
      { \hfil \fontsize{18pt}{18pt}\selectfont 苕溪 \quad \l__zhvt_chapter_title_tl \hfil } } }
  \setdynamiccontents * { page~number }
  { \color{gongqianghong} \vbox { \vskip 9.2pt \hbox to \l__zhvt_shukou_page_number_height_dim
      { \hfil \fontsize{16pt}{16pt}\selectfont \zhnum { page } \hfil } } }
}
\__zhvt_set_shukou_content:
\ExplSyntaxOff

\maketitle
\tableofcontents
"""


TOC_PREAMBLE_EXTRA = r"""
\RenewDocumentCommand \tableofcontents { } {
  \clearpage
  目錄
  \input{mulu.toc}
  \clearpage
}
"""


def head(display):
    return (PREAMBLE.replace("@MAIN_FONTPATH@", MAIN_FONT_PATH)
                    .replace("@DISPLAY@", display))


def int2cn(n):
    d = "零一二三四五六七八九"
    s = ""
    if n >= 1000:
        a, n = divmod(n, 1000)
        s += (d[a] if a > 1 else "") + "千"
        if n == 0:
            return s
        if n < 100:
            s += "零"
    if n >= 100:
        a, n = divmod(n, 100)
        s += (d[a] if a > 1 else "") + "百"
        if n == 0:
            return s
        if n < 10:
            s += "零"
    if n >= 10:
        a, n = divmod(n, 10)
        s += (d[a] if a > 1 else "") + "十"
    if n:
        s += d[n]
    return s


def cn2int(s):
    s = s.replace("零", "").replace("〇", "")
    d = {c: i for i, c in enumerate(CN, 1)}
    total = 0
    if "千" in s:
        a, b = s.split("千", 1)
        total += (d.get(a, 1) if a else 1) * 1000
        s = b
    if "百" in s:
        a, b = s.split("百", 1)
        total += (d.get(a, 1) if a else 1) * 100
        s = b
    if "十" in s:
        a, b = s.split("十", 1)
        total += (d.get(a, 1) if a else 1) * 10
        s = b
    if s:
        total += d.get(s, 0)
    return total


def is_pua(c):
    return "\ue000" <= c <= "\uf8ff"


def is_han(c):
    return "\u4e00" <= c <= "\u9fff" or 0x3400 <= ord(c) <= 0x4DBF or ord(c) > 0x20000


def load_cmap():
    from fontTools.ttLib import TTFont
    return TTFont(str(pathlib.Path(MAIN_FONT_PATH) / "GenRyuMin2TW-SB.otf")).getBestCmap()


SPEAK_BEFORE = set("》”』云曰载书诗序记传奏表疏启铭赞颂赋歌行词句章篇韵语话评议论按注考称谓言志集")
# 「余」默认视为第一人称保留；仅明确的「剩餘 / 数量溢出 / 地名」转「餘」
YU_PRE = set("一二三四五六七八九十百千万几数两其留剩多无空有周")
YU_POST = set("年月日载家人口户篇字句卷首章里顷亩石斗升钱贯金岁时刻杭丈头"
              "音韵味力恨绪泽辉光香波寒辈沥")
YU_PUNCT = set("，。、：；？！“”‘’《》（）() \n　")


def to_fan(s):
    """s2t 转换，保护说义「云」与第一人称「余」，避免因简繁一字多义误改。"""
    out = []
    for i, c in enumerate(s):
        if c == "云":
            nxt = s[i + 1] if i + 1 < len(s) else ""
            prv = s[i - 1] if i else ""
            if nxt in "：“‘":
                keep = True
            elif nxt in "。，、":
                keep = (prv in SPEAK_BEFORE) or (prv in "，。、：；“”《》 \n　")
            else:
                keep = (not nxt) or (not is_han(nxt)) or nxt == "云"
            out.append(HOLD if keep else "雲")
        elif c == "余":
            prv = s[i - 1] if i else ""
            nxt = s[i + 1] if i + 1 < len(s) else ""
            ctx = s[max(0, i - 6):i + 7]
            to_yu = (prv in YU_PRE) or (nxt in YU_POST and prv not in YU_PUNCT
                                        and not any(k in ctx for k in "曰云谓余"))
            out.append("余" if to_yu else HOLD_YU)
        else:
            out.append(c)
    return (CC.convert("".join(out))
            .replace(HOLD, "云").replace(HOLD_YU, "余"))


def clean_text(s, log):
    def ctx(tok):
        i = s.find(tok)
        if i < 0:
            return s[:80]
        a, b = max(0, i - 18), min(len(s), i + len(tok) + 22)
        return ("…" if a else "") + s[a:b] + ("…" if b < len(s) else "")

    s = s.replace("…", "")
    s = s.replace("．", "。").replace(":", "：")
    s = s.replace("(", "（").replace(")", "）")

    rest = [c for c in s if is_pua(c)]
    if rest:
        for c in set(rest):
            log[("PUA→□", "U+%04X %s" % (ord(c), ctx(c)))] += rest.count(c)
        s = "".join(BOX if is_pua(c) else c for c in s)

    while "々" in s:
        s2 = re.sub(r"(.)々", lambda m: m.group(1) * 2, s)
        if s2 == s:
            s = s.replace("々", BOX)
            break
        s = s2

    bad = [c for c in s if not is_han(c) and c not in KEEP_SYMBOLS and not c.isspace()]
    if bad:
        for c in set(bad):
            log[("OCR噪聲→□", "%s %s" % (c, ctx(c)))] += bad.count(c)
        s = "".join(BOX if (not is_han(c) and c not in KEEP_SYMBOLS and not c.isspace()) else c
                    for c in s)
    return s.strip()


def check_glyphs(s, log, cmap):
    miss = sorted({c for c in s if is_han(c) and ord(c) not in cmap})
    if miss:
        for c in miss:
            i = s.find(c)
            ctx = ("…" if i > 25 else "") + s[max(0, i - 25):min(len(s), i + 65)]
            log[("字体缺字形→□", "%s U+%04X %s" % (c, ord(c), ctx))] += s.count(c)
        for c in miss:
            s = s.replace(c, BOX)
    return s


def to_judu(s):
    for ch in "“”‘’（）()…—「」『』〈〉":
        if ch in "（）":
            continue  # 校勘夹注括号保留，与正文区分
        s = s.replace(ch, "")
    s = s.replace("：", "。").replace("！", "。").replace("？", "。")
    s = s.replace("；", "、").replace("，", "、")
    s = s.replace(":", "。").replace("!", "。").replace("?", "。")
    s = s.replace(",", "、").replace(".", "。")
    s = s.replace("‧", "·").replace("﹔", "；")
    return s


def han_count(s):
    return sum(1 for c in s if "\u4e00" <= c <= "\u9fff")


def is_shiren_line(t):
    if any(c in NO_TITLE_PUNCT for c in t):
        return False
    return 0 < han_count(t) <= TITLE_MAX_HAN


def short_title(title):
    """书口短题（≤4 字）：前集卷第五十九 → 前卷五十九，提要/序 → 提要/前序/後序。"""
    if title == "提要":
        return "提要"
    if title == "前集序":
        return "前序"
    if title == "後集序":
        return "後序"
    m = re.match(r"^(前集|後集)卷第(.+)$", title)
    if m:
        return ("前" if m.group(1) == "前集" else "後") + "卷" + m.group(2)
    return title[:4]


def parse():
    lines = open(SRC, encoding="utf-8").read().splitlines()
    cmap = load_cmap()
    log = collections.Counter()

    items = []
    part = "前集"
    i = 0
    last_juan = None
    while i < len(lines):
        t = lines[i].strip().replace("\ufeff", "")
        i += 1
        if not t:
            continue
        if t == "苕溪渔隐丛话" or t == "目录":
            continue

        # 后集分界：「后卷」＋「序」
        if t == "后卷":
            part = "後集"
            continue
        if part == "後集" and t == "序" and not items:
            continue  # 尚未遇到前集，防误判；实际此处 items 非空

        if part == "前集" and t == "前卷序":
            title = "前集序"
            items.append(("juan", short_title(title), title))
            last_juan = title
            continue

        if VOL_RE.match(t):
            # 底本每卷题重复两行，第二行跳过
            if t == last_juan:
                continue
            title = part + t
            items.append(("juan", short_title(title), title))
            last_juan = t
            continue

        if t == "提要":
            items.append(("juan", "提要", "提要"))
            last_juan = "提要"
            continue

        # 后集序正文紧接「后卷」「序」两行之后
        if part == "後集" and t == "序" and last_juan != "後集序":
            title = "後集序"
            items.append(("juan", short_title(title), title))
            last_juan = title
            continue

        c = to_judu(to_fan(clean_text(t, log)))
        c = check_glyphs(c, log, cmap)
        if not c:
            continue

        if is_shiren_line(t):
            items.append(("shiren", "", c))
        else:
            items.append(("para", "", c))
    return items, log


def body_lines(items):
    out = []
    nchar = npara = nentry = 0
    for kind, short, text in items:
        if kind == "juan":
            out.append("\\juan{%s}{%s}" % (short, text))
            nentry += 1
        elif kind == "shiren":
            out.append("\\shiren{%s}" % text)
            nentry += 1
        else:
            out.append("\\hspace*{2em}%s" % text)
            npara += 1
            nchar += han_count(text)
    for i in range(len(out) - 1, -1, -1):
        if out[i].startswith("\\hspace*{2em}"):
            out[i] += "\\par"
            break
    return out, nentry, nchar, npara


def slim_aux(aux_path):
    if not aux_path.exists():
        return 0
    lines = aux_path.read_text(encoding="utf-8", errors="replace").splitlines(True)
    keep = [l for l in lines if not l.startswith("\\new@label@record{draw.")]
    n = len(lines) - len(keep)
    if n:
        aux_path.write_text("".join(keep), encoding="utf-8")
    return n


def compile_tex(tex_path, jobname, passes=1):
    cwd = str(tex_path.parent)
    log = ""
    for _ in range(passes):
        r = subprocess.run([XIELATEX,
                            "-cnf-line=pool_size=12000000",
                            "-cnf-line=save_size=2000000",
                            "-cnf-line=main_memory=20000000",
                            "-interaction=nonstopmode", "-jobname", jobname,
                            "-output-directory", cwd, str(tex_path)],
                           capture_output=True, cwd=cwd)
        log = r.stdout.decode("utf-8", "ignore") + r.stderr.decode("utf-8", "ignore")
    pdf = pathlib.Path(cwd) / (jobname + ".pdf")
    pages = -1
    if pdf.exists():
        try:
            import pymupdf
            with pymupdf.open(str(pdf)) as d:
                pages = len(d)
        except Exception:
            pages = -1
    return pages, log


def pad_toc(toc_path, width=13, cell="\u3000"):
    lines = toc_path.read_text(encoding="utf-8").splitlines()
    out = []
    n = 0
    for line in lines:
        m = re.search(r"(selectfont )(.+?)(\\hspace\s*\{1em\})", line)
        if not m:
            out.append(line)
            continue
        title = "".join(m.group(2).split()).replace("\u3000", "")
        title_han = sum(1 for c in title if "\u4e00" <= c <= "\u9fff")
        k = max(0, width - title_han)
        if k:
            n += 1
        line = line[:m.start(2)] + title + cell * k + m.group(3) + line[m.end(3):]
        out.append(line)
    toc_path.write_text("\n".join(out) + "\n", encoding="utf-8")
    return n


def fix_toc_pages(pdf_path, toc_path, skip_pages=0):
    """从 PDF 按「独占一行」精确回查各章节标题的物理页。"""
    import pymupdf
    with pymupdf.open(str(pdf_path)) as d:
        lines = toc_path.read_text(encoding="utf-8").splitlines()
        targets = []
        for i, line in enumerate(lines):
            m = re.search(r"selectfont (.+?)\s*\\hspace\s*\{1em\}(\S+)", line)
            if m:
                targets.append((i, "".join(m.group(1).split()).replace("\u3000", ""),
                                cn2int(m.group(2))))
        found = {}
        for p in range(skip_pages, len(d)):
            cs = []
            for b in d[p].get_text("rawdict")["blocks"]:
                for l in b.get("lines", []):
                    for s in l["spans"]:
                        for c in s["chars"]:
                            cs.append((c["c"], c["bbox"][1]))
            for _, title, _ in targets:
                if title in found:
                    continue
                L = len(title)
                for i in range(len(cs) - L + 1):
                    if "".join(c for c, _ in cs[i:i + L]) != title:
                        continue
                    ys = [y for _, y in cs[i:i + L]]
                    if max(ys) - min(ys) > 2:
                        continue
                    if i > 0 and abs(cs[i - 1][1] - ys[0]) < 8:
                        continue
                    if i + L < len(cs) and abs(cs[i + L][1] - ys[-1]) < 8:
                        continue
                    found[title] = p + 1
                    break
        fixed = 0
        for i, title, old in targets:
            hit = found.get(title)
            if hit and hit != old:
                line = lines[i]
                m = re.search(r"(\\hspace\s*\{1em\})(\S+)", line)
                lines[i] = line[:m.start(2)] + int2cn(hit) + line[m.end(2):]
                fixed += 1
    toc_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return fixed


def write_logs(log):
    lines = ["《苕溪漁隱叢話》底本清洗汇总",
             "底本：D:/git/core-books/笔记/苕溪渔隐丛话-宋-胡仔.txt",
             "口径：PUA→□、OCR 噪聲→□、字体缺字形→□；opencc s2t 简繁转换"
             "（保护说义「云」与第一人称「余」，仅「其余/百余/余味」等转「餘」）；"
             "半角夹注括号 ()→全角（）保留，引号剥除，"
             "现代标点 → 圆圈句读（保留《》【】○◇）。",
             "=" * 72, ""]
    by_kind = collections.defaultdict(list)
    for (kind, tok), n in log.most_common():
        by_kind[kind].append((tok, n))
    for kind, items_ in by_kind.items():
        lines.append("【%s】共 %d 类 / %d 处" % (kind, len(items_), sum(x[1] for x in items_)))
        for tok, n in items_[:60]:
            lines.append("   %-24s × %d" % (tok[:24], n))
        if len(items_) > 60:
            lines.append("   … 其余 %d 类" % (len(items_) - 60))
        lines.append("")
    (BASE / "清洗汇总.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    items, log = parse()
    write_logs(log)
    njuan = sum(1 for k, _, _ in items if k == "juan")
    nshiren = sum(1 for k, _, _ in items if k == "shiren")
    nchar = sum(han_count(t) for k, _, t in items if k == "para")
    npara = sum(1 for k, _, t in items if k == "para")
    print("卷/序 %d | 门类小标题 %d | 段 %d | 汉字 %d | 清洗类别 %d" %
          (njuan, nshiren, npara, nchar, len(log)), flush=True)
    shutil.copyfile(SEAL, OUT / "yshs.png")

    body, _, _, _ = body_lines(items)
    tex = head("苕溪漁隱叢話") + "\n" + "\n".join(body) + "\n\\end{document}\n"
    tex_path = OUT / "苕溪漁隱叢話.tex"
    tex_path.write_text(tex, encoding="utf-8")
    pages, lg = compile_tex(tex_path, "tiaoxiyuyin")
    over = lg.count("Overfull")
    missing = lg.count("Missing character")
    err = len(re.findall(r"^!", lg, re.M))
    print("正文: %d 页 (Overfull %d / Missing %d / Error %d)" %
          (pages, over, missing, err), flush=True)
    if err:
        print("\n".join(l for l in lg.splitlines() if l.startswith("!"))[:2000], flush=True)

    pdf_path = OUT / "tiaoxiyuyin.pdf"
    toc_path = OUT / "tiaoxiyuyin.toc"
    fixed = fix_toc_pages(pdf_path, toc_path, skip_pages=0)
    npad = pad_toc(toc_path)
    print("目录回查：首编修正 %d 处，定长补齐 %d 条" % (fixed, npad), flush=True)
    (OUT / "mulu.toc").write_text(toc_path.read_text(encoding="utf-8"), encoding="utf-8")

    tex2 = (head("苕溪漁隱叢話")
            .replace("\n\\tableofcontents\n", "\n" + TOC_PREAMBLE_EXTRA + "\n\\tableofcontents\n")
            + "\n" + "\n".join(body) + "\n\\end{document}\n")
    tex_path.write_text(tex2, encoding="utf-8")

    for rnd in range(1, 5):
        n_slim = slim_aux(OUT / "tiaoxiyuyin.aux")
        pages, lg = compile_tex(tex_path, "tiaoxiyuyin")
        over = lg.count("Overfull")
        missing = lg.count("Missing character")
        err = len(re.findall(r"^!", lg, re.M))
        print("正文(重编 %d): %d 页 (Overfull %d / Missing %d / Error %d) aux精简 %d" %
              (rnd, pages, over, missing, err, n_slim), flush=True)
        fixed = fix_toc_pages(pdf_path, toc_path, skip_pages=0)
        print("目录二次回查：修正 %d 处" % fixed, flush=True)
        if not fixed:
            break
        pad_toc(toc_path)
        (OUT / "mulu.toc").write_text(toc_path.read_text(encoding="utf-8"), encoding="utf-8")

    toc_text = toc_path.read_text(encoding="utf-8")
    (OUT / "mulu.toc").write_text(toc_text, encoding="utf-8")

    mulu = (head("苕溪漁隱叢話　總目")
            .replace("\n\\tableofcontents\n", "\n" + TOC_PREAMBLE_EXTRA + "\n\\tableofcontents\n")
            + "\n\\end{document}\n")
    mp = OUT / "苕溪漁隱叢話_總目.tex"
    mp.write_text(mulu, encoding="utf-8")
    p2, lg2 = compile_tex(mp, "tiaoxiyuyin_mulu", passes=2)
    print("總目: %d 条 → %d 页 (Overfull %d / Error %d)" %
          (len(toc_text.splitlines()), p2, lg2.count("Overfull"),
           len(re.findall(r"^!", lg2, re.M))), flush=True)

    DIST.mkdir(exist_ok=True)
    shutil.copyfile(pdf_path, DIST / "苕溪漁隱叢話.pdf")
    shutil.copyfile(OUT / "tiaoxiyuyin_mulu.pdf", DIST / "苕溪漁隱叢話_總目.pdf")


if __name__ == "__main__":
    main()
