# -*- coding: utf-8 -*-
"""静态校验生成结果。"""
import collections
import re
from pathlib import Path

from lxml import html

import mapdata

ROOT = Path(__file__).resolve().parent.parent
PAGE = ROOT / "01_线性代数知识总结与思维导图.html"


def main() -> None:
    doc = html.parse(str(PAGE)).getroot()
    ids = [x.get("id") for x in doc.xpath("//*[@id]")]
    dup = [k for k, v in collections.Counter(ids).items() if v > 1]
    print("duplicate ids:", dup)

    toc = doc.xpath('//aside[contains(@class,"sidebar")]//a/@data-target')
    missing = [t for t in toc if t not in ids]
    print("toc targets:", len(toc), "missing:", missing)

    anchors = set()
    for el in doc.xpath("//*[@id]"):
        anchors.add("#" + el.get("id"))

    def walk(n, out):
        out.append(n)
        for c in n.get("children", []):
            walk(c, out)

    nodes = []
    walk(mapdata.TREE, nodes)
    bad_anchors = [(n["id"], n["anchor"]) for n in nodes if n.get("anchor") and n["anchor"] not in anchors]
    print("tree nodes:", len(nodes), "bad anchors:", bad_anchors[:10], "count", len(bad_anchors))

    graph_ids = {n["id"] for n in mapdata.GRAPH_NODES}
    bad_edges = [e for e in mapdata.GRAPH_EDGES if e[0] not in graph_ids or e[1] not in graph_ids]
    print("graph nodes/edges:", len(graph_ids), len(mapdata.GRAPH_EDGES), "bad edges:", bad_edges)

    # 公式内的中文（KaTeX 可能缺字形）
    text = PAGE.read_text(encoding="utf-8")
    cjk_in_math = re.findall(r"\$[^$]*[\u4e00-\u9fff][^$]*\$", text)
    print("math with CJK:", len(cjk_in_math))
    for s in cjk_in_math[:8]:
        print("  ", s[:100])

    # 简单的数学定界符配平
    print("dollar count:", text.count("$"), "even:", text.count("$") % 2 == 0)


if __name__ == "__main__":
    main()