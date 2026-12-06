# -*- coding: utf-8 -*-
"""构建公共工具：内嵌 KaTeX、组装 HTML、写文件。"""
from __future__ import annotations

import base64
import re
from pathlib import Path

BUILD = Path(__file__).resolve().parent
ROOT = BUILD.parent
ASSETS = BUILD / "assets"
OUT_SUMMARY = ROOT / "01_线性代数知识总结与思维导图.html"
OUT_QUIZ = ROOT / "02_线性代数期末练习与自测.html"


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def katex_css() -> str:
    """把 KaTeX CSS 中的字体替换为 base64 woff2，保证单文件离线可用。"""
    css = _read(ASSETS / "katex" / "katex.min.css")
    font_dir = ASSETS / "katex" / "fonts"

    def repl(match: re.Match[str]) -> str:
        name = match.group(1)
        data = base64.b64encode((font_dir / f"{name}.woff2").read_bytes()).decode("ascii")
        return f'url(data:font/woff2;base64,{data}) format("woff2")'

    # 只保留 woff2 一项，去掉 woff / ttf 回退，避免 file:// 下的无效请求。
    css = re.sub(
        r'url\(fonts/([A-Za-z0-9_\-]+)\.woff2\) format\("woff2"\)'
        r'(?:,url\(fonts/[^)]+\) format\("(?:woff|truetype)"\))+',
        repl,
        css,
    )
    return css


def katex_js() -> str:
    js = _read(ASSETS / "katex" / "katex.min.js")
    auto = _read(ASSETS / "katex" / "auto-render.min.js")
    # 避免内联脚本被提前闭合
    return (js + "\n" + auto).replace("</script", "<\\/script")


def math_init() -> str:
    return r"""
(function () {
  if (!window.renderMathInElement) return;
  var options = {
    delimiters: [
      {left: '$$', right: '$$', display: true},
      {left: '\\[', right: '\\]', display: true},
      {left: '$', right: '$', display: false},
      {left: '\\(', right: '\\)', display: false}
    ],
    throwOnError: false,
    strict: 'ignore',
    macros: {
      '\\rank': '\\operatorname{rank}',
      '\\tr': '\\operatorname{tr}',
      '\\diag': '\\operatorname{diag}',
      '\\T': '^{\\mathrm{T}}',
      '\\R': '\\mathbb{R}',
      '\\C': '\\mathbb{C}',
      '\\N': '\\mathbb{N}',
      '\\dd': '\\mathrm{d}'
    }
  };
  window.__renderMath = function (root) {
    try { renderMathInElement(root || document.body, options); } catch (e) { console.warn(e); }
  };
  window.__renderMath(document.body);
})();
"""


def page(title: str, css: str, body: str, script: str, extra_class: str = "") -> str:
    return f"""<!DOCTYPE html>
<html lang="zh-CN" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>{title}</title>
<style>
{css}
</style>
</head>
<body class="{extra_class}">
{body}
<script>
{script}
</script>
</body>
</html>
"""


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(f"written: {path}  ({len(text)/1024:.0f} KB)")