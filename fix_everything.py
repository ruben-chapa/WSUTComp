import re, glob
for path in glob.glob('Classes/UTComp_ScoreBoard*.uc'):
    with open(path, 'r', encoding='utf-8') as f: text = f.read()
    if 'CTF' in path:
        text = re.sub(r'  //Average ping/PL.*?C\.DrawText\("PL"@GetAverageTeamPL\(team\)\$"\%"\);', '', text, flags=re.DOTALL)
        text = text.replace('baseX + pingMaxWidth - 64 + 100 + 200*x', 'baseX + 180 + 200*x')
        text = text.replace('baseX + pingMaxWidth + 100 + 200*x', 'baseX + 180 + 64 + 200*x')
    text = text.replace('statX = baseX + 340;', 'statX = baseX + 260;')
    text = text.replace('160*col', '135*col')
    text = text.replace('if (count == 7) C.SetDrawColor(255, 255, 0, 255); // Highlight accuracy\n        else C.SetDrawColor(255, 255, 255, 255);', 'C.SetDrawColor(255, 255, 255, 255);')
    text = text.replace('if (count == 7) C.SetDrawColor(255, 255, 0, 255);', 'C.SetDrawColor(255, 255, 255, 255);')
    with open(path, 'w', encoding='utf-8') as f: f.write(text)
print('Fixed!')
