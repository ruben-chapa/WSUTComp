import re, glob
for path in glob.glob('Classes/UTComp_ScoreBoard*.uc'):
    with open(path, 'r', encoding='utf-8') as f: text = f.read()
    text = text.replace('statX = baseX + 260;', 'statX = baseX + 210;')
    text = text.replace('135*col', '155*col')
    with open(path, 'w', encoding='utf-8') as f: f.write(text)
print('Spacing Fixed!')
