"""Traditional Chinese (zh_HANT) translations of Material Batch Tools. Keys are the English text used in the add-on.
Text in {braces} is filled in by the add-on and must be kept as is."""

TRANSLATIONS = {
    'There are no valid materials in the selected objects':
        '所選物體中沒有有效的材質',
    'Info':
        '資訊',
    'Normal':
        '法線',
    'Roughness':
        '粗糙度',
    'Metallic':
        '金屬',
    'Ambient Occlusion':
        '環境光遮蔽',
    'Copy the currently active Image Texture node and set it as a preset for baking.':
        '複製作用中的影像紋理節點,並將其設為烘培預設。',
    'Copy':
        '複製',
    'Paste the Bake Target Node in all materials in selected objects, using the node settings previously copied with Copy button':
        '使用先前以「複製」按鈕複製的節點設定,將烘培目標節點貼上到所選物體的所有材質中',
    'Paste':
        '貼上',
    'Delete the Bake Target Node, if present, in all materials in selected objects':
        '刪除所選物體所有材質中的烘培目標節點(若存在)',
    'Delete':
        '刪除',
    'Assign a UV Map node to any Image Texture that satisfies the entered Filter, in all materials in selected objects':
        '為所選物體所有材質中符合輸入過濾條件的每個影像紋理指定一個 UV 映射節點',
    'Assign UV Map Node':
        '指定 UV 映射節點',
    "Using the specified UV Map name above, this button will overwrite the name of the UV Map in the specified UV slot, in all selected objects. If UV Map slot doesn't exist, a new UV Map will be created with that name":
        '使用上方指定的 UV 映射名稱,覆寫所有所選物體中指定 UV 槽的 UV 映射名稱。若該 UV 槽不存在,會以此名稱建立新的 UV 映射',
    'Overwrite UV Slot Name':
        '覆寫 UV 槽名稱',
    "Sets the currently selected UV Slot above as the 'active' slot in all selected objects. Does not modify the UV map name":
        '將上方選擇的 UV 槽設為所有所選物體中「作用中」的槽。不會修改 UV 映射名稱',
    'Set UV Slot as Active':
        '將 UV 槽設為作用中',
    'Assign the Vertex Color name above to all Color Attribute nodes, in all materials in selected objects':
        '將上方的頂點色彩名稱指定給所選物體所有材質中的所有色彩特性節點',
    'Assign Name to Color Nodes':
        '為色彩節點指定名稱',
    "Rename the selected Vertex Color slot in all selected objects, using the name specified above. Objects that don't have that slot are skipped":
        '使用上方指定的名稱,重新命名所有所選物體中選定的頂點色彩槽。沒有該槽的物體會被略過',
    'Rename Vertex Color Slot':
        '重新命名頂點色彩槽',
    'Ensures every selected object has at least as many Vertex Color slots as the slot number selected above, creating placeholder layers where needed. New layers use the Domain and Data Type chosen below':
        '確保每個所選物體的頂點色彩槽數量不少於上方選擇的槽編號,必要時建立佔位圖層。新圖層使用下方選擇的域與資料類型',
    'Create Vertex Color Layer(s)':
        '建立頂點色彩圖層',
    "Converts the selected Color Attribute slot in all selected objects to the Domain and Data Type chosen above. Slots that already match are skipped, as are objects that don't have the selected slot":
        '將所有所選物體中選定的色彩特性槽轉換為上方選擇的域與資料類型。已相符的槽,以及沒有該槽的物體會被略過',
    'Convert Vertex Color Slot':
        '轉換頂點色彩槽',
    'Applies the currently selected Blend Mode above to all materials, in all selected objects, by setting their Render Method and alpha nodes':
        '將上方選擇的交混模式套用到所選物體的所有材質,設定其算繪方法與 Alpha 節點',
    'Set Blend Mode':
        '設定交混模式',
    'Stores the currently active, selected node as a template':
        '將作用中的選取節點儲存為範本',
    'Set as Template Node':
        '設為範本節點',
    "Searches for all nodes of the same type, in all materials on selected objects, and copies the template node's settings into those other nodes' settings. The original template node is not modified and must still exist":
        '在所選物體的所有材質中尋找所有相同類型的節點,並將範本節點的設定複製到這些節點。原始範本節點不會被修改,且必須仍然存在',
    'Unify Node Settings':
        '統一節點設定',
    'Finds all Principled BSDF or Emission shader nodes, in all materials in all selected objects, and switches them to the shader selected above':
        '尋找所選物體所有材質中的所有原則化 BSDF 或發光著色器節點,並將其切換為上方選擇的著色器',
    'Switch Shader':
        '切換著色器',
    'Applies the selected material template, to all materials in all selected objects, while attempting to retain the albedo image texture if one exists':
        '將所選材質範本套用到所選物體的所有材質,並盡量保留反照率影像紋理(若存在)',
    'Apply Material Template':
        '套用材質範本',
    "Sets the active material as the Custom Template. Its node setup can then be applied to other materials with the 'Custom Template' option":
        '將作用中材質設為自訂範本。之後可透過「自訂範本」選項,將其節點設定套用到其他材質',
    'Set Active Material as Template':
        '將作用中材質設為範本',
    'Finds the diffuse texture assigned to the current active face, and selects it in the Image Editor':
        '尋找目前作用中面所指定的漫射紋理,並在影像編輯器中選取它',
    'Find Active Face Texture':
        '尋找作用中面的紋理',
    "Copies the diffuse texture assigned to the current active face, and stores it for pasting in another face's material":
        '複製目前作用中面所指定的漫射紋理,並保存以便貼上到其他面的材質中',
    'Copy Active Face Texture':
        '複製作用中面的紋理',
    "Pastes the previously copied diffuse texture into the selected, active face's active material":
        '將先前複製的漫射紋理貼上到所選作用中面的作用中材質',
    'Paste Active Face Texture':
        '貼上作用中面的紋理',
    "Finds the diffuse texture of every material in the selected objects, and renames the material to the texture's name (minus the file extension). Materials that share a diffuse texture but differ in other ways are numbered (_2, _3, etc). Exact duplicates are replaced by the material that already has the name":
        '尋找所選物體中每個材質的漫射紋理,並將材質重新命名為紋理名稱(不含副檔名)。漫射紋理相同但其他方面不同的材質會被編號(_2、_3 等)。完全相同的重複材質會被替換為已使用該名稱的材質',
    'Copy Diffuse Texture to Material Name':
        '將漫射紋理複製到材質名稱',
    'Searches any currently selected meshes for assigned materials with a specific trait, and isolates those polygons into a separate object (and optionally, a dedicated collection)':
        '在目前所選的網格中尋找具有特定特性的已指定材質,並將這些多邊形隔離成獨立物體(可選擇放入專用集盒)',
    'Isolate by Material Trait':
        '依材質特性隔離',
    'Updates the backface culling settings in all materials in all selected objects, based on the settings above':
        '依照上方設定,更新所選物體所有材質中的背面淘選設定',
    'Update Backface Culling':
        '更新背面淘選',
    'Rename ALL textures in this Blender file by generating a unique MD5-generated hash for each texture':
        '為每個紋理產生唯一的 MD5 雜湊,藉此重新命名此 Blender 檔案中的所有紋理',
    'Rename All Textures by Hash':
        '依雜湊重新命名所有紋理',
    "Checks all materials in all selected objects for common problems: missing images, UV map or color attribute names that don't exist on the object, no Material Output, and empty material slots. Nothing is modified. The full report is written to a text in the Text Editor":
        '檢查所選物體的所有材質中常見的問題:遺失的影像、物體上不存在的 UV 映射或色彩特性名稱、缺少材質輸出,以及空的材質槽。不會修改任何內容。完整報告會寫入文字編輯器中的一份文字',
    'Audit Materials':
        '檢查材質',
    "Finds the normal, roughness, metallic and ambient occlusion textures that belong to each material's albedo texture (by filename, e.g. brick_n, brick_r, brick_m, brick_ao) and connects them to the Principled BSDF, in all materials in all selected objects. Inputs that are already connected are left alone":
        '依檔案名稱(例如 brick_n、brick_r、brick_m、brick_ao)尋找屬於每個材質反照率紋理的法線、粗糙度、金屬與環境光遮蔽紋理,並在所選物體的所有材質中將其連接到原則化 BSDF。已連接的輸入維持不變',
    'Hook Up Texture Sets':
        '連接紋理組',
    "Finds materials in the selected objects that are identical in content - same settings, same nodes, same values, same connections and same texture pixels - and merges them into one. Names are ignored, so 'Brick' and 'Brick.001' are only merged if they really are the same, while identical materials with unrelated names are merged too. Every user of a duplicate in this Blender file is switched to the kept material, and material slots that end up holding the same material are collapsed into one":
        '尋找所選物體中內容完全相同(相同的設定、節點、數值、連接與紋理像素)的材質,並將其合併為一個。名稱會被忽略:「Brick」與「Brick.001」只有在真正相同時才會合併,而名稱無關但內容相同的材質也會合併。此 Blender 檔案中重複材質的所有使用者都會切換到保留的材質,最後包含相同材質的材質槽會合併為一個',
    'Merge Duplicate Materials':
        '合併重複材質',
    'Material Batch Tools':
        'Material Batch Tools',
    'Nodes':
        '節點',
    'Transparency & Backface Culling':
        '透明與背面淘選',
    'UV & Vertex Colors':
        'UV 與頂點色彩',
    'Isolate':
        '隔離',
    'Enable':
        '啟用',
    'Enable or disable the optional color decoration for the Bake Target Node':
        '啟用或停用烘培目標節點的選用色彩標示',
    'Color':
        '色彩',
    'Color to use for the Bake Target Node. This is purely cosmetic - it just makes the node easier to find':
        '烘培目標節點使用的色彩。僅為外觀用途,方便找到該節點',
    'UV Map':
        'UV 映射',
    'Name of the UV map to set in the UV Map node':
        '要在 UV 映射節點中設定的 UV 映射名稱',
    'Filter':
        '過濾器',
    'Only the Image Texture nodes that are set to this file format will be modified':
        '只有使用此檔案格式的影像紋理節點會被修改',
    'UV Slot':
        'UV 槽',
    'The UV Slot that will be modified by the buttons below':
        '將由下方按鈕修改的 UV 槽',
    'UV Slot 1':
        'UV 槽 1',
    'The first UV slot in the object mesh(es)':
        '物體網格中的第一個 UV 槽',
    'UV Slot 2':
        'UV 槽 2',
    'The second UV slot in the object mesh(es)':
        '物體網格中的第二個 UV 槽',
    'Name':
        '名稱',
    'Name to set in the selected Vertex Color slot':
        '要設定到所選頂點色彩槽的名稱',
    'Slot':
        '槽',
    'The Vertex Color slot (color attribute layer) that will be modified by the buttons below. Slot 1 is the first layer in the mesh':
        '將由下方按鈕修改的頂點色彩槽(色彩特性圖層)。槽 1 是網格中的第一個圖層',
    'Domain':
        '域',
    "The domain that the 'Convert Vertex Color Slot' button will convert the selected slot to":
        '「轉換頂點色彩槽」按鈕將所選槽轉換到的域',
    'Vertex':
        '頂點',
    'One color per vertex':
        '每個頂點一種色彩',
    'Face Corner':
        '面的邊角',
    'One color per face corner, allowing hard color splits between faces':
        '每個面的邊角一種色彩,可在面之間形成清楚的色彩分界',
    'Data Type':
        '資料類型',
    "The data type that the 'Convert Vertex Color Slot' button will convert the selected slot to":
        '「轉換頂點色彩槽」按鈕將所選槽轉換到的資料類型',
    '32-bit floating point color per channel - recommended for baked HDR light':
        '每通道 32 位元浮點色彩 - 建議用於烘培的 HDR 光照',
    'Byte Color':
        '位元組色彩',
    '8-bit integer color per channel - the most common format for game engines':
        '每通道 8 位元整數色彩 - 遊戲引擎最常用的格式',
    'Blend Mode':
        '交混模式',
    "The blend mode to set in the material(s). Alpha Blend uses the 'Blended' Render Method. Opaque and Alpha Clip use 'Dithered'":
        '要在材質中設定的交混模式。Alpha Blend 使用「已交混」算繪方法,不透明與 Alpha Clip 使用「遞色抖動」',
    'Opaque':
        '不透明',
    "No transparency. Any Principled BSDF 'Alpha' input connection will be removed (value reset to 1.0), and any Mix Shader + Transparent BSDF setup will be collapsed into a direct shader connection":
        '無透明。原則化 BSDF「Alpha」輸入上的連接都會被移除(數值重設為 1.0),任何「混合著色器 + 透明 BSDF」結構都會簡化為直接的著色器連接',
    'Alpha Clip':
        'Alpha Clip',
    'Pixels will be either 100 percent transparent or 100 percent opaque':
        '像素不是 100% 透明就是 100% 不透明',
    'Alpha Blend':
        'Alpha Blend',
    'Pixels will be anywhere between 0 to 100 percent transparent':
        '像素的透明度可在 0 到 100% 之間',
    'Only materials that satisfy this filter will be modified':
        '只有符合此過濾條件的材質會被修改',
    'None':
        '無',
    'No filter. All materials will be modified':
        '無過濾。所有材質都會被修改',
    'Principled BSDF Alpha':
        '原則化 BSDF Alpha',
    'There must be a Principled node in the material, and its "Alpha" input is either connected to another node or is less than 1.000':
        '材質中必須有原則化節點,且其「Alpha」輸入已連接到其他節點或小於 1.000',
    'Transparent BSDF':
        '透明 BSDF',
    'There must be at least one Transparent BSDF in the material':
        '材質中必須至少有一個透明 BSDF',
    'Clip Threshold':
        '剪輯閾值',
    'This setting is used only by Alpha Clip':
        '此設定僅供 Alpha Clip 使用',
    'Copied Node':
        '已複製的節點',
    'The name of the node from which settings were copied':
        '被複製設定的節點名稱',
    'Copied Node Type':
        '已複製節點的類型',
    'The type of the node from which settings were copied':
        '被複製設定的節點類型',
    'Copied Node Material':
        '已複製節點所在的材質',
    'The name of the material containing the node from which settings were copied':
        '包含被複製設定節點的材質名稱',
    'Label Filter':
        '標籤過濾器',
    'If specified, the Unify button will only affect any nodes that have this custom label. Case sensitive! Leave blank if you want to alter ALL nodes of the same type as the template node':
        '若有指定,「統一」按鈕只會影響帶有此自訂標籤的節點。區分大小寫!若要修改與範本節點相同類型的所有節點,請留空',
    'Shader':
        '著色器',
    'The shader to switch in all materials in all selected objects to. For example, if you select Principled, any Emission nodes will be switched to Principled':
        '所選物體所有材質中要切換成的著色器。例如選擇原則化後,所有發光節點都會切換為原則化',
    'Emission':
        '發光',
    'Fullbright / shadeless shader - not affected by scene lighting':
        '全亮 / 無明暗著色器 - 不受場景光照影響',
    'Principled BSDF':
        '原則化 BSDF',
    'Standard shader in Blender, affected by scene lighting':
        'Blender 的標準著色器,受場景光照影響',
    'Copied Texture Name':
        '已複製的紋理名稱',
    'The name of the active image texture copied from a selected face':
        '從所選面複製的作用中影像紋理名稱',
    'Template':
        '範本',
    'The node graph template to apply to all materials in all selected objects':
        '要套用到所選物體所有材質的節點範本',
    'Emissive + Color + Texture':
        '發光 + 色彩 + 紋理',
    'Blends vertex color onto texture, if one exists':
        '若有紋理,將頂點色彩混合到紋理上',
    'Emissive + Color':
        '發光 + 色彩',
    'Ignores image textures completely':
        '完全忽略影像紋理',
    'Alpha Clip + Color + Texture':
        'Alpha Clip + 色彩 + 紋理',
    'Transparency via alpha clip, and emission':
        '透過 Alpha 剪輯產生透明,並帶有發光',
    'Additive + Color + Texture':
        '疊加 + 色彩 + 紋理',
    'Combines transparency and emission for an additive effect':
        '結合透明與發光,形成疊加效果',
    'Additive + Color':
        '疊加 + 色彩',
    'Principled + Texture':
        '原則化 + 紋理',
    'Principled shading, with texture':
        '原則化著色,帶有紋理',
    'Principled + Color':
        '原則化 + 色彩',
    'Principled shading, with vertex color':
        '原則化著色,帶有頂點色彩',
    'HDR Lightmap':
        'HDR 光照貼圖',
    "Emissive but with an HDR lightmap applied for baked lighting. Your HDR's UV map must be named 'lightmap', and your HDR's filename must contain either 'light_', '.hdr' or '.exr' to be detected automatically":
        '發光,並套用 HDR 光照貼圖以呈現烘培光照。若要自動偵測,HDR 的 UV 映射必須命名為「lightmap」,且 HDR 檔案名稱必須包含「light_」、「.hdr」或「.exr」',
    'HDR Lightmap with Alpha':
        '帶 Alpha 的 HDR 光照貼圖',
    "Same as the HDR Lightmap template, but with transparency, using the diffuse/albedo texture's alpha channel":
        '與 HDR 光照貼圖範本相同,但使用漫射/反照率紋理的 Alpha 通道產生透明',
    'Mirror UV':
        '鏡像 UV',
    'Mirroring / ping pong effect applied to any UV Maps, on both X and Y axis':
        '在 X 與 Y 軸上對所有 UV 映射套用鏡像 / 乒乓效果',
    'Unmirror UV':
        '取消鏡像 UV',
    'Removes the mirror / ping pong effect from any UV Maps, on both X and Y axis':
        '在 X 與 Y 軸上移除所有 UV 映射的鏡像 / 乒乓效果',
    'Custom Template':
        '自訂範本',
    "Copies the node graph of the material chosen below onto the other materials, while keeping each material's own diffuse/albedo texture":
        '將下方所選材質的節點樹複製到其他材質,同時保留每個材質自己的漫射/反照率紋理',
    "The material whose node graph is used by the 'Custom Template' option. The diffuse/albedo texture slot is detected automatically, or you can mark it yourself by giving an Image Texture node the label 'Albedo'. Later changes to this material are picked up the next time the template is applied":
        '「自訂範本」選項所使用節點樹的材質。漫射/反照率紋理槽會自動偵測,也可以為某個影像紋理節點設定標籤「Albedo」來手動指定。之後對此材質的修改,會在下次套用範本時生效',
    'Skip Texture':
        '略過紋理',
    'Any texture containing this string in its filename will NOT be assigned in any image texture when applying a material template (optional - leave blank if unneeded)':
        '套用材質範本時,檔案名稱包含此字串的紋理不會被指定到任何影像紋理(選用 - 不需要時請留空)',
    'Camera':
        '相機',
    'Affects whether backface culling is enabled for the active camera':
        '決定是否對作用中相機啟用背面淘選',
    'Shadow':
        '陰影',
    'Affects whether backface culling is enabled for shadows':
        '決定是否對陰影啟用背面淘選',
    'Light Probe Volume':
        '燈光採樣器容體',
    'Affects whether backface culling is enabled for light probe volume capture':
        '決定在擷取燈光採樣器容體時是否啟用背面淘選',
    'Isolate to Collection':
        '隔離到集盒',
    'If enabled, any isolated meshes are moved to a separate collection for easier finding':
        '啟用後,隔離出的網格會移到獨立的集盒中,方便尋找',
    'Trait':
        '特性',
    'The trait to look for in materials, in order to isolate their assigned faces into a separate object':
        '要在材質中尋找的特性,用於將其指定的面隔離成獨立物體',
    'Transparent':
        '透明',
    "Material uses alpha transparency, via Transparent BSDF or Principled BSDF's alpha slot.":
        '材質透過透明 BSDF 或原則化 BSDF 的 Alpha 輸入使用 Alpha 透明。',
    'Emissive':
        '發光',
    "Material uses Emission shader or Principled BSDF's Emission slot":
        '材質使用發光著色器或原則化 BSDF 的發光輸入',
    'Animated':
        '有動畫',
    'Material uses an Image Sequence node, or contains animation data from keyframes and/or drivers':
        '材質使用影像序列節點,或包含來自關鍵影格和/或驅動器的動畫資料',
    '{names} and {count} more':
        '{names} 及其他 {count} 個',
    'Created bake target in {count} material(s).':
        '已在 {count} 個材質中建立烘培目標。',
    'Deleted {count} bake target node(s).':
        '已刪除 {count} 個烘培目標節點。',
    'Created and assigned {count} UV Map node(s).':
        '已建立並指定 {count} 個 UV 映射節點。',
    'Renamed the UV map layer for {count} object(s).':
        '已為 {count} 個物體重新命名 UV 映射圖層。',
    'Set the active UV slot for {count} object(s).':
        '已為 {count} 個物體設定作用中 UV 槽。',
    'Assigned vertex color layer in {count} material(s).':
        '已在 {count} 個材質中指定頂點色彩圖層。',
    'Renamed vertex color slot in {count} object(s).':
        '已在 {count} 個物體中重新命名頂點色彩槽。',
    'Converted color attribute slot in {count} object(s).':
        '已在 {count} 個物體中轉換色彩特性槽。',
    'Updated alpha settings for {count} material(s).':
        '已更新 {count} 個材質的 Alpha 設定。',
    'Applied unified node settings in {count} material(s).':
        '已在 {count} 個材質中套用統一的節點設定。',
    'Switched shader in {count} material(s).':
        '已在 {count} 個材質中切換著色器。',
    'Applied template to {count} material(s).':
        '已將範本套用到 {count} 個材質。',
    'Renamed {count} material(s).':
        '已重新命名 {count} 個材質。',
    'Isolated {count} material(s) with the trait "{trait}" into {objects} separate object(s).':
        '已將 {count} 個具有特性「{trait}」的材質隔離到 {objects} 個獨立物體中。',
    'Updated backface culling settings in {count} material(s).':
        '已更新 {count} 個材質中的背面淘選設定。',
    'Audited {count} material(s) on {objects} object(s).':
        '已檢查 {objects} 個物體上的 {count} 個材質。',
    'Material Audit':
        '材質檢查',
    'Hooked up textures in {count} of {total} material(s).':
        '已在 {total} 個材質中的 {count} 個連接紋理。',
    'Merged {count} duplicate material(s) into {kept} material(s).':
        '已將 {count} 個重複材質合併為 {kept} 個材質。',
    'Node Unify':
        '節點統一',
    'Bake Target Node':
        '烘培目標節點',
    'Material Templates':
        '材質範本',
    'Texture Sets':
        '紋理組',
    'Transparency':
        '透明',
    'Backface Culling':
        '背面淘選',
    'Vertex Colors':
        '頂點色彩',
    'Has no nodes':
        '沒有節點',
    'Has no Material Output node':
        '沒有材質輸出節點',
    'Select a mesh object that has a material with nodes first':
        '請先選取一個帶有使用節點之材質的網格物體',
    'There is no active Image Texture node with an image loaded. Click on an Image Texture node to set it as active first':
        '沒有已載入影像的作用中影像紋理節點。請先點擊一個影像紋理節點將其設為作用中',
    'Copied "{image}" as the Bake Target.':
        '已將「{image}」複製為烘培目標。',
    'There is no currently set Bake Target. Use the Copy button first to set one.':
        '尚未設定烘培目標。請先使用「複製」按鈕進行設定。',
    'The previously copied Bake Target image texture can no longer be found.':
        '已找不到先前複製的烘培目標影像紋理。',
    'There is no active node. Click on a node to set one as active':
        '沒有作用中的節點。請點擊一個節點將其設為作用中',
    'Set "{node}" as the template node.':
        '已將「{node}」設為範本節點。',
    "You haven't set a template yet. Use the Set as Template button to set one.":
        '你尚未設定範本。請使用「設為範本節點」按鈕進行設定。',
    "The template node's parent material no longer exists. Use the Set as Template button to set a new one":
        '範本節點所在的材質已不存在。請使用「設為範本節點」按鈕重新設定',
    'The template node no longer exists. Use the Set as Template button to set a new one':
        '範本節點已不存在。請使用「設為範本節點」按鈕重新設定',
    'The active face has no material with nodes assigned to it.':
        '作用中面沒有指定帶節點的材質。',
    'No texture was found. Make sure the active object has at least 1 material, with at least 1 texture assigned to it. Then go into Edit mode and select a face, then try running the operation again':
        '找不到紋理。請確認作用中物體至少有 1 個材質,且其中至少指定了 1 個紋理。接著進入編輯模式選取一個面,再重新執行此操作',
    'Copied texture "{image}".':
        '已複製紋理「{image}」。',
    'No texture has been copied yet. Use Copy Active Face Texture first.':
        '尚未複製任何紋理。請先使用「複製作用中面的紋理」。',
    'The copied texture "{image}" can no longer be found.':
        '已找不到複製的紋理「{image}」。',
    'No image texture node was found. Make sure the active object has at least 1 material, with at least 1 image texture node in its node tree.':
        '找不到影像紋理節點。請確認作用中物體至少有 1 個材質,且其節點樹中至少有 1 個影像紋理節點。',
    'No diffuse textures were found in the selected materials':
        '所選材質中找不到漫射紋理',
    'No textures found.':
        '找不到紋理。',
    'No duplicates found among {count} material(s).':
        '在 {count} 個材質中沒有找到重複項目。',
    'Nothing is connected to the Material Output node':
        '沒有任何內容連接到材質輸出節點',
    'Select at least one mesh object first':
        '請先至少選取一個網格物體',
    "{count} object(s) skipped - slot {slot} doesn't exist.":
        '已略過 {count} 個物體 - 槽 {slot} 不存在。',
    "Use 'Create Vertex Color Layer(s)' to add missing slots first.":
        '請先使用「建立頂點色彩圖層」加入缺少的槽。',
    'Data type: {type} / Domain: {domain}':
        '資料類型:{type} / 域:{domain}',
    '{count} object(s) already matched the chosen combination.':
        '有 {count} 個物體已符合所選組合。',
    "No custom template has been set yet. Use the 'Set Active Material as Template' button, or pick a material in the Custom Template field":
        '尚未設定自訂範本。請使用「將作用中材質設為範本」按鈕,或在「自訂範本」欄位中選擇一個材質',
    'The custom template material "{material}" has no nodes.':
        '自訂範本材質「{material}」沒有節點。',
    'The only selected material is the custom template itself. Select objects with other materials to apply it to':
        '唯一選取的材質就是自訂範本本身。請選取帶有其他材質的物體來套用它',
    'Set "{material}" as the custom template. Albedo texture slot: node "{node}".':
        '已將「{material}」設為自訂範本。反照率紋理槽:節點「{node}」。',
    'Set "{material}" as the custom template. It has no Image Texture node, so no albedo textures will be kept.':
        '已將「{material}」設為自訂範本。它沒有影像紋理節點,因此不會保留任何反照率紋理。',
    'Replaced {count} duplicate material(s).':
        '已替換 {count} 個重複材質。',
    'Selected trait has already been fully isolated in the selected object(s).':
        '所選特性已在所選物體中完全隔離。',
    'There are no textures in this Blender file':
        '此 Blender 檔案中沒有紋理',
    'Removed {count} duplicate texture(s).':
        '已移除 {count} 個重複紋理。',
    '{material}  (used by: {objects})':
        '{material}  (使用者:{objects})',
    'Object "{object}" has {count} empty material slot(s)':
        '物體「{object}」有 {count} 個空的材質槽',
    'Object(s) with no materials at all: {objects}':
        '完全沒有材質的物體:{objects}',
    'No problems found.':
        '沒有發現問題。',
    'Found {count} problem(s), {materials} material(s) affected.':
        '發現 {count} 個問題,影響 {materials} 個材質。',
    'Full report: Text Editor > "{name}"':
        '完整報告:文字編輯器 >「{name}」',
    'Nothing new to connect: the textures are already hooked up, no matching textures were found next to the albedo textures, or there is no Principled BSDF.':
        '沒有可新連接的內容:紋理已連接、在反照率紋理旁找不到相符的紋理,或沒有原則化 BSDF。',
    'Collapsed {count} duplicate material slot(s) on {meshes} mesh(es).':
        '已在 {meshes} 個網格上合併 {count} 個重複的材質槽。',
    '... and {count} more.':
        '…以及其他 {count} 項。',
    'Image Texture node "{node}" has no image':
        '影像紋理節點「{node}」沒有影像',
    'Created {count} vertex color layer(s) across {objects} object(s).':
        '已在 {objects} 個物體上建立 {count} 個頂點色彩圖層。',
    'Kept the albedo texture in {count} of them.':
        '其中 {count} 個保留了反照率紋理。',
    'Renamed {count} texture(s).':
        '已重新命名 {count} 個紋理。',
    '... and {count} more line(s).':
        '…以及其他 {count} 行。',
    'Image "{image}" can\'t be found at: {path}':
        '找不到影像「{image}」,路徑:{path}',
    'UV map "{name}" (node "{node}") doesn\'t exist on: {objects}':
        'UV 映射「{name}」(節點「{node}」)在以下物體上不存在:{objects}',
    'Applied custom template "{material}" to {count} material(s).':
        '已將自訂範本「{material}」套用到 {count} 個材質。',
    'Saved Node:':
        '已儲存的節點:',
    'Color attribute "{name}" (node "{node}") doesn\'t exist on: {objects}':
        '色彩特性「{name}」(節點「{node}」)在以下物體上不存在:{objects}',
    'Attribute "{name}" (node "{node}") doesn\'t exist on: {objects}':
        '特性「{name}」(節點「{node}」)在以下物體上不存在:{objects}',
}
