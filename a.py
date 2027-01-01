import datetime
import pathlib
import re


def dfs(path: pathlib.Path):
    res = 0
    if path.is_dir():
        res = max(res, path.stat().st_mtime)
        for p in path.iterdir():
            if p.is_file():
                res = max(res, p.stat().st_mtime)
            elif p.is_dir():
                r = dfs(path=p)
                res = max(res, r)
    return res


def main():
    index_html = pathlib.Path('./index.html')
    assert index_html.is_file()
    lines = index_html.read_text(encoding='utf-8').splitlines()
    for i in range(len(lines)):
        line = lines[i]
        # <li><a href="test/index.html">Test</a></li>
        m = re.fullmatch(r'\s*<li><a href="(.*)/index.html">(.*)</a></li>\s*', line)
        if m is None:
            continue
        dir = pathlib.Path(f'./{m.group(1)}')
        if not dir.is_dir():
            continue
        t = dfs(path=dir)
        t = datetime.datetime.fromtimestamp(t).strftime("%Y-%m-%d %H:%M:%S")
        s = m.group(2)
        if re.fullmatch(r'^.*[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}:[0-9]{2}$', s) is None:
            s = f'{s} {t}'
        else:
            s = f'{s[:-20]} {t}'
        lines[i] = line[:m.start(2)] + s + line[m.end(2):]
    index_html.write_text('\n'.join(lines) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
