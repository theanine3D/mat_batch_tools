"""Simplified Chinese (zh_HANS) translations of Material Batch Tools. Keys are the English text used in the add-on.
Text in {braces} is filled in by the add-on and must be kept as is."""

TRANSLATIONS = {
    'There are no valid materials in the selected objects':
        '所选物体中没有有效的材质',
    'Info':
        '信息',
    'Normal':
        '法向',
    'Roughness':
        '糙度',
    'Metallic':
        '金属度',
    'Ambient Occlusion':
        '环境光遮蔽 (AO)',
    'Copy the currently active Image Texture node and set it as a preset for baking.':
        '复制当前活动的图像纹理节点,并将其设为烘焙预设。',
    'Copy':
        '复制',
    'Paste the Bake Target Node in all materials in selected objects, using the node settings previously copied with Copy button':
        '使用之前通过“复制”按钮复制的节点设置,将烘焙目标节点粘贴到所选物体的所有材质中',
    'Paste':
        '粘贴',
    'Delete the Bake Target Node, if present, in all materials in selected objects':
        '删除所选物体所有材质中的烘焙目标节点(如果存在)',
    'Delete':
        '删除',
    'Assign a UV Map node to any Image Texture that satisfies the entered Filter, in all materials in selected objects':
        '为所选物体所有材质中符合所输入过滤条件的每个图像纹理分配一个 UV 贴图节点',
    'Assign UV Map Node':
        '分配 UV 贴图节点',
    "Using the specified UV Map name above, this button will overwrite the name of the UV Map in the specified UV slot, in all selected objects. If UV Map slot doesn't exist, a new UV Map will be created with that name":
        '使用上方指定的 UV 贴图名称,覆盖所有所选物体中指定 UV 槽的 UV 贴图名称。如果该 UV 槽不存在,则会以该名称新建一个 UV 贴图',
    'Overwrite UV Slot Name':
        '覆盖 UV 槽名称',
    "Sets the currently selected UV Slot above as the 'active' slot in all selected objects. Does not modify the UV map name":
        '将上方选择的 UV 槽设为所有所选物体中的“活动”槽。不会修改 UV 贴图名称',
    'Set UV Slot as Active':
        '将 UV 槽设为活动',
    'Assign the Vertex Color name above to all Color Attribute nodes, in all materials in selected objects':
        '将上方的顶点色名称分配给所选物体所有材质中的所有颜色属性节点',
    'Assign Name to Color Nodes':
        '为颜色节点分配名称',
    "Rename the selected Vertex Color slot in all selected objects, using the name specified above. Objects that don't have that slot are skipped":
        '使用上方指定的名称,重命名所有所选物体中选定的顶点色槽。没有该槽的物体将被跳过',
    'Rename Vertex Color Slot':
        '重命名顶点色槽',
    'Ensures every selected object has at least as many Vertex Color slots as the slot number selected above, creating placeholder layers where needed. New layers use the Domain and Data Type chosen below':
        '确保每个所选物体的顶点色槽数量不少于上方选择的槽编号,必要时创建占位层。新层使用下方选择的域和数据类型',
    'Create Vertex Color Layer(s)':
        '创建顶点色层',
    "Converts the selected Color Attribute slot in all selected objects to the Domain and Data Type chosen above. Slots that already match are skipped, as are objects that don't have the selected slot":
        '将所有所选物体中选定的颜色属性槽转换为上方选择的域和数据类型。已匹配的槽以及没有该槽的物体将被跳过',
    'Convert Vertex Color Slot':
        '转换顶点色槽',
    'Applies the currently selected Blend Mode above to all materials, in all selected objects, by setting their Render Method and alpha nodes':
        '将上方选择的混合模式应用到所选物体的所有材质,设置其渲染方法和 Alpha 节点',
    'Set Blend Mode':
        '设置混合模式',
    'Stores the currently active, selected node as a template':
        '将当前活动的选中节点存储为模板',
    'Set as Template Node':
        '设为模板节点',
    "Searches for all nodes of the same type, in all materials on selected objects, and copies the template node's settings into those other nodes' settings. The original template node is not modified and must still exist":
        '在所选物体的所有材质中查找所有同类型节点,并将模板节点的设置复制到这些节点中。原模板节点不会被修改,且必须仍然存在',
    'Unify Node Settings':
        '统一节点设置',
    'Finds all Principled BSDF or Emission shader nodes, in all materials in all selected objects, and switches them to the shader selected above':
        '查找所选物体所有材质中的所有原理化 BSDF 或自发光着色器节点,并将其切换为上方选择的着色器',
    'Switch Shader':
        '切换着色器',
    'Applies the selected material template, to all materials in all selected objects, while attempting to retain the albedo image texture if one exists':
        '将所选材质模板应用到所选物体的所有材质,并尽量保留反照率图像纹理(如果存在)',
    'Apply Material Template':
        '应用材质模板',
    "Sets the active material as the Custom Template. Its node setup can then be applied to other materials with the 'Custom Template' option":
        '将活动材质设为自定义模板。之后可通过“自定义模板”选项将其节点设置应用到其他材质',
    'Set Active Material as Template':
        '将活动材质设为模板',
    'Finds the diffuse texture assigned to the current active face, and selects it in the Image Editor':
        '查找当前活动面所分配的漫射纹理,并在图像编辑器中选中它',
    'Find Active Face Texture':
        '查找活动面纹理',
    "Copies the diffuse texture assigned to the current active face, and stores it for pasting in another face's material":
        '复制当前活动面所分配的漫射纹理,并保存以便粘贴到其他面的材质中',
    'Copy Active Face Texture':
        '复制活动面纹理',
    "Pastes the previously copied diffuse texture into the selected, active face's active material":
        '将之前复制的漫射纹理粘贴到所选活动面的活动材质中',
    'Paste Active Face Texture':
        '粘贴活动面纹理',
    "Finds the diffuse texture of every material in the selected objects, and renames the material to the texture's name (minus the file extension). Materials that share a diffuse texture but differ in other ways are numbered (_2, _3, etc). Exact duplicates are replaced by the material that already has the name":
        '查找所选物体中每个材质的漫射纹理,并将材质重命名为纹理名称(不含文件扩展名)。漫射纹理相同但其他方面不同的材质会被编号(_2、_3 等)。完全相同的重复材质会被替换为已使用该名称的材质',
    'Copy Diffuse Texture to Material Name':
        '将漫射纹理复制到材质名称',
    'Searches any currently selected meshes for assigned materials with a specific trait, and isolates those polygons into a separate object (and optionally, a dedicated collection)':
        '在当前所选网格中查找具有特定特征的已分配材质,并将这些多边形隔离为单独的物体(可选:放入专用集合)',
    'Isolate by Material Trait':
        '按材质特征隔离',
    'Updates the backface culling settings in all materials in all selected objects, based on the settings above':
        '根据上方设置,更新所选物体所有材质中的背面剔除设置',
    'Update Backface Culling':
        '更新背面剔除',
    'Rename ALL textures in this Blender file by generating a unique MD5-generated hash for each texture':
        '为每个纹理生成唯一的 MD5 哈希,以此重命名此 Blender 文件中的所有纹理',
    'Rename All Textures by Hash':
        '按哈希重命名所有纹理',
    "Checks all materials in all selected objects for common problems: missing images, UV map or color attribute names that don't exist on the object, no Material Output, and empty material slots. Nothing is modified. The full report is written to a text in the Text Editor":
        '检查所选物体的所有材质中的常见问题:缺失的图像、物体上不存在的 UV 贴图或颜色属性名称、缺少材质输出以及空的材质槽。不会修改任何内容。完整报告会写入文本编辑器中的一个文本',
    'Audit Materials':
        '检查材质',
    "Finds the normal, roughness, metallic and ambient occlusion textures that belong to each material's albedo texture (by filename, e.g. brick_n, brick_r, brick_m, brick_ao) and connects them to the Principled BSDF, in all materials in all selected objects. Inputs that are already connected are left alone":
        '根据文件名(例如 brick_n、brick_r、brick_m、brick_ao)查找属于每个材质反照率纹理的法线、糙度、金属度和环境光遮蔽纹理,并在所选物体的所有材质中将其连接到原理化 BSDF。已连接的输入保持不变',
    'Hook Up Texture Sets':
        '连接纹理组',
    "Finds materials in the selected objects that are identical in content - same settings, same nodes, same values, same connections and same texture pixels - and merges them into one. Names are ignored, so 'Brick' and 'Brick.001' are only merged if they really are the same, while identical materials with unrelated names are merged too. Every user of a duplicate in this Blender file is switched to the kept material, and material slots that end up holding the same material are collapsed into one":
        '查找所选物体中内容完全相同(相同的设置、节点、数值、连接和纹理像素)的材质,并将其合并为一个。名称会被忽略:“Brick”和“Brick.001”只有在真正相同时才会合并,而名称无关但内容相同的材质也会合并。此 Blender 文件中重复材质的所有用户都会切换到保留的材质,最终包含同一材质的材质槽会合并为一个',
    'Merge Duplicate Materials':
        '合并重复材质',
    'Material Batch Tools':
        'Material Batch Tools',
    'Nodes':
        '节点',
    'Transparency & Backface Culling':
        '透明与背面剔除',
    'UV & Vertex Colors':
        'UV 与顶点色',
    'Isolate':
        '隔离',
    'Enable':
        '启用',
    'Enable or disable the optional color decoration for the Bake Target Node':
        '启用或禁用烘焙目标节点的可选颜色标记',
    'Color':
        '颜色',
    'Color to use for the Bake Target Node. This is purely cosmetic - it just makes the node easier to find':
        '烘焙目标节点使用的颜色。仅用于外观,方便找到该节点',
    'UV Map':
        'UV 贴图',
    'Name of the UV map to set in the UV Map node':
        '要在 UV 贴图节点中设置的 UV 贴图名称',
    'Filter':
        '过滤',
    'Only the Image Texture nodes that are set to this file format will be modified':
        '只有使用此文件格式的图像纹理节点会被修改',
    'UV Slot':
        'UV 槽',
    'The UV Slot that will be modified by the buttons below':
        '将由下方按钮修改的 UV 槽',
    'UV Slot 1':
        'UV 槽 1',
    'The first UV slot in the object mesh(es)':
        '物体网格中的第一个 UV 槽',
    'UV Slot 2':
        'UV 槽 2',
    'The second UV slot in the object mesh(es)':
        '物体网格中的第二个 UV 槽',
    'Name':
        '名称',
    'Name to set in the selected Vertex Color slot':
        '要设置到所选顶点色槽的名称',
    'Slot':
        '槽',
    'The Vertex Color slot (color attribute layer) that will be modified by the buttons below. Slot 1 is the first layer in the mesh':
        '将由下方按钮修改的顶点色槽(颜色属性层)。槽 1 是网格中的第一层',
    'Domain':
        '域',
    "The domain that the 'Convert Vertex Color Slot' button will convert the selected slot to":
        '“转换顶点色槽”按钮将所选槽转换到的域',
    'Vertex':
        '顶点',
    'One color per vertex':
        '每个顶点一种颜色',
    'Face Corner':
        '面拐',
    'One color per face corner, allowing hard color splits between faces':
        '每个面拐一种颜色,可在面之间形成硬颜色分界',
    'Data Type':
        '数据类型',
    "The data type that the 'Convert Vertex Color Slot' button will convert the selected slot to":
        '“转换顶点色槽”按钮将所选槽转换到的数据类型',
    '32-bit floating point color per channel - recommended for baked HDR light':
        '每通道 32 位浮点颜色 - 推荐用于烘焙的 HDR 光照',
    'Byte Color':
        '字节颜色',
    '8-bit integer color per channel - the most common format for game engines':
        '每通道 8 位整数颜色 - 游戏引擎最常用的格式',
    'Blend Mode':
        '混合模式',
    "The blend mode to set in the material(s). Alpha Blend uses the 'Blended' Render Method. Opaque and Alpha Clip use 'Dithered'":
        '要在材质中设置的混合模式。Alpha Blend 使用“混合”渲染方法,不透明和 Alpha Clip 使用“抖动”',
    'Opaque':
        '不透明',
    "No transparency. Any Principled BSDF 'Alpha' input connection will be removed (value reset to 1.0), and any Mix Shader + Transparent BSDF setup will be collapsed into a direct shader connection":
        '无透明。原理化 BSDF 的“Alpha”输入上的连接都会被移除(数值重置为 1.0),任何“混合着色器 + 透明 BSDF”结构都会被简化为直接的着色器连接',
    'Alpha Clip':
        'Alpha Clip',
    'Pixels will be either 100 percent transparent or 100 percent opaque':
        '像素要么 100% 透明,要么 100% 不透明',
    'Alpha Blend':
        'Alpha Blend',
    'Pixels will be anywhere between 0 to 100 percent transparent':
        '像素的透明度可在 0 到 100% 之间',
    'Only materials that satisfy this filter will be modified':
        '只有满足此过滤条件的材质会被修改',
    'None':
        '无',
    'No filter. All materials will be modified':
        '无过滤。所有材质都会被修改',
    'Principled BSDF Alpha':
        '原理化 BSDF Alpha',
    'There must be a Principled node in the material, and its "Alpha" input is either connected to another node or is less than 1.000':
        '材质中必须有原理化节点,且其“Alpha”输入已连接到其他节点或小于 1.000',
    'Transparent BSDF':
        '透明 BSDF',
    'There must be at least one Transparent BSDF in the material':
        '材质中必须至少有一个透明 BSDF',
    'Clip Threshold':
        '钳制阈值',
    'This setting is used only by Alpha Clip':
        '此设置仅用于 Alpha Clip',
    'Copied Node':
        '已复制的节点',
    'The name of the node from which settings were copied':
        '被复制设置的节点名称',
    'Copied Node Type':
        '已复制节点的类型',
    'The type of the node from which settings were copied':
        '被复制设置的节点类型',
    'Copied Node Material':
        '已复制节点所在材质',
    'The name of the material containing the node from which settings were copied':
        '包含被复制设置节点的材质名称',
    'Label Filter':
        '标签过滤',
    'If specified, the Unify button will only affect any nodes that have this custom label. Case sensitive! Leave blank if you want to alter ALL nodes of the same type as the template node':
        '如果指定,“统一”按钮只会影响带有此自定义标签的节点。区分大小写!若要修改与模板节点同类型的所有节点,请留空',
    'Shader':
        '着色器',
    'The shader to switch in all materials in all selected objects to. For example, if you select Principled, any Emission nodes will be switched to Principled':
        '所选物体所有材质中要切换到的着色器。例如选择原理化后,所有自发光节点都会切换为原理化',
    'Emission':
        '自发光',
    'Fullbright / shadeless shader - not affected by scene lighting':
        '全亮 / 无明暗着色器 - 不受场景光照影响',
    'Principled BSDF':
        '原理化 BSDF',
    'Standard shader in Blender, affected by scene lighting':
        'Blender 的标准着色器,受场景光照影响',
    'Copied Texture Name':
        '已复制的纹理名称',
    'The name of the active image texture copied from a selected face':
        '从所选面复制的活动图像纹理名称',
    'Template':
        '模板',
    'The node graph template to apply to all materials in all selected objects':
        '要应用到所选物体所有材质的节点模板',
    'Emissive + Color + Texture':
        '自发光 + 颜色 + 纹理',
    'Blends vertex color onto texture, if one exists':
        '若有纹理,将顶点色混合到纹理上',
    'Emissive + Color':
        '自发光 + 颜色',
    'Ignores image textures completely':
        '完全忽略图像纹理',
    'Alpha Clip + Color + Texture':
        'Alpha Clip + 颜色 + 纹理',
    'Transparency via alpha clip, and emission':
        '通过 Alpha 裁剪实现透明,并带自发光',
    'Additive + Color + Texture':
        '相加 + 颜色 + 纹理',
    'Combines transparency and emission for an additive effect':
        '结合透明与自发光,形成相加效果',
    'Additive + Color':
        '相加 + 颜色',
    'Principled + Texture':
        '原理化 + 纹理',
    'Principled shading, with texture':
        '原理化着色,带纹理',
    'Principled + Color':
        '原理化 + 颜色',
    'Principled shading, with vertex color':
        '原理化着色,带顶点色',
    'HDR Lightmap':
        'HDR 光照贴图',
    "Emissive but with an HDR lightmap applied for baked lighting. Your HDR's UV map must be named 'lightmap', and your HDR's filename must contain either 'light_', '.hdr' or '.exr' to be detected automatically":
        '自发光,并应用 HDR 光照贴图以实现烘焙光照。要被自动识别,HDR 的 UV 贴图必须命名为“lightmap”,且 HDR 文件名必须包含“light_”、“.hdr”或“.exr”',
    'HDR Lightmap with Alpha':
        '带 Alpha 的 HDR 光照贴图',
    "Same as the HDR Lightmap template, but with transparency, using the diffuse/albedo texture's alpha channel":
        '与 HDR 光照贴图模板相同,但使用漫射/反照率纹理的 Alpha 通道实现透明',
    'Mirror UV':
        '镜像 UV',
    'Mirroring / ping pong effect applied to any UV Maps, on both X and Y axis':
        '在 X 和 Y 轴上对所有 UV 贴图应用镜像 / 乒乓效果',
    'Unmirror UV':
        '取消镜像 UV',
    'Removes the mirror / ping pong effect from any UV Maps, on both X and Y axis':
        '在 X 和 Y 轴上移除所有 UV 贴图的镜像 / 乒乓效果',
    'Custom Template':
        '自定义模板',
    "Copies the node graph of the material chosen below onto the other materials, while keeping each material's own diffuse/albedo texture":
        '将下方所选材质的节点树复制到其他材质上,同时保留每个材质自己的漫射/反照率纹理',
    "The material whose node graph is used by the 'Custom Template' option. The diffuse/albedo texture slot is detected automatically, or you can mark it yourself by giving an Image Texture node the label 'Albedo'. Later changes to this material are picked up the next time the template is applied":
        '“自定义模板”选项所使用节点树的材质。漫射/反照率纹理槽会自动识别,也可以为某个图像纹理节点设置标签“Albedo”来手动指定。之后对该材质的修改会在下次应用模板时生效',
    'Skip Texture':
        '跳过纹理',
    'Any texture containing this string in its filename will NOT be assigned in any image texture when applying a material template (optional - leave blank if unneeded)':
        '应用材质模板时,文件名包含此字符串的纹理不会被分配到任何图像纹理中(可选 - 不需要时留空)',
    'Camera':
        '摄像机',
    'Affects whether backface culling is enabled for the active camera':
        '决定是否对活动摄像机启用背面剔除',
    'Shadow':
        '阴影',
    'Affects whether backface culling is enabled for shadows':
        '决定是否对阴影启用背面剔除',
    'Light Probe Volume':
        '体积光照探头',
    'Affects whether backface culling is enabled for light probe volume capture':
        '决定在捕获体积光照探头时是否启用背面剔除',
    'Isolate to Collection':
        '隔离到集合',
    'If enabled, any isolated meshes are moved to a separate collection for easier finding':
        '启用后,隔离出的网格会移动到单独的集合中,便于查找',
    'Trait':
        '特征',
    'The trait to look for in materials, in order to isolate their assigned faces into a separate object':
        '在材质中查找的特征,用于将其分配的面隔离为单独的物体',
    'Transparent':
        '透明',
    "Material uses alpha transparency, via Transparent BSDF or Principled BSDF's alpha slot.":
        '材质通过透明 BSDF 或原理化 BSDF 的 Alpha 输入使用 Alpha 透明。',
    'Emissive':
        '自发光',
    "Material uses Emission shader or Principled BSDF's Emission slot":
        '材质使用自发光着色器或原理化 BSDF 的自发光输入',
    'Animated':
        '动画',
    'Material uses an Image Sequence node, or contains animation data from keyframes and/or drivers':
        '材质使用图像序列节点,或包含来自关键帧和/或驱动器的动画数据',
    '{names} and {count} more':
        '{names} 等另外 {count} 个',
    'Created bake target in {count} material(s).':
        '已在 {count} 个材质中创建烘焙目标。',
    'Deleted {count} bake target node(s).':
        '已删除 {count} 个烘焙目标节点。',
    'Created and assigned {count} UV Map node(s).':
        '已创建并分配 {count} 个 UV 贴图节点。',
    'Renamed the UV map layer for {count} object(s).':
        '已为 {count} 个物体重命名 UV 贴图层。',
    'Set the active UV slot for {count} object(s).':
        '已为 {count} 个物体设置活动 UV 槽。',
    'Assigned vertex color layer in {count} material(s).':
        '已在 {count} 个材质中分配顶点色层。',
    'Renamed vertex color slot in {count} object(s).':
        '已在 {count} 个物体中重命名顶点色槽。',
    'Converted color attribute slot in {count} object(s).':
        '已在 {count} 个物体中转换颜色属性槽。',
    'Updated alpha settings for {count} material(s).':
        '已更新 {count} 个材质的 Alpha 设置。',
    'Applied unified node settings in {count} material(s).':
        '已在 {count} 个材质中应用统一的节点设置。',
    'Switched shader in {count} material(s).':
        '已在 {count} 个材质中切换着色器。',
    'Applied template to {count} material(s).':
        '已将模板应用到 {count} 个材质。',
    'Renamed {count} material(s).':
        '已重命名 {count} 个材质。',
    'Isolated {count} material(s) with the trait "{trait}" into {objects} separate object(s).':
        '已将 {count} 个具有特征“{trait}”的材质隔离到 {objects} 个单独的物体中。',
    'Updated backface culling settings in {count} material(s).':
        '已更新 {count} 个材质中的背面剔除设置。',
    'Audited {count} material(s) on {objects} object(s).':
        '已检查 {objects} 个物体上的 {count} 个材质。',
    'Material Audit':
        '材质检查',
    'Hooked up textures in {count} of {total} material(s).':
        '已在 {total} 个材质中的 {count} 个中连接纹理。',
    'Merged {count} duplicate material(s) into {kept} material(s).':
        '已将 {count} 个重复材质合并为 {kept} 个材质。',
    'Node Unify':
        '节点统一',
    'Bake Target Node':
        '烘焙目标节点',
    'Material Templates':
        '材质模板',
    'Texture Sets':
        '纹理组',
    'Transparency':
        '透明',
    'Backface Culling':
        '背面剔除',
    'Vertex Colors':
        '顶点色',
    'Has no nodes':
        '没有节点',
    'Has no Material Output node':
        '没有材质输出节点',
    'Select a mesh object that has a material with nodes first':
        '请先选择一个带有使用节点的材质的网格物体',
    'There is no active Image Texture node with an image loaded. Click on an Image Texture node to set it as active first':
        '没有已加载图像的活动图像纹理节点。请先点击一个图像纹理节点将其设为活动',
    'Copied "{image}" as the Bake Target.':
        '已将“{image}”复制为烘焙目标。',
    'There is no currently set Bake Target. Use the Copy button first to set one.':
        '尚未设置烘焙目标。请先使用“复制”按钮进行设置。',
    'The previously copied Bake Target image texture can no longer be found.':
        '之前复制的烘焙目标图像纹理已找不到。',
    'There is no active node. Click on a node to set one as active':
        '没有活动节点。请点击一个节点将其设为活动',
    'Set "{node}" as the template node.':
        '已将“{node}”设为模板节点。',
    "You haven't set a template yet. Use the Set as Template button to set one.":
        '你还没有设置模板。请使用“设为模板节点”按钮进行设置。',
    "The template node's parent material no longer exists. Use the Set as Template button to set a new one":
        '模板节点所在的材质已不存在。请使用“设为模板节点”按钮重新设置',
    'The template node no longer exists. Use the Set as Template button to set a new one':
        '模板节点已不存在。请使用“设为模板节点”按钮重新设置',
    'The active face has no material with nodes assigned to it.':
        '活动面没有分配带节点的材质。',
    'No texture was found. Make sure the active object has at least 1 material, with at least 1 texture assigned to it. Then go into Edit mode and select a face, then try running the operation again':
        '未找到纹理。请确保活动物体至少有 1 个材质,且其中至少分配了 1 个纹理。然后进入编辑模式选择一个面,再重新运行此操作',
    'Copied texture "{image}".':
        '已复制纹理“{image}”。',
    'No texture has been copied yet. Use Copy Active Face Texture first.':
        '尚未复制任何纹理。请先使用“复制活动面纹理”。',
    'The copied texture "{image}" can no longer be found.':
        '已复制的纹理“{image}”已找不到。',
    'No image texture node was found. Make sure the active object has at least 1 material, with at least 1 image texture node in its node tree.':
        '未找到图像纹理节点。请确保活动物体至少有 1 个材质,且其节点树中至少有 1 个图像纹理节点。',
    'No diffuse textures were found in the selected materials':
        '所选材质中未找到漫射纹理',
    'No textures found.':
        '未找到纹理。',
    'No duplicates found among {count} material(s).':
        '在 {count} 个材质中未找到重复项。',
    'Nothing is connected to the Material Output node':
        '没有任何内容连接到材质输出节点',
    'Select at least one mesh object first':
        '请先至少选择一个网格物体',
    "{count} object(s) skipped - slot {slot} doesn't exist.":
        '已跳过 {count} 个物体 - 槽 {slot} 不存在。',
    "Use 'Create Vertex Color Layer(s)' to add missing slots first.":
        '请先使用“创建顶点色层”添加缺少的槽。',
    'Data type: {type} / Domain: {domain}':
        '数据类型:{type} / 域:{domain}',
    '{count} object(s) already matched the chosen combination.':
        '有 {count} 个物体已符合所选组合。',
    "No custom template has been set yet. Use the 'Set Active Material as Template' button, or pick a material in the Custom Template field":
        '尚未设置自定义模板。请使用“将活动材质设为模板”按钮,或在“自定义模板”字段中选择一个材质',
    'The custom template material "{material}" has no nodes.':
        '自定义模板材质“{material}”没有节点。',
    'The only selected material is the custom template itself. Select objects with other materials to apply it to':
        '唯一选中的材质就是自定义模板本身。请选择带有其他材质的物体来应用它',
    'Set "{material}" as the custom template. Albedo texture slot: node "{node}".':
        '已将“{material}”设为自定义模板。反照率纹理槽:节点“{node}”。',
    'Set "{material}" as the custom template. It has no Image Texture node, so no albedo textures will be kept.':
        '已将“{material}”设为自定义模板。它没有图像纹理节点,因此不会保留任何反照率纹理。',
    'Replaced {count} duplicate material(s).':
        '已替换 {count} 个重复材质。',
    'Selected trait has already been fully isolated in the selected object(s).':
        '所选特征已在所选物体中完全隔离。',
    'There are no textures in this Blender file':
        '此 Blender 文件中没有纹理',
    'Removed {count} duplicate texture(s).':
        '已移除 {count} 个重复纹理。',
    '{material}  (used by: {objects})':
        '{material}  (使用者:{objects})',
    'Object "{object}" has {count} empty material slot(s)':
        '物体“{object}”有 {count} 个空材质槽',
    'Object(s) with no materials at all: {objects}':
        '完全没有材质的物体:{objects}',
    'No problems found.':
        '未发现问题。',
    'Found {count} problem(s), {materials} material(s) affected.':
        '发现 {count} 个问题,涉及 {materials} 个材质。',
    'Full report: Text Editor > "{name}"':
        '完整报告:文本编辑器 >“{name}”',
    'Nothing new to connect: the textures are already hooked up, no matching textures were found next to the albedo textures, or there is no Principled BSDF.':
        '没有可新连接的内容:纹理已连接、在反照率纹理旁未找到匹配的纹理,或没有原理化 BSDF。',
    'Collapsed {count} duplicate material slot(s) on {meshes} mesh(es).':
        '已在 {meshes} 个网格上合并 {count} 个重复的材质槽。',
    '... and {count} more.':
        '…另外还有 {count} 项。',
    'Image Texture node "{node}" has no image':
        '图像纹理节点“{node}”没有图像',
    'Created {count} vertex color layer(s) across {objects} object(s).':
        '已在 {objects} 个物体上创建 {count} 个顶点色层。',
    'Kept the albedo texture in {count} of them.':
        '其中 {count} 个保留了反照率纹理。',
    'Renamed {count} texture(s).':
        '已重命名 {count} 个纹理。',
    '... and {count} more line(s).':
        '…另外还有 {count} 行。',
    'Image "{image}" can\'t be found at: {path}':
        '找不到图像“{image}”,路径:{path}',
    'UV map "{name}" (node "{node}") doesn\'t exist on: {objects}':
        'UV 贴图“{name}”(节点“{node}”)在以下物体上不存在:{objects}',
    'Applied custom template "{material}" to {count} material(s).':
        '已将自定义模板“{material}”应用到 {count} 个材质。',
    'Saved Node:':
        '已保存的节点:',
    'Color attribute "{name}" (node "{node}") doesn\'t exist on: {objects}':
        '颜色属性“{name}”(节点“{node}”)在以下物体上不存在:{objects}',
    'Attribute "{name}" (node "{node}") doesn\'t exist on: {objects}':
        '属性“{name}”(节点“{node}”)在以下物体上不存在:{objects}',
}
