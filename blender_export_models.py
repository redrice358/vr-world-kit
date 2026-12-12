# Blender で選択中のオブジェクトを、1つずつ models/<オブジェクト名>.glb に書き出すスクリプト
# 使い方: Blender の「Scripting」タブでこのファイルを開き、書き出したいオブジェクトを選択して ▶ 実行
#
# モデル作成のルール
#   - 1 Blender単位 = 1 m
#   - オブジェクトの原点 = 底面の中心（ここが layout.json の pos / instances の位置になる）
#   - 正面 = Blender の -Y 側（フロントビュー[テンキー1]で見える面）。世界側では +Z 方向になる
#   - オブジェクト名 = layout.json の name / group / model と同じ名前（例: bench, lamp, tree）
#   - 子オブジェクトは親と一緒に1つの .glb に入る
#   - 回転は 0 のままにする（向きは layout.json の rot で決める）

import bpy
import os

OUT_DIR = r"C:\Users\rrrhy\Desktop\work\claude_blender\vr_world\models"
USE_DRACO = True   # メッシュ圧縮（読み込みが軽くなる）

os.makedirs(OUT_DIR, exist_ok=True)

view_layer = bpy.context.view_layer
selected = list(bpy.context.selected_objects)
active = view_layer.objects.active
roots = [o for o in selected if o.parent is None or o.parent not in selected]

done = []
for obj in roots:
    saved_loc = obj.location.copy()
    obj.location = (0.0, 0.0, 0.0)

    bpy.ops.object.select_all(action='DESELECT')
    obj.select_set(True)
    for child in obj.children_recursive:
        child.select_set(True)
    view_layer.objects.active = obj

    path = os.path.join(OUT_DIR, obj.name + ".glb")
    bpy.ops.export_scene.gltf(
        filepath=path,
        export_format='GLB',
        use_selection=True,
        export_apply=True,          # モディファイアを適用
        export_yup=True,
        export_draco_mesh_compression_enable=USE_DRACO,
    )
    obj.location = saved_loc
    done.append(path)

# 選択状態を元に戻す
bpy.ops.object.select_all(action='DESELECT')
for o in selected:
    o.select_set(True)
view_layer.objects.active = active

print("書き出し完了:")
for p in done:
    print("  " + p)
