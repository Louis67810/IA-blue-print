import glob, re, json, os
r = []
for f in glob.glob('sous/*.svg'):
    if f.endswith('.web.svg'): continue
    s = open(f, encoding='utf8').read()
    if re.search(r'<filter|<mask|<pattern|mix-blend|<image|<foreignObject', s):
        r.append(os.path.basename(f)[:-4].replace('-', ':'))
print(len(r))
json.dump([r[i:i+40] for i in range(0, len(r), 40)], open('lots_png.json', 'w'))
S = [x['section'] for x in json.load(open('sections.json', encoding='utf8')) if x.get('section') and x['section'] != '6182:6122']
print(len(S), json.dumps(S))
