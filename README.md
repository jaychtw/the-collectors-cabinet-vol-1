# the-collectors-cabinet-vol-1
Knives that don't kill but appeal.

## The Collector’s Cabinet · Volume I / 折刀

[Download index.html](https://github.com/jaychtw/the-collectors-cabinet-vol-1/raw/refs/heads/review/atelier-lighting/index.html) and open the saved file in a WebGL-enabled browser. No build, server or external assets required.

Shadow, Aurora, Heritage, Damascus and Carbon are original static display sculptures with procedural finishes. View all five opens the drawer. Select a row to inspect it.

下載 index.html 後，用瀏覽器開啟即可離線欣賞。點選「全部展示」比較五件藏品，選擇任一列即可細看。按「？」查看操作說明。

| Action | Control |
| --- | --- |
| Select | Thumbnail or 1–5 |
| Compare | V or View all five |
| Presentation case | Close case or Open case in comparison view |
| Flip to reveal reverse artwork | F |
| Rotate | Drag or arrow keys |
| Roll | Two-finger twist or Q / E |
| Zoom | Wheel, pinch or + / − |
| Pan | Two fingers, Shift-drag, ✥ or Shift + arrows |
| Macro | ◎ enables zoom and pan |
| Reset | ↺ or R |

## Atelier lighting study

[Open the editable scene](studio/Cabinet_Atelier.blend). The two Cycles images use the same framing and the same static meshes. The interactive viewer approximates these materials in real time. Move the studio light to compare reflections and shadows.

| Original | Atelier |
| --- | --- |
| ![Original](studio/Before.jpg) | ![Atelier](studio/Atelier.jpg) |

## Blender studio

[Cabinet_optimized.blend](studio/Cabinet_optimized.blend) is the editable Blender 5.3.1 scene. Each piece has a named collection. Use the Outliner to isolate a piece, or render the entire set with the supplied camera and Cycles lights. The scene uses abstract illustration units.

The earlier [Cabinet.blend](studio/Cabinet.blend) is kept for comparison. The exporter now preserves the evaluated mesh and split normals on the revised surfaces. Real-time reflections approximate the Cycles materials.

The page embeds the Blender base meshes and Three.js r128. It reconstructs the decorative bevels and uses real-time lighting, procedural textures and reverse artwork. The Cycles render and browser view have distinct finishes. The web version preserves the five objects’ relative lengths in the drawer.

To refresh the embedded geometry after editing, save the scene and run `blender -b studio/Cabinet_optimized.blend --python-exit-code 1 -P studio/export.py` from this folder. The exporter expects the existing topology conventions and named collections. It updates geometry only. The browser materials and lighting live in the readable final script of index.html. Keep a copy before experimenting.

Run `node check.cjs` to build the Three.js scene, validate the meshes and exercise controls with stubbed DOM and WebGL output. This does not test GPU output, device layout, audio or frame rate.

The original JavaScript software renderer remains playable at [legacy/index.html](legacy/index.html). Its test runs from the legacy folder.
