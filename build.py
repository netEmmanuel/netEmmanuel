#!/usr/bin/env python3
"""Draws the terminal on my GitHub profile. Edit the text below, then run: python3 build.py"""
from html import escape

INFO = [
    ("role", "DevOps engineer"),
    ("before", "software engineer"),
    ("location", "United Kingdom"),
    ("cloud", "Azure, AKS"),
    ("kubernetes", "Helm, Istio, autoscaling"),
    ("infra", "Terraform, Terragrunt"),
    ("ci/cd", "Azure DevOps, Jenkins"),
    ("security", "JFrog Xray, SonarQube"),
    ("monitoring", "Datadog, AppDynamics"),
    ("code", "Python, TypeScript, Bash"),
    ("offline", "football, piano, family"),
]
PROJECTS = [
    ("letter-lifeline", "official letters, explained", "open source"),
    ("linux_helper_cli", "Linux system info tool", "Node.js"),
    ("laravel_elasticsearch", "PHP, Nginx and search stack", "Docker"),
]
FONT = {
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
}
COLOURS = dict(win="#0a0e14", bar="#161b22", line="#30363d", text="#e6edf3", dim="#8b949e", dots="#3d444d",
               key="#ffa657", ok="#3fb950", name="#79c0ff", tag="#d2a8ff", grad=("#3fb950", "#58a6ff", "#bc8cff"))


def draw(phone):
    c = COLOURS
    w, pad, fs, lh = (340, 16, 12.5, 21) if phone else (860, 32, 14.5, 25)
    out = []

    def text(x, y, s, fill, cls="", anchor="start", size=fs):
        out.append(f'<text x="{x:g}" y="{y:g}" fill="{fill}" font-size="{size}" text-anchor="{anchor}"{cls}>{escape(s)}</text>')

    def begin():
        out.append("<g>")

    def prompt(x, y, cmd):
        begin()
        text(x, y, "❯", c["ok"])
        text(x + fs * 1.4, y, cmd, c["text"], ' font-weight="600"')
        out.append("</g>")

    def info(x, y, right):
        for k, v in INFO:
            begin()
            text(x, y, k, c["key"])
            kx = x + len(k) * fs * 0.62 + 6
            vx = right - len(v) * fs * 0.62 - 6
            if vx > kx + 4:
                out.append(f'<line x1="{kx:g}" x2="{vx:g}" y1="{y - 4:g}" y2="{y - 4:g}" stroke="{c["dots"]}" stroke-width="1.5" stroke-dasharray="1.5 5"/>')
            text(right, y, v, c["text"], anchor="end")
            out.append("</g>")
            y += lh
        return y

    def projects(x, y, right):
        for n, d, t in PROJECTS:
            begin()
            text(x, y, n + "/", c["name"], ' font-weight="600"')
            text(right, y, t, c["tag"], anchor="end", size=fs - 1.5)
            text(x, y + lh * 0.82, d, c["dim"], size=fs - 0.5)
            out.append("</g>")
            y += lh * 2.15
        return y

    bar = 34 if phone else 40
    y = bar + (30 if phone else 38)
    prompt(pad, y, "whoami")
    y += 16 if phone else 20
    word = "EMMANUEL"
    cell = (w - 2 * pad) / (len(word) * 6 - 1)
    if not phone:
        cell = 12
    for i, ch in enumerate(word):
        for row, bits in enumerate(FONT[ch]):
            for col, bit in enumerate(bits):
                if bit == "1":
                    n = i * 6 + col
                    out.append(f'<rect class="p" style="animation-delay:{n * 0.03:.2f}s" x="{pad + n * cell:.2f}" y="{y + row * cell:.2f}" width="{cell * 0.86:.2f}" height="{cell * 0.86:.2f}" rx="{cell * 0.16:.2f}" fill="url(#g)"/>')
    y += 7 * cell + (32 if phone else 44)
    if phone:
        prompt(pad, y, "neofetch")
        y = info(pad, y + lh * 1.15, w - pad) + 14
        prompt(pad, y, "ls ~/projects")
        y = projects(pad, y + lh * 1.15, w - pad) + 6
    else:
        mid = 470
        prompt(pad, y, "neofetch")
        left = info(pad, y + lh * 1.2, mid - 32)
        prompt(mid + 8, y, "ls ~/projects")
        right = projects(mid + 8, y + lh * 1.2, w - pad)
        y = max(left, right) + 14
    begin()
    text(pad, y, "❯", c["ok"])
    out.append(f'<rect class="c" x="{pad + fs * 1.4:g}" y="{y - fs * 0.86:g}" width="{fs * 0.62:g}" height="{fs * 1.12:g}" fill="{c["text"]}"/></g>')
    h = y + (20 if phone else 28)
    dots = "".join(f'<circle cx="{pad + 6 + i * 18}" cy="{bar / 2}" r="5.5" fill="{f}"/>' for i, f in enumerate(("#ff5f57", "#febc2e", "#28c840")))
    g = c["grad"]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h:g}" width="{w}" height="{h:g}" role="img" aria-labelledby="t">
<title id="t">Terminal showing Emmanuel's name, skills and current projects</title>
<defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="{pad}" x2="{pad + 47 * cell:g}" y1="0" y2="0"><stop stop-color="{g[0]}"/><stop offset=".5" stop-color="{g[1]}"/><stop offset="1" stop-color="{g[2]}"/></linearGradient></defs>
<style>text{{font-family:ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,"Liberation Mono",monospace;white-space:pre}}
.p{{animation:wave 6s ease-in-out infinite}}.c{{animation:blink 1.1s steps(1) infinite}}
@keyframes wave{{0%,14%,100%{{opacity:1}}7%{{opacity:.4}}}}@keyframes blink{{50%{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{.p,.c{{animation:none}}}}</style>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1:g}" rx="10" fill="{c["win"]}" stroke="{c["line"]}"/>
<path d="M.5 {bar}V10.5a10 10 0 0 1 10-10H{w - 10.5}a10 10 0 0 1 10 10V{bar}z" fill="{c["bar"]}" stroke="{c["line"]}"/>{dots}
<text x="{w / 2}" y="{bar / 2 + 4}" fill="{c["dim"]}" font-size="{fs - 2}" text-anchor="middle">emmanuel@github: ~</text>
{"".join(out)}
</svg>
'''


if __name__ == "__main__":
    for name, phone in (("terminal.svg", False), ("terminal-phone.svg", True)):
        open(name, "w").write(draw(phone))
        print(name)
