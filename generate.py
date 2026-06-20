#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成《渐与悟》GitHub Pages 静态网站 - 可靠版
"""

import os
import re

OUTPUT_DIR = "D:/工作/数字分身/website"
MD_FILE = "D:/工作/数字分身/渐与悟.md"

SLUG_MAP = {
    "渐·巫": "zhang1", "渐·甲": "zhang2", "渐·观": "zhang3",
    "渐·场": "zhang4", "渐·误差": "zhang5", "渐·分形": "zhang6",
    "渐·接口": "zhang7", "渐·乾坤": "zhang8", "渐·虚数": "zhang9",
    "渐·封印": "zhang10", "渐·时": "zhang11", "渐·法": "zhang12",
    "悟": "zhang13",
}

def parse_md(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
    lines = content.split('\n')
    chapters = []
    current_title = None
    current_lines = []
    for line in lines:
        match = re.match(r'^## (.+)$', line)
        if match:
            if current_title is not None:
                chapters.append((current_title, '\n'.join(current_lines)))
            current_title = match.group(1).strip()
            current_lines = []
        else:
            if current_title is not None:
                current_lines.append(line)
    if current_title is not None:
        chapters.append((current_title, '\n'.join(current_lines)))
    return chapters

def convert_content(md_text):
    """把章节 markdown 内容转为 HTML"""
    lines = md_text.split('\n')
    html_parts = []
    table_rows = []
    in_table = False

    def commit_table():
        nonlocal table_rows, in_table
        if not table_rows:
            return ''
        # 过滤分隔线
        filtered = []
        for row in table_rows:
            cells = [c.strip() for c in row.split('|') if c.strip()]
            if cells and all(re.match(r'^-+$', c) for c in cells):
                continue
            if cells:
                filtered.append(cells)
        if not filtered:
            table_rows = []
            in_table = False
            return ''
        out = '<table>\n'
        out += '<tr>' + ''.join(f'<th>{c}</th>' for c in filtered[0]) + '</tr>\n'
        for row in filtered[1:]:
            out += '<tr>' + ''.join(f'<td>{c}</td>' for c in row) + '</tr>\n'
        out += '</table>\n'
        table_rows = []
        in_table = False
        return out

    for line in lines:
        stripped = line.strip()
        # 表格行
        if '|' in stripped and stripped.startswith('|'):
            if not in_table:
                in_table = True
            table_rows.append(stripped)
            continue
        else:
            if in_table:
                t = commit_table()
                if t:
                    html_parts.append(t)

        # 分隔线
        if re.match(r'^---+$', stripped):
            html_parts.append('<hr>')
            continue
        # 空行跳过
        if stripped == '':
            continue
        # 普通文本行
        text = line
        text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
        html_parts.append(f'<p>{text}</p>')

    if in_table:
        t = commit_table()
        if t:
            html_parts.append(t)

    return '\n'.join(html_parts)


def make_page(title, content_html, prev_info, next_info, page_type="chapter"):
    slug = SLUG_MAP.get(title, "zhang1")
    page_class = f" {page_type}" if page_type != "chapter" else " chapter"

    nav_top = ""
    if page_type == "chapter":
        nav_top = """
        <nav class="nav-links">
            <a href="contents.html">目录</a>
            <a href="index.html">首页</a>
        </nav>"""

    prev_link = ""
    next_link = ""
    if prev_info:
        p_title, p_slug = prev_info
        prev_link = f'<a href="{p_slug}.html" class="nav-arrow prev">← {p_title}</a>\n'
    if next_info:
        n_title, n_slug = next_info
        next_link = f'<a href="{n_slug}.html" class="nav-arrow next">{n_title} →</a>\n'
    nav_bottom = ""
    if prev_link or next_link:
        nav_bottom = f'<nav class="prev-next">\n{prev_link}{next_link}</nav>\n'

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} - 渐与悟</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <div class="container{page_class}">
        {nav_top}
        <header>
            <h1>渐与悟</h1>
            <p class="subtitle">无限逼近意会，构成的形，用观破掉。</p>
        </header>
        <main>
            <article>
                <h2>{title}</h2>
                <div class="content">
{content_html}
                </div>
            </article>
        </main>
        {nav_bottom}
        <footer>
            <p>探索范与远行范 推演 · 二〇二六年六月</p>
        </footer>
    </div>
</body>
</html>"""


def make_index(chapters):
    items = '\n'.join(f'                <li><a href="{SLUG_MAP.get(t, "zhang1")}.html">{t}</a></li>' for t, _ in chapters)
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>渐与悟</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <div class="container home">
        <header>
            <h1>渐与悟</h1>
            <p class="subtitle">无限逼近意会，构成的形，用观破掉。</p>
        </header>
        <main>
            <div class="intro">
                <p>甲是天干第一位，也是遁甲里逃掉的那个。</p>
                <p>他觉得自己就是那根逃掉的蓍草——不属于四十九的规则，但又从规则里长出来。</p>
                <p><strong>遁去的一，是世界活着的证明。</strong></p>
            </div>
            <div class="start-reading">
                <a href="zhang1.html" class="btn">开始阅读</a>
                <a href="contents.html" class="btn btn-secondary">目录</a>
            </div>
            <div class="chapters-preview">
                <h3>章节目录</h3>
                <ol>
{items}
                </ol>
            </div>
        </main>
        <footer>
            <p>探索范与远行范 推演 · 二〇二六年六月</p>
        </footer>
    </div>
</body>
</html>"""


def make_contents(chapters):
    items = '\n'.join(f'                <li><a href="{SLUG_MAP.get(t, "zhang1")}.html">{t}</a></li>' for t, _ in chapters)
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>目录 - 渐与悟</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <div class="container contents">
        <nav class="nav-links">
            <a href="index.html">首页</a>
        </nav>
        <header>
            <h1>目录</h1>
            <p class="subtitle">无限逼近意会，构成的形，用观破掉。</p>
        </header>
        <main>
            <ol class="contents-list">
{items}
            </ol>
        </main>
        <footer>
            <p>探索范与远行范 推演 · 二〇二六年六月</p>
        </footer>
    </div>
</body>
</html>"""


def make_css():
    return """/* 渐与悟 - 样式表 */

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: "Noto Serif SC", "Source Han Serif SC", "STSong", "SimSun", serif;
    background-color: #faf8f5;
    color: #2c2c2c;
    line-height: 2;
    letter-spacing: 0.05em;
}

.container {
    max-width: 720px;
    margin: 0 auto;
    padding: 40px 24px 60px;
}

/* 头部 */
header {
    text-align: center;
    margin-bottom: 48px;
    padding-bottom: 32px;
    border-bottom: 1px solid #d4c5a9;
}

header h1 {
    font-size: 2.2em;
    font-weight: 700;
    color: #3a3028;
    letter-spacing: 0.15em;
    margin-bottom: 12px;
}

.subtitle {
    font-size: 1em;
    color: #8a7e6e;
    font-style: italic;
    letter-spacing: 0.1em;
}

/* 导航 */
.nav-links {
    text-align: center;
    margin-bottom: 24px;
    font-size: 0.9em;
}

.nav-links a {
    color: #8a7e6e;
    text-decoration: none;
    margin: 0 12px;
    transition: color 0.2s;
}

.nav-links a:hover {
    color: #3a3028;
    text-decoration: underline;
}

/* 首页 */
.home .intro {
    text-align: center;
    font-size: 1.15em;
    margin: 48px 0;
    color: #4a4038;
}

.home .intro p {
    margin-bottom: 16px;
}

.start-reading {
    text-align: center;
    margin: 48px 0;
}

.btn {
    display: inline-block;
    padding: 12px 36px;
    background-color: #3a3028;
    color: #faf8f5;
    text-decoration: none;
    border-radius: 4px;
    font-size: 1em;
    margin: 0 8px;
    transition: background-color 0.2s;
    letter-spacing: 0.1em;
}

.btn:hover {
    background-color: #5a4e3e;
}

.btn-secondary {
    background-color: #d4c5a9;
    color: #3a3028;
}

.btn-secondary:hover {
    background-color: #c4b599;
}

.chapters-preview {
    margin-top: 48px;
    padding-top: 32px;
    border-top: 1px solid #d4c5a9;
}

.chapters-preview h3 {
    text-align: center;
    font-size: 1.1em;
    color: #8a7e6e;
    margin-bottom: 20px;
    letter-spacing: 0.1em;
}

.chapters-preview ol {
    list-style: none;
    padding: 0;
}

.chapters-preview li {
    text-align: center;
    padding: 8px 0;
    font-size: 1.05em;
}

.chapters-preview a {
    color: #3a3028;
    text-decoration: none;
    transition: color 0.2s;
}

.chapters-preview a:hover {
    color: #8a7e6e;
    text-decoration: underline;
}

/* 目录页 */
.contents-list {
    list-style: none;
    padding: 0;
}

.contents-list li {
    padding: 14px 0;
    border-bottom: 1px solid #e8e0d0;
    font-size: 1.1em;
}

.contents-list a {
    color: #3a3028;
    text-decoration: none;
    transition: color 0.2s;
}

.contents-list a:hover {
    color: #8a7e6e;
    text-decoration: underline;
}

/* 章节页 */
.chapter header h2 {
    font-size: 1.6em;
    text-align: center;
    margin: 32px 0;
    color: #3a3028;
    letter-spacing: 0.1em;
}

.content {
    font-size: 1.05em;
    color: #3a3028;
}

.content p {
    margin-bottom: 20px;
    text-indent: 2em;
}

.content strong {
    color: #5a3e2b;
    font-weight: 700;
}

.content table {
    width: 100%;
    border-collapse: collapse;
    margin: 20px 0;
    font-size: 0.95em;
}

.content table th,
.content table td {
    border: 1px solid #d4c5a9;
    padding: 8px 12px;
    text-align: center;
}

.content table th {
    background-color: #f0ebe3;
}

.content hr {
    border: none;
    border-top: 1px solid #d4c5a9;
    margin: 32px 0;
}

/* 前后导航 */
.prev-next {
    display: flex;
    justify-content: space-between;
    margin: 48px 0 32px;
    padding-top: 24px;
    border-top: 1px solid #d4c5a9;
}

.nav-arrow {
    color: #8a7e6e;
    text-decoration: none;
    font-size: 0.95em;
    transition: color 0.2s;
    max-width: 45%;
}

.nav-arrow:hover {
    color: #3a3028;
}

/* 页脚 */
footer {
    text-align: center;
    margin-top: 48px;
    padding-top: 24px;
    border-top: 1px solid #d4c5a9;
    color: #8a7e6e;
    font-size: 0.85em;
    letter-spacing: 0.05em;
}

/* 响应式 */
@media (max-width: 600px) {
    .container {
        padding: 24px 16px 40px;
    }

    header h1 {
        font-size: 1.6em;
    }

    .chapter header h2 {
        font-size: 1.3em;
    }

    .content p {
        text-indent: 1.5em;
    }

    .prev-next {
        flex-direction: column;
        gap: 12px;
    }

    .nav-arrow {
        max-width: 100%;
    }
}
"""


def main():
    chapters = parse_md(MD_FILE)
    print(f"找到 {len(chapters)} 个章节")

    # 写 CSS
    css_path = os.path.join(OUTPUT_DIR, "style.css")
    with open(css_path, "w", encoding="utf-8") as f:
        f.write(make_css())
    print("✓ style.css")

    # 写首页
    idx_path = os.path.join(OUTPUT_DIR, "index.html")
    with open(idx_path, "w", encoding="utf-8") as f:
        f.write(make_index(chapters))
    print("✓ index.html")

    # 写目录页
    con_path = os.path.join(OUTPUT_DIR, "contents.html")
    with open(con_path, "w", encoding="utf-8") as f:
        f.write(make_contents(chapters))
    print("✓ contents.html")

    # 写各章节页
    for i, (title, md_content) in enumerate(chapters):
        slug = SLUG_MAP.get(title, f"zhang{i+1}")
        prev_info = (chapters[i-1][0], SLUG_MAP.get(chapters[i-1][0])) if i > 0 else None
        next_info = (chapters[i+1][0], SLUG_MAP.get(chapters[i+1][0])) if i < len(chapters)-1 else None

        content_html = convert_content(md_content)
        html = make_page(title, content_html, prev_info, next_info)

        filepath = os.path.join(OUTPUT_DIR, f"{slug}.html")
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"✓ {slug}.html ({title})")

    print(f"\n✅ 全部完成，文件在：{OUTPUT_DIR}")

if __name__ == "__main__":
    main()
