"""Japanese (ja_JP) translations of Material Batch Tools. Keys are the English text used in the add-on.
Text in {braces} is filled in by the add-on and must be kept as is."""

TRANSLATIONS = {
    'There are no valid materials in the selected objects':
        '選択中のオブジェクトに有効なマテリアルがありません',
    'Info':
        '情報',
    'Normal':
        'ノーマル',
    'Roughness':
        '粗さ',
    'Metallic':
        'メタリック',
    'Ambient Occlusion':
        'アンビエントオクルージョン',
    'Copy the currently active Image Texture node and set it as a preset for baking.':
        'アクティブな画像テクスチャノードをコピーし、ベイク用のプリセットとして設定します。',
    'Copy':
        'コピー',
    'Paste the Bake Target Node in all materials in selected objects, using the node settings previously copied with Copy button':
        '「コピー」ボタンで以前コピーしたノード設定を使い、選択中のオブジェクトのすべてのマテリアルにベイクターゲットノードを貼り付けます',
    'Paste':
        '貼り付け',
    'Delete the Bake Target Node, if present, in all materials in selected objects':
        '選択中のオブジェクトのすべてのマテリアルから、ベイクターゲットノードがあれば削除します',
    'Delete':
        '削除',
    'Assign a UV Map node to any Image Texture that satisfies the entered Filter, in all materials in selected objects':
        '選択中のオブジェクトのすべてのマテリアルで、入力したフィルターに一致する各画像テクスチャにUVマップノードを割り当てます',
    'Assign UV Map Node':
        'UVマップノードを割り当て',
    "Using the specified UV Map name above, this button will overwrite the name of the UV Map in the specified UV slot, in all selected objects. If UV Map slot doesn't exist, a new UV Map will be created with that name":
        '上で指定したUVマップ名で、選択中のすべてのオブジェクトの指定UVスロットのUVマップ名を上書きします。UVスロットが存在しない場合は、その名前で新しいUVマップを作成します',
    'Overwrite UV Slot Name':
        'UVスロット名を上書き',
    "Sets the currently selected UV Slot above as the 'active' slot in all selected objects. Does not modify the UV map name":
        '選択中のすべてのオブジェクトで、上で選んだUVスロットを「アクティブ」なスロットに設定します。UVマップ名は変更しません',
    'Set UV Slot as Active':
        'UVスロットをアクティブに設定',
    'Assign the Vertex Color name above to all Color Attribute nodes, in all materials in selected objects':
        '選択中のオブジェクトのすべてのマテリアルで、上の頂点カラー名をすべてのカラー属性ノードに割り当てます',
    'Assign Name to Color Nodes':
        'カラーノードに名前を割り当て',
    "Rename the selected Vertex Color slot in all selected objects, using the name specified above. Objects that don't have that slot are skipped":
        '選択中のすべてのオブジェクトで、選んだ頂点カラースロットを上で指定した名前に変更します。そのスロットがないオブジェクトはスキップします',
    'Rename Vertex Color Slot':
        '頂点カラースロットの名前を変更',
    'Ensures every selected object has at least as many Vertex Color slots as the slot number selected above, creating placeholder layers where needed. New layers use the Domain and Data Type chosen below':
        '選択中の各オブジェクトに、上で選んだスロット番号以上の数の頂点カラースロットがあるようにし、必要に応じて仮のレイヤーを作成します。新しいレイヤーには下で選んだドメインとデータタイプを使用します',
    'Create Vertex Color Layer(s)':
        '頂点カラーレイヤーを作成',
    "Converts the selected Color Attribute slot in all selected objects to the Domain and Data Type chosen above. Slots that already match are skipped, as are objects that don't have the selected slot":
        '選択中のすべてのオブジェクトで、選んだカラー属性スロットを上で選んだドメインとデータタイプに変換します。すでに一致しているスロットと、選んだスロットがないオブジェクトはスキップします',
    'Convert Vertex Color Slot':
        '頂点カラースロットを変換',
    'Applies the currently selected Blend Mode above to all materials, in all selected objects, by setting their Render Method and alpha nodes':
        '選択中のオブジェクトのすべてのマテリアルに、上で選んだブレンドモードを適用します(レンダーメソッドとアルファノードを設定)',
    'Set Blend Mode':
        'ブレンドモードを設定',
    'Stores the currently active, selected node as a template':
        'アクティブな選択ノードをテンプレートとして保存します',
    'Set as Template Node':
        'テンプレートノードに設定',
    "Searches for all nodes of the same type, in all materials on selected objects, and copies the template node's settings into those other nodes' settings. The original template node is not modified and must still exist":
        '選択中のオブジェクトのすべてのマテリアルから同じタイプのノードをすべて探し、テンプレートノードの設定をそれらのノードにコピーします。元のテンプレートノードは変更されず、存在し続ける必要があります',
    'Unify Node Settings':
        'ノード設定を統一',
    'Finds all Principled BSDF or Emission shader nodes, in all materials in all selected objects, and switches them to the shader selected above':
        '選択中のオブジェクトのすべてのマテリアルから、プリンシプルBSDFまたは放射シェーダーのノードをすべて見つけ、上で選んだシェーダーに切り替えます',
    'Switch Shader':
        'シェーダーを切り替え',
    'Applies the selected material template, to all materials in all selected objects, while attempting to retain the albedo image texture if one exists':
        '選択したマテリアルテンプレートを選択中のオブジェクトのすべてのマテリアルに適用します。アルベド画像テクスチャがあれば保持を試みます',
    'Apply Material Template':
        'マテリアルテンプレートを適用',
    "Sets the active material as the Custom Template. Its node setup can then be applied to other materials with the 'Custom Template' option":
        'アクティブなマテリアルをカスタムテンプレートに設定します。そのノード構成は「カスタムテンプレート」オプションで他のマテリアルに適用できます',
    'Set Active Material as Template':
        'アクティブなマテリアルをテンプレートに設定',
    'Finds the diffuse texture assigned to the current active face, and selects it in the Image Editor':
        '現在のアクティブ面に割り当てられたディフューズテクスチャを見つけ、画像エディターで選択します',
    'Find Active Face Texture':
        'アクティブ面のテクスチャを検索',
    "Copies the diffuse texture assigned to the current active face, and stores it for pasting in another face's material":
        '現在のアクティブ面に割り当てられたディフューズテクスチャをコピーし、別の面のマテリアルに貼り付けられるよう保存します',
    'Copy Active Face Texture':
        'アクティブ面のテクスチャをコピー',
    "Pastes the previously copied diffuse texture into the selected, active face's active material":
        '以前コピーしたディフューズテクスチャを、選択中のアクティブ面のアクティブマテリアルに貼り付けます',
    'Paste Active Face Texture':
        'アクティブ面のテクスチャを貼り付け',
    "Finds the diffuse texture of every material in the selected objects, and renames the material to the texture's name (minus the file extension). Materials that share a diffuse texture but differ in other ways are numbered (_2, _3, etc). Exact duplicates are replaced by the material that already has the name":
        '選択中のオブジェクトの各マテリアルのディフューズテクスチャを見つけ、マテリアル名をテクスチャ名(拡張子なし)に変更します。ディフューズテクスチャが同じでも他の点が異なるマテリアルには番号(_2、_3など)が付きます。完全な重複はすでにその名前を持つマテリアルに置き換えられます',
    'Copy Diffuse Texture to Material Name':
        'ディフューズテクスチャをマテリアル名にコピー',
    'Searches any currently selected meshes for assigned materials with a specific trait, and isolates those polygons into a separate object (and optionally, a dedicated collection)':
        '選択中のメッシュから特定の特性を持つマテリアルを探し、そのポリゴンを別のオブジェクト(オプションで専用のコレクション)に分離します',
    'Isolate by Material Trait':
        'マテリアル特性で分離',
    'Updates the backface culling settings in all materials in all selected objects, based on the settings above':
        '上の設定に基づき、選択中のオブジェクトのすべてのマテリアルの裏面非表示設定を更新します',
    'Update Backface Culling':
        '裏面非表示を更新',
    'Rename ALL textures in this Blender file by generating a unique MD5-generated hash for each texture':
        '各テクスチャに一意のMD5ハッシュを生成し、このBlenderファイル内のすべてのテクスチャの名前を変更します',
    'Rename All Textures by Hash':
        '全テクスチャをハッシュで名前変更',
    "Checks all materials in all selected objects for common problems: missing images, UV map or color attribute names that don't exist on the object, no Material Output, and empty material slots. Nothing is modified. The full report is written to a text in the Text Editor":
        '選択中のオブジェクトのすべてのマテリアルをよくある問題についてチェックします:画像の欠落、オブジェクトに存在しないUVマップ名やカラー属性名、マテリアル出力の欠如、空のマテリアルスロット。何も変更しません。完全なレポートはテキストエディターのテキストに書き出されます',
    'Audit Materials':
        'マテリアルを監査',
    "Finds the normal, roughness, metallic and ambient occlusion textures that belong to each material's albedo texture (by filename, e.g. brick_n, brick_r, brick_m, brick_ao) and connects them to the Principled BSDF, in all materials in all selected objects. Inputs that are already connected are left alone":
        '各マテリアルのアルベドテクスチャに対応するノーマル・粗さ・メタリック・アンビエントオクルージョンのテクスチャをファイル名(例:brick_n、brick_r、brick_m、brick_ao)で見つけ、選択中のオブジェクトのすべてのマテリアルでプリンシプルBSDFに接続します。すでに接続されている入力はそのままです',
    'Hook Up Texture Sets':
        'テクスチャセットを接続',
    "Finds materials in the selected objects that are identical in content - same settings, same nodes, same values, same connections and same texture pixels - and merges them into one. Names are ignored, so 'Brick' and 'Brick.001' are only merged if they really are the same, while identical materials with unrelated names are merged too. Every user of a duplicate in this Blender file is switched to the kept material, and material slots that end up holding the same material are collapsed into one":
        '選択中のオブジェクトから内容が同一のマテリアル(設定・ノード・値・接続・テクスチャのピクセルがすべて同じ)を見つけ、1つに統合します。名前は無視されるため、「Brick」と「Brick.001」は本当に同一の場合にのみ統合され、名前が無関係でも同一のマテリアルは統合されます。このBlenderファイル内の重複マテリアルのユーザーはすべて残すマテリアルに切り替わり、同じマテリアルを持つことになったマテリアルスロットは1つにまとめられます',
    'Merge Duplicate Materials':
        '重複マテリアルを統合',
    'Material Batch Tools':
        'Material Batch Tools',
    'Nodes':
        'ノード',
    'Transparency & Backface Culling':
        '透過と裏面非表示',
    'UV & Vertex Colors':
        'UVと頂点カラー',
    'Isolate':
        '分離',
    'Enable':
        '有効化',
    'Enable or disable the optional color decoration for the Bake Target Node':
        'ベイクターゲットノードの任意の色付けを有効/無効にします',
    'Color':
        'カラー',
    'Color to use for the Bake Target Node. This is purely cosmetic - it just makes the node easier to find':
        'ベイクターゲットノードの色。見た目だけのもので、ノードを見つけやすくします',
    'UV Map':
        'UVマップ',
    'Name of the UV map to set in the UV Map node':
        'UVマップノードに設定するUVマップの名前',
    'Filter':
        'フィルター',
    'Only the Image Texture nodes that are set to this file format will be modified':
        'このファイル形式の画像テクスチャノードのみが変更されます',
    'UV Slot':
        'UVスロット',
    'The UV Slot that will be modified by the buttons below':
        '下のボタンで変更されるUVスロット',
    'UV Slot 1':
        'UVスロット1',
    'The first UV slot in the object mesh(es)':
        'オブジェクトのメッシュの1番目のUVスロット',
    'UV Slot 2':
        'UVスロット2',
    'The second UV slot in the object mesh(es)':
        'オブジェクトのメッシュの2番目のUVスロット',
    'Name':
        '名前',
    'Name to set in the selected Vertex Color slot':
        '選択した頂点カラースロットに設定する名前',
    'Slot':
        'スロット',
    'The Vertex Color slot (color attribute layer) that will be modified by the buttons below. Slot 1 is the first layer in the mesh':
        '下のボタンで変更される頂点カラースロット(カラー属性レイヤー)。スロット1はメッシュの最初のレイヤーです',
    'Domain':
        'ドメイン',
    "The domain that the 'Convert Vertex Color Slot' button will convert the selected slot to":
        '「頂点カラースロットを変換」ボタンが選択スロットを変換する先のドメイン',
    'Vertex':
        '頂点',
    'One color per vertex':
        '頂点ごとに1色',
    'Face Corner':
        '面コーナー',
    'One color per face corner, allowing hard color splits between faces':
        '面コーナーごとに1色。面の間でくっきりと色を分けられます',
    'Data Type':
        'データタイプ',
    "The data type that the 'Convert Vertex Color Slot' button will convert the selected slot to":
        '「頂点カラースロットを変換」ボタンが選択スロットを変換する先のデータタイプ',
    '32-bit floating point color per channel - recommended for baked HDR light':
        'チャンネルあたり32ビット浮動小数点カラー。ベイクしたHDRライティングにおすすめ',
    'Byte Color':
        'Byteカラー',
    '8-bit integer color per channel - the most common format for game engines':
        'チャンネルあたり8ビット整数カラー。ゲームエンジンで最も一般的な形式',
    'Blend Mode':
        'ブレンドモード',
    "The blend mode to set in the material(s). Alpha Blend uses the 'Blended' Render Method. Opaque and Alpha Clip use 'Dithered'":
        'マテリアルに設定するブレンドモード。Alpha Blendはレンダーメソッド「ブレンド」を使い、不透明とAlpha Clipは「ディザー」を使います',
    'Opaque':
        '不透明',
    "No transparency. Any Principled BSDF 'Alpha' input connection will be removed (value reset to 1.0), and any Mix Shader + Transparent BSDF setup will be collapsed into a direct shader connection":
        '透過なし。プリンシプルBSDFの「アルファ」入力への接続はすべて削除され(値は1.0に戻ります)、シェーダーミックス+透過BSDFの構成はシェーダーの直接接続にまとめられます',
    'Alpha Clip':
        'Alpha Clip',
    'Pixels will be either 100 percent transparent or 100 percent opaque':
        'ピクセルは100%透明か100%不透明のどちらかになります',
    'Alpha Blend':
        'Alpha Blend',
    'Pixels will be anywhere between 0 to 100 percent transparent':
        'ピクセルは0〜100%の任意の透明度になります',
    'Only materials that satisfy this filter will be modified':
        'このフィルターを満たすマテリアルのみが変更されます',
    'None':
        'なし',
    'No filter. All materials will be modified':
        'フィルターなし。すべてのマテリアルが変更されます',
    'Principled BSDF Alpha':
        'プリンシプルBSDFのアルファ',
    'There must be a Principled node in the material, and its "Alpha" input is either connected to another node or is less than 1.000':
        'マテリアルにプリンシプルノードがあり、その「アルファ」入力が他のノードに接続されているか、1.000未満である必要があります',
    'Transparent BSDF':
        '透過BSDF',
    'There must be at least one Transparent BSDF in the material':
        'マテリアルに透過BSDFが少なくとも1つ必要です',
    'Clip Threshold':
        'クリップのしきい値',
    'This setting is used only by Alpha Clip':
        'この設定はAlpha Clipでのみ使用されます',
    'Copied Node':
        'コピーしたノード',
    'The name of the node from which settings were copied':
        '設定のコピー元ノードの名前',
    'Copied Node Type':
        'コピーしたノードのタイプ',
    'The type of the node from which settings were copied':
        '設定のコピー元ノードのタイプ',
    'Copied Node Material':
        'コピーしたノードのマテリアル',
    'The name of the material containing the node from which settings were copied':
        '設定のコピー元ノードを含むマテリアルの名前',
    'Label Filter':
        'ラベルフィルター',
    'If specified, the Unify button will only affect any nodes that have this custom label. Case sensitive! Leave blank if you want to alter ALL nodes of the same type as the template node':
        '指定すると、統一ボタンはこのカスタムラベルを持つノードにのみ作用します。大文字と小文字を区別します!テンプレートノードと同じタイプのすべてのノードを変更する場合は空欄にしてください',
    'Shader':
        'シェーダー',
    'The shader to switch in all materials in all selected objects to. For example, if you select Principled, any Emission nodes will be switched to Principled':
        '選択中のオブジェクトのすべてのマテリアルで切り替え先にするシェーダー。たとえばプリンシプルを選ぶと、放射ノードはすべてプリンシプルに切り替わります',
    'Emission':
        '放射',
    'Fullbright / shadeless shader - not affected by scene lighting':
        'フルブライト/シェードレス。シーンのライティングの影響を受けません',
    'Principled BSDF':
        'プリンシプルBSDF',
    'Standard shader in Blender, affected by scene lighting':
        'Blenderの標準シェーダー。シーンのライティングの影響を受けます',
    'Copied Texture Name':
        'コピーしたテクスチャ名',
    'The name of the active image texture copied from a selected face':
        '選択した面からコピーしたアクティブな画像テクスチャの名前',
    'Template':
        'テンプレート',
    'The node graph template to apply to all materials in all selected objects':
        '選択中のオブジェクトのすべてのマテリアルに適用するノードテンプレート',
    'Emissive + Color + Texture':
        '放射+カラー+テクスチャ',
    'Blends vertex color onto texture, if one exists':
        'テクスチャがあれば、頂点カラーをテクスチャにブレンドします',
    'Emissive + Color':
        '放射+カラー',
    'Ignores image textures completely':
        '画像テクスチャを完全に無視します',
    'Alpha Clip + Color + Texture':
        'Alpha Clip+カラー+テクスチャ',
    'Transparency via alpha clip, and emission':
        'アルファクリップによる透過と放射',
    'Additive + Color + Texture':
        '加算+カラー+テクスチャ',
    'Combines transparency and emission for an additive effect':
        '透過と放射を組み合わせて加算効果を作ります',
    'Additive + Color':
        '加算+カラー',
    'Principled + Texture':
        'プリンシプル+テクスチャ',
    'Principled shading, with texture':
        'テクスチャ付きのプリンシプルシェーディング',
    'Principled + Color':
        'プリンシプル+カラー',
    'Principled shading, with vertex color':
        '頂点カラー付きのプリンシプルシェーディング',
    'HDR Lightmap':
        'HDRライトマップ',
    "Emissive but with an HDR lightmap applied for baked lighting. Your HDR's UV map must be named 'lightmap', and your HDR's filename must contain either 'light_', '.hdr' or '.exr' to be detected automatically":
        '放射に加え、ベイクしたライティング用のHDRライトマップを適用します。自動検出されるには、HDRのUVマップ名が「lightmap」で、HDRのファイル名に「light_」「.hdr」「.exr」のいずれかが含まれている必要があります',
    'HDR Lightmap with Alpha':
        'アルファ付きHDRライトマップ',
    "Same as the HDR Lightmap template, but with transparency, using the diffuse/albedo texture's alpha channel":
        'HDRライトマップテンプレートと同じですが、ディフューズ/アルベドテクスチャのアルファチャンネルで透過します',
    'Mirror UV':
        'UVをミラー',
    'Mirroring / ping pong effect applied to any UV Maps, on both X and Y axis':
        'すべてのUVマップにX軸・Y軸両方のミラー/ピンポン効果を適用します',
    'Unmirror UV':
        'UVのミラーを解除',
    'Removes the mirror / ping pong effect from any UV Maps, on both X and Y axis':
        'すべてのUVマップからX軸・Y軸両方のミラー/ピンポン効果を取り除きます',
    'Custom Template':
        'カスタムテンプレート',
    "Copies the node graph of the material chosen below onto the other materials, while keeping each material's own diffuse/albedo texture":
        '下で選んだマテリアルのノードツリーを他のマテリアルにコピーし、各マテリアル自身のディフューズ/アルベドテクスチャは保持します',
    "The material whose node graph is used by the 'Custom Template' option. The diffuse/albedo texture slot is detected automatically, or you can mark it yourself by giving an Image Texture node the label 'Albedo'. Later changes to this material are picked up the next time the template is applied":
        '「カスタムテンプレート」オプションでノードツリーが使われるマテリアル。ディフューズ/アルベドテクスチャのスロットは自動検出されますが、画像テクスチャノードに「Albedo」というラベルを付けて自分で指定することもできます。このマテリアルへの後からの変更は、次にテンプレートを適用したときに反映されます',
    'Skip Texture':
        'テクスチャをスキップ',
    'Any texture containing this string in its filename will NOT be assigned in any image texture when applying a material template (optional - leave blank if unneeded)':
        'ファイル名にこの文字列を含むテクスチャは、マテリアルテンプレートの適用時に画像テクスチャへ割り当てられません(任意。不要なら空欄)',
    'Camera':
        'カメラ',
    'Affects whether backface culling is enabled for the active camera':
        'アクティブカメラに対して裏面非表示を有効にするかどうか',
    'Shadow':
        '影',
    'Affects whether backface culling is enabled for shadows':
        '影に対して裏面非表示を有効にするかどうか',
    'Light Probe Volume':
        'ライトプローブボリューム',
    'Affects whether backface culling is enabled for light probe volume capture':
        'ライトプローブボリュームのキャプチャで裏面非表示を有効にするかどうか',
    'Isolate to Collection':
        'コレクションに分離',
    'If enabled, any isolated meshes are moved to a separate collection for easier finding':
        '有効にすると、分離したメッシュを見つけやすいよう別のコレクションに移動します',
    'Trait':
        '特性',
    'The trait to look for in materials, in order to isolate their assigned faces into a separate object':
        '割り当てられた面を別オブジェクトに分離するために、マテリアル内で探す特性',
    'Transparent':
        '透過',
    "Material uses alpha transparency, via Transparent BSDF or Principled BSDF's alpha slot.":
        'マテリアルが透過BSDFまたはプリンシプルBSDFのアルファ入力によるアルファ透過を使用しています。',
    'Emissive':
        '放射',
    "Material uses Emission shader or Principled BSDF's Emission slot":
        'マテリアルが放射シェーダーまたはプリンシプルBSDFの放射入力を使用しています',
    'Animated':
        'アニメ付き',
    'Material uses an Image Sequence node, or contains animation data from keyframes and/or drivers':
        'マテリアルが連番画像ノードを使用しているか、キーフレームやドライバーによるアニメーションデータを含んでいます',
    '{names} and {count} more':
        '{names} ほか{count}件',
    'Created bake target in {count} material(s).':
        '{count}個のマテリアルにベイクターゲットを作成しました。',
    'Deleted {count} bake target node(s).':
        '{count}個のベイクターゲットノードを削除しました。',
    'Created and assigned {count} UV Map node(s).':
        '{count}個のUVマップノードを作成して割り当てました。',
    'Renamed the UV map layer for {count} object(s).':
        '{count}個のオブジェクトのUVマップレイヤー名を変更しました。',
    'Set the active UV slot for {count} object(s).':
        '{count}個のオブジェクトのアクティブUVスロットを設定しました。',
    'Assigned vertex color layer in {count} material(s).':
        '{count}個のマテリアルに頂点カラーレイヤーを割り当てました。',
    'Renamed vertex color slot in {count} object(s).':
        '{count}個のオブジェクトの頂点カラースロット名を変更しました。',
    'Converted color attribute slot in {count} object(s).':
        '{count}個のオブジェクトのカラー属性スロットを変換しました。',
    'Updated alpha settings for {count} material(s).':
        '{count}個のマテリアルのアルファ設定を更新しました。',
    'Applied unified node settings in {count} material(s).':
        '{count}個のマテリアルに統一したノード設定を適用しました。',
    'Switched shader in {count} material(s).':
        '{count}個のマテリアルのシェーダーを切り替えました。',
    'Applied template to {count} material(s).':
        '{count}個のマテリアルにテンプレートを適用しました。',
    'Renamed {count} material(s).':
        '{count}個のマテリアルの名前を変更しました。',
    'Isolated {count} material(s) with the trait "{trait}" into {objects} separate object(s).':
        '特性「{trait}」を持つ{count}個のマテリアルを{objects}個の別オブジェクトに分離しました。',
    'Updated backface culling settings in {count} material(s).':
        '{count}個のマテリアルの裏面非表示設定を更新しました。',
    'Audited {count} material(s) on {objects} object(s).':
        '{objects}個のオブジェクトの{count}個のマテリアルを監査しました。',
    'Material Audit':
        'マテリアル監査',
    'Hooked up textures in {count} of {total} material(s).':
        '{total}個中{count}個のマテリアルでテクスチャを接続しました。',
    'Merged {count} duplicate material(s) into {kept} material(s).':
        '{count}個の重複マテリアルを{kept}個のマテリアルに統合しました。',
    'Node Unify':
        'ノード統一',
    'Bake Target Node':
        'ベイクターゲットノード',
    'Material Templates':
        'マテリアルテンプレート',
    'Texture Sets':
        'テクスチャセット',
    'Transparency':
        '透過',
    'Backface Culling':
        '裏面を非表示',
    'Vertex Colors':
        '頂点カラー',
    'Has no nodes':
        'ノードがありません',
    'Has no Material Output node':
        'マテリアル出力ノードがありません',
    'Select a mesh object that has a material with nodes first':
        '先にノードを使うマテリアルを持つメッシュオブジェクトを選択してください',
    'There is no active Image Texture node with an image loaded. Click on an Image Texture node to set it as active first':
        '画像が読み込まれたアクティブな画像テクスチャノードがありません。先に画像テクスチャノードをクリックしてアクティブにしてください',
    'Copied "{image}" as the Bake Target.':
        '「{image}」をベイクターゲットとしてコピーしました。',
    'There is no currently set Bake Target. Use the Copy button first to set one.':
        'ベイクターゲットが設定されていません。先に「コピー」ボタンで設定してください。',
    'The previously copied Bake Target image texture can no longer be found.':
        '以前コピーしたベイクターゲットの画像テクスチャが見つかりません。',
    'There is no active node. Click on a node to set one as active':
        'アクティブなノードがありません。ノードをクリックしてアクティブにしてください',
    'Set "{node}" as the template node.':
        '「{node}」をテンプレートノードに設定しました。',
    "You haven't set a template yet. Use the Set as Template button to set one.":
        'テンプレートがまだ設定されていません。「テンプレートノードに設定」ボタンで設定してください。',
    "The template node's parent material no longer exists. Use the Set as Template button to set a new one":
        'テンプレートノードを含んでいたマテリアルが存在しません。「テンプレートノードに設定」ボタンで新しく設定してください',
    'The template node no longer exists. Use the Set as Template button to set a new one':
        'テンプレートノードが存在しません。「テンプレートノードに設定」ボタンで新しく設定してください',
    'The active face has no material with nodes assigned to it.':
        'アクティブ面にノードを使うマテリアルが割り当てられていません。',
    'No texture was found. Make sure the active object has at least 1 material, with at least 1 texture assigned to it. Then go into Edit mode and select a face, then try running the operation again':
        'テクスチャが見つかりません。アクティブオブジェクトに、テクスチャが1つ以上割り当てられたマテリアルが1つ以上あることを確認してください。その後、編集モードで面を選択し、もう一度実行してください',
    'Copied texture "{image}".':
        'テクスチャ「{image}」をコピーしました。',
    'No texture has been copied yet. Use Copy Active Face Texture first.':
        'まだテクスチャがコピーされていません。先に「アクティブ面のテクスチャをコピー」を使ってください。',
    'The copied texture "{image}" can no longer be found.':
        'コピーしたテクスチャ「{image}」が見つかりません。',
    'No image texture node was found. Make sure the active object has at least 1 material, with at least 1 image texture node in its node tree.':
        '画像テクスチャノードが見つかりません。アクティブオブジェクトに、ノードツリー内に画像テクスチャノードが1つ以上あるマテリアルが1つ以上あることを確認してください。',
    'No diffuse textures were found in the selected materials':
        '選択したマテリアルにディフューズテクスチャが見つかりません',
    'No textures found.':
        'テクスチャが見つかりません。',
    'No duplicates found among {count} material(s).':
        '{count}個のマテリアルに重複は見つかりませんでした。',
    'Nothing is connected to the Material Output node':
        'マテリアル出力ノードに何も接続されていません',
    'Select at least one mesh object first':
        '先にメッシュオブジェクトを1つ以上選択してください',
    "{count} object(s) skipped - slot {slot} doesn't exist.":
        '{count}個のオブジェクトをスキップしました(スロット{slot}が存在しません)。',
    "Use 'Create Vertex Color Layer(s)' to add missing slots first.":
        '先に「頂点カラーレイヤーを作成」で不足しているスロットを追加してください。',
    'Data type: {type} / Domain: {domain}':
        'データタイプ: {type} / ドメイン: {domain}',
    '{count} object(s) already matched the chosen combination.':
        '{count}個のオブジェクトはすでに選んだ組み合わせと一致していました。',
    "No custom template has been set yet. Use the 'Set Active Material as Template' button, or pick a material in the Custom Template field":
        'カスタムテンプレートがまだ設定されていません。「アクティブなマテリアルをテンプレートに設定」ボタンを使うか、「カスタムテンプレート」欄でマテリアルを選んでください',
    'The custom template material "{material}" has no nodes.':
        'カスタムテンプレートのマテリアル「{material}」にノードがありません。',
    'The only selected material is the custom template itself. Select objects with other materials to apply it to':
        '選択されているマテリアルはカスタムテンプレート自身だけです。適用先となる他のマテリアルを持つオブジェクトを選択してください',
    'Set "{material}" as the custom template. Albedo texture slot: node "{node}".':
        '「{material}」をカスタムテンプレートに設定しました。アルベドテクスチャのスロット: ノード「{node}」。',
    'Set "{material}" as the custom template. It has no Image Texture node, so no albedo textures will be kept.':
        '「{material}」をカスタムテンプレートに設定しました。画像テクスチャノードがないため、アルベドテクスチャは保持されません。',
    'Replaced {count} duplicate material(s).':
        '{count}個の重複マテリアルを置き換えました。',
    'Selected trait has already been fully isolated in the selected object(s).':
        '選択した特性は、選択中のオブジェクトですでに完全に分離されています。',
    'There are no textures in this Blender file':
        'このBlenderファイルにはテクスチャがありません',
    'Removed {count} duplicate texture(s).':
        '{count}個の重複テクスチャを削除しました。',
    '{material}  (used by: {objects})':
        '{material}  (使用元: {objects})',
    'Object "{object}" has {count} empty material slot(s)':
        'オブジェクト「{object}」に空のマテリアルスロットが{count}個あります',
    'Object(s) with no materials at all: {objects}':
        'マテリアルがまったくないオブジェクト: {objects}',
    'No problems found.':
        '問題は見つかりませんでした。',
    'Found {count} problem(s), {materials} material(s) affected.':
        '{count}件の問題が見つかりました。影響を受けたマテリアル: {materials}個。',
    'Full report: Text Editor > "{name}"':
        '完全なレポート: テキストエディター >「{name}」',
    'Nothing new to connect: the textures are already hooked up, no matching textures were found next to the albedo textures, or there is no Principled BSDF.':
        '新たに接続するものはありません。テクスチャはすでに接続済みか、アルベドテクスチャの隣に一致するテクスチャが見つからないか、プリンシプルBSDFがありません。',
    'Collapsed {count} duplicate material slot(s) on {meshes} mesh(es).':
        '{meshes}個のメッシュで{count}個の重複マテリアルスロットをまとめました。',
    '... and {count} more.':
        '…ほか{count}件。',
    'Image Texture node "{node}" has no image':
        '画像テクスチャノード「{node}」に画像がありません',
    'Created {count} vertex color layer(s) across {objects} object(s).':
        '{objects}個のオブジェクトに{count}個の頂点カラーレイヤーを作成しました。',
    'Kept the albedo texture in {count} of them.':
        'そのうち{count}個でアルベドテクスチャを保持しました。',
    'Renamed {count} texture(s).':
        '{count}個のテクスチャの名前を変更しました。',
    '... and {count} more line(s).':
        '…ほか{count}行。',
    'Image "{image}" can\'t be found at: {path}':
        '画像「{image}」が次の場所に見つかりません: {path}',
    'UV map "{name}" (node "{node}") doesn\'t exist on: {objects}':
        'UVマップ「{name}」(ノード「{node}」)が次に存在しません: {objects}',
    'Applied custom template "{material}" to {count} material(s).':
        'カスタムテンプレート「{material}」を{count}個のマテリアルに適用しました。',
    'Saved Node:':
        '保存したノード:',
    'Color attribute "{name}" (node "{node}") doesn\'t exist on: {objects}':
        'カラー属性「{name}」(ノード「{node}」)が次に存在しません: {objects}',
    'Attribute "{name}" (node "{node}") doesn\'t exist on: {objects}':
        '属性「{name}」(ノード「{node}」)が次に存在しません: {objects}',
}
