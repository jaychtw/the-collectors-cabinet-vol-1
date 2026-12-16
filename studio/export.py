"""Refresh the display meshes in the standalone browser edition using Blender."""
import bpy, json, pathlib, re
root = pathlib.Path(bpy.data.filepath).parent.parent
page = root / 'index.html'
text = page.read_text(encoding="utf-8")
archive = []
graph = bpy.context.evaluated_depsgraph_get()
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
            # Bake the supplied modifier stack and preserve split corner normals.
            evaluated = obj.evaluated_get(graph)
            mesh = evaluated.data
            mesh.calc_loop_triangles()
            matrix = obj.matrix_world.to_3x3()
            normal_matrix = matrix.inverted().transposed()
            sets = [[] for _ in mesh.materials]
            vertices, coords, normals = {}, [], []
            for tri in mesh.loop_triangles:
                for vi, li in zip(tri.vertices, tri.loops):
                    normal = (normal_matrix @ mesh.corner_normals[li].vector).normalized()
                    encoded = tuple(round(v*32767) for v in normal)
                    key = (vi, encoded)
                    if key not in vertices:
                        vertices[key] = len(vertices)
                        coords.extend(round(v*10000) for v in matrix @ mesh.vertices[vi].co)
                        normals.extend(encoded)
                    sets[tri.material_index].append(vertices[key])
            row.update(pos=coords, normals=normals, sets=sets)
            print(name, len(vertices), len(mesh.loop_triangles))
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
