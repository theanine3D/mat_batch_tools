# Material Batch Tools
Addon for [Blender](https://www.blender.org/) (4.2 LTS to 5.x) that can perform batch modifications of many materials and nodes simultaneously, automating common repetitive tasks on models with many materials. The addon dramatically speeds up the process of preparing models for baking, especially when baking many textures into one - such as with megatextures, texture atlases, etc.

Finding this addon useful? Please consider starring it ⭐, [leaving a review](https://extensions.blender.org/add-ons/matbatchtools/reviews/new/) on the Blender repository, or [donating](https://ko-fi.com/theanine3d) 🙂<br>

## Features:
- **Node Unify** - Set a selected node as a template, and then apply its settings to all other nodes of the same type, in all materials, in all selected objects.
	- Optional filter allows you to restrict Node Unify's effect to only nodes that have a specific label set on them. 
- **Bake Target Node** - Copy / paste your own customized Image Texture node into all materials on all selected objects, for use with baking
	- The created Image Texture node is set as "active" automatically, making it ready as a target for baking
	- The node is always positioned automatically to the right of the Material Output node, for easy finding
	- Optional color setting allows you to add a color decoration to the node, making it easier to identify
- **Batch rename** of UV maps and vertex colors on all selected objects at once
- Automatically add and connect a **UV Map node** (with a specific UV Map set) to all Image Texture nodes, in all materials in all selected objects at once
	- The UV Map node is selectively added based on a user-specified image format (ie. PNG, HDR). This allows you to, for example, selectively add a "lightmap" UV Map node **only** to any HDR Image Texture nodes.
- Switch between **Opaque, Alpha Clip, and Alpha Blend**, in all materials on all selected objects, with an optional filter based on the shader (Principled BSDF or Transparent BSDF) present in the material. This feature toggles the "Render Method" setting between Dithered and Blended.
- **Material Templates** - Replace the entire node setups in all materials in all selected objects, with common node setups. For example, if you bake your scene's lighting into vertex colors, there is a material template that you can apply that automatically blends the baked vertex colors onto the albedo textures in all materials.
	- **Custom Template** - Turn any existing material into your own template. Pick "Custom Template" in the template list, set a material as the template, and its entire node graph (and render settings) is copied onto the other materials. Each material keeps its own diffuse/albedo texture: a texture connected to Base Color is used first, otherwise a texture connected to an Emission shader or the Principled BSDF's Emission slot is assumed to be the albedo. To choose the albedo slot yourself, give an Image Texture node in the template the label "Albedo".
- **Hook Up Texture Sets** - Finds the normal, roughness, metallic and ambient occlusion textures that belong to each material's albedo texture, going by filename (ie. `brick_n`, `brick_r`, `brick_m`, `brick_ao` next to `brick` or `brick_albedo`), and connects them to the Principled BSDF in all materials in all selected objects. Inputs that are already connected are left alone.
- **Material Audit** - Checks all materials in all selected objects for missing images, UV map or color attribute names that don't exist on the object, a missing Material Output, and empty material slots. Nothing is modified - the full report is written to a text named "Material Audit Report" in Blender's Text Editor. Found in the Material Specials menu - the small down arrow button underneath the "Remove Material Slot" (-) button, next to the material slot list.
- **Merge Duplicate Materials** - Finds materials in all selected objects that are identical in content (same settings, nodes, values, connections and texture pixels) and merges them into one. Names are ignored: "Brick" and "Brick.001" are only merged if they really are the same, while identical materials with unrelated names are merged too. Animated materials are never merged. Material slots that end up holding the same material are collapsed into one, with their faces moved over. Found in the Material Specials menu, underneath "Audit Materials".
- **Shader Switch** - instantly swap the Principled BSDF shader with the Emission shader, or vise versa, in all materials in all selected objects. Useful for instantly toggling fullbright on/off on a model. The first input/output connections for the original shader are preserved.
- **Isolate by Material Trait** - Separates faces that have assigned materials with certain traits, in all selected meshes, to a separate object automatically. Currently, three are supported - Emissive, Transparent, and Animated. An optional setting can automatically move geometry to a dedicated collection for easier finding.
- **Find/Copy/Paste Active Face Texture** - Allows you to quickly find, copy, and paste the diffuse texture of the currently active or last selected face. The Find operator loads the texture in the Image Editor. All 3 operators be found by search and assigned to your Quick Favorites for easy access, or accessed via Blender's Image Editor's "Image" menu
- **Copy Diffuse Texture to Material Name** - Finds the diffuse texture in all materials, in all selected objects, and if one is found, the diffuse texture's name is copied to its material's name. Can be accessed from the UV Editor's "Image" menu. If several materials share the same diffuse texture but differ in other ways, they are numbered (e.g. `texture`, `texture_2`, `texture_3`). Exact duplicates are replaced by the material that already has the name.
- **Rename All Textures by Hash** - Renames ALL textures in the Blender file by generating a unique MD5-based hash for each texture. Can be found in the "Image" menu of the UV Editor or Image Editor.


## Installation
Requires Blender 4.2 LTS or higher.

- The easiest way is to install the addon via Blender's official [online extension repository](https://extensions.blender.org/add-ons/matbatchtools/), which can also be accessed via Blender's Preferences.
- Alternatively, for the newest, bleeding edge version, press the big green Code button near the top of this page, and choose Download ZIP.
- If you want a more stable release, check the [Releases](https://github.com/theanine3D/mat-batch-tools/releases).
- After downloading either of the above, go into Blender's addon preferences (Edit → Preferences → Get Extensions)
- Click the dropdown arrow in the top right corner, choose "Install from Disk...", then browse to the ZIP file you downloaded and select it

## Languages
The interface, tooltips and messages are translated into German, French, Spanish, Portuguese (Brazil and Portugal), Russian, Japanese, Chinese (Simplified and Traditional), Hindi and Arabic. The add-on follows the language set in Blender's Preferences > Interface > Translation, including the separate Interface, Tooltips and Reports toggles there.

The translations live in the `translations` folder, one file per language. Arabic is edited in `ar_EG.py`; afterwards, run `make_arabic_display.py` (needs GNU FriBidi) to regenerate `ar_EG_display.py`, the pre-shaped version Blender can draw.

## Notes
- Every operator in this addon can be undone (Ctrl+Z). Keeping a backup copy of your blend file is still a good idea before large batch changes.
- Most operators in this addon affect *all* currently selected mesh objects, not just one object. Make sure you double check which objects you have selected before running any of them.

## Previews:
#### The interface - found in the Material Properties tab
![image](https://github.com/user-attachments/assets/6db25d56-e53d-4c76-aef4-9f5956741eaa)

#### Material Templates ####
![material templates](https://github.com/theanine3D/mat-batch-tools/assets/88953117/56ec9b27-e3c5-4f90-aa13-68e6ae8bcc0c)

#### Node Unify
![node unify](https://user-images.githubusercontent.com/88953117/209483715-d8592e98-56a3-4a8d-aa3f-aaf95896e1bb.gif)

#### Automatic creation, assignment, and linking of UV Map nodes for all Image Textures:
![uvmap](https://user-images.githubusercontent.com/88953117/209455488-7ef92550-09c1-439a-ae89-39ad8fc48348.gif)

#### Bake Target
![bake target](https://user-images.githubusercontent.com/88953117/209455528-a3690ce7-2004-47b0-acf5-56c7c9eac398.gif)

#### Shader Switch
![shader switch](https://user-images.githubusercontent.com/88953117/209982952-27bddc61-4a7b-4780-a849-b3f85af73a4e.gif)


### Gallery
The projects below were created using Material Batch Tools. They are great examples of what this addon makes possible.
- #### Destiny Islands - Garry's Mod map by Theanine3D
  - [![YouTube Video](https://github.com/user-attachments/assets/57a5d834-cf59-41b4-ba26-dbfc92e0772a)](https://www.youtube.com/watch?v=bWywVC6aR9M)


