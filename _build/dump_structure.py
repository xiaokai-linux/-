# -*- coding: utf-8 -*-
import json
import os
from lxml import html

out = []
for f in ["01_线性代数知识总结与思维导图.html",
          "02_线性代数期末练习与自测.html",
          "03_线性代数考前60分钟速览.html"]:
    d = html.parse(f).getroot()
    out.append({
        "file": f,
        "size_kb": round(os.path.getsize(f) / 1024),
        "title": d.xpath("//title/text()"),
        "h2": [''.join(h.itertext()).strip() for h in d.xpath("//h2")],
        "h3": [''.join(h.itertext()).strip() for h in d.xpath("//h3")],
        "tables": len(d.xpath("//table")),
    })
print(json.dumps(out, ensure_ascii=False, indent=2))
open("_build/structure.json", "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, indent=2))