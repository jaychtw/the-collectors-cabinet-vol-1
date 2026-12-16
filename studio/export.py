"""Refresh the display meshes in the standalone browser edition using Blender."""
import bpy, json, pathlib, re
root = pathlib.Path(bpy.data.filepath).parent.parent
page = root / 'index.html'
text = page.read_text(encoding="utf-8")
archive = []
for name in ('Shadow', 'Aurora', 'Heritage', 'Damascus', 'Carbon'):
    rows = []
    for obj in bpy.data.collections[name].objects:
        if obj.type != 'MESH':
            continue
        me = obj.data
        label = obj.name.split('.')[0]
        row = dict(name=label, mats=[m.name for m in me.materials])
        positions = [[round(10000 * v.co[k] * obj.scale[k]) for k in range(3)] for v in me.vertices]
        if label == 'Faceted leaf':
            row['pos'] = sum(positions, [])
            sets = [[] for _ in me.materials]
            for p in me.polygons:
                v = list(p.vertices)
                for j in range(1, len(v)-1):
                    sets[p.material_index].extend((v[0],v[j],v[j+1]))
            row['sets'] = sets
        else:
            n = len(positions)//2
            lower, upper = positions[:n], positions[n:]
            if len(upper)!=n or any(l[:2]!=u[:2] for l,u in zip(lower,upper)) or any(len(set(v[2] for v in layer))!=1 for layer in (lower,upper)):
                raise ValueError('Expected a two-layer decorative relief for ' + obj.name)
            row['xy'] = sum([v[:2] for v in lower], [])
            row['z'] = [lower[0][2], upper[0][2]]
        rows.append(row)
    assert rows
    archive.append(rows)
data = json.dumps(archive, separators=(',', ':'))
updated,count = re.subn(r'^const archive=.*$',lambda match:'const archive='+data,text,flags=re.MULTILINE)
assert count == 1
page.write_text(updated, encoding='utf-8')
