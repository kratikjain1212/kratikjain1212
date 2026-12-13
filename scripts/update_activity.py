from pathlib import Path
import re
s=Path("assets/contribution-snake.svg").read_text()
a=[0]*53
for x,y in re.findall(r'<rect class="c c\d+" x="(\d+)" y="(\d+)"',s):
    k=(int(x)-2)//16
    if 0<=k<53: a[k]+=1
if not re.search(r'<rect class="c(?: c\d+)?" x="\d+" y="\d+"',s):
    raise RuntimeError("Unexpected contribution snake format")
p=" ".join(f"{60+i*1080/52:.2f},{235-v*25}" for i,v in enumerate(a))
grid="".join(f'<path d="M60 {235-v*25}H1140" stroke="#30363d" stroke-dasharray="4 5"/><text x="42" y="{239-v*25}" fill="#8b949e" font-size="13" text-anchor="end">{v}</text>' for v in [0,2,4,6])
dots="".join(f'<circle cx="{60+i*1080/52:.2f}" cy="{235-v*25}" r="4" fill="#a78bfa"><title>Week {i+1}: {v} active days</title></circle>' for i,v in enumerate(a) if v)
out=f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="290" viewBox="0 0 1200 290"><title>Weekly GitHub contribution activity</title><rect x="1" y="1" width="1198" height="288" rx="12" fill="#0d1117" stroke="#30363d"/><text x="60" y="32" fill="#e6edf3" font-size="20" font-family="Arial" font-weight="700">GitHub Activity Graph</text><text x="60" y="53" fill="#9caec5" font-size="13" font-family="Arial">Active contribution days per week · last year</text>{grid}<polygon points="60,235 {p} 1140,235" fill="#22d3ee" opacity=".12"/><polyline points="{p}" fill="none" stroke="#22d3ee" stroke-width="3"/>{dots}<text x="60" y="263" fill="#8b949e" font-size="13">Earlier</text><text x="1140" y="263" text-anchor="end" fill="#8b949e" font-size="13">Recent</text></svg>'
Path("assets/activity-graph.svg").write_text(out)
