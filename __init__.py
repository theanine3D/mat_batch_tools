import os
import re
import bpy
import bmesh
import hashlib
import numpy as np
from bpy.app.translations import pgettext_iface as iface_, pgettext_tip as tip_, pgettext_rpt as rpt_
from . import translations

bl_info = {
    "name": "Material Batch Tools",
    "description": "Batch tools for quickly modifying, copying, and pasting nodes on all materials in selected objects",
    "author": "Theanine3D",
    "blender": (4, 2, 0),
    "category": "Material",
    "location": "Properties -> Material Properties",
    "support": "COMMUNITY"
}

# PROPERTY DEFINITIONS
bake_node_preset = {
    "image": "",
    "interpolation": "Linear",
    "projection": "FLAT",
    "projection_blend": 0.0,
    "extension": "REPEAT"
}


class MatBatchProperties(bpy.types.PropertyGroup):
    BakeTargetNodeColorEnable: bpy.props.BoolProperty(
        name="Enable", description="Enable or disable the optional color decoration for the Bake Target Node", default=True)
    BakeTargetNodeColor: bpy.props.FloatVectorProperty(
        name="Color", subtype="COLOR", description="Color to use for the Bake Target Node. This is purely cosmetic - it just makes the node easier to find", default=(0.52, 0.145, 0.152), size=3, min=0, max=1)
    UVMapNodeTarget: bpy.props.StringProperty(
        name="UV Map", description="Name of the UV map to set in the UV Map node", default="UVMap", maxlen=64)
    UVMapNodeExtensionFilter: bpy.props.StringProperty(
        name="Filter", description="Only the Image Texture nodes that are set to this file format will be modified", default="PNG", maxlen=20)
    UVSlotIndex: bpy.props.EnumProperty(
        name="UV Slot", description="The UV Slot that will be modified by the buttons below", items=[("1", 'UV Slot 1', 'The first UV slot in the object mesh(es)', 1), ("2", 'UV Slot 2', 'The second UV slot in the object mesh(es)', 2)], default=1)
    VCName: bpy.props.StringProperty(
        name="Name", description="Name to set in the selected Vertex Color slot", default="Col", maxlen=64)
    VCIndex: bpy.props.IntProperty(
        name="Slot", translation_context=translations.ADDON_CONTEXT, description="The Vertex Color slot (color attribute layer) that will be modified by the buttons below. Slot 1 is the first layer in the mesh", default=1, min=1, max=8)
    VCConvertDomain: bpy.props.EnumProperty(
        name="Domain", description="The domain that the 'Convert Vertex Color Slot' button will convert the selected slot to", items=[("POINT", 'Vertex', 'One color per vertex', 0), ("CORNER", 'Face Corner', 'One color per face corner, allowing hard color splits between faces', 1)], default="CORNER")
    VCConvertDataType: bpy.props.EnumProperty(
        name="Data Type", description="The data type that the 'Convert Vertex Color Slot' button will convert the selected slot to", items=[("FLOAT_COLOR", 'Color', '32-bit floating point color per channel - recommended for baked HDR light', 0), ("BYTE_COLOR", 'Byte Color', '8-bit integer color per channel - the most common format for game engines', 1)], default="BYTE_COLOR")
    AlphaBlendMode: bpy.props.EnumProperty(
        name="Blend Mode", description="The blend mode to set in the material(s). Alpha Blend uses the 'Blended' Render Method. Opaque and Alpha Clip use 'Dithered'", items=[("OPAQUE", 'Opaque', "No transparency. Any Principled BSDF 'Alpha' input connection will be removed (value reset to 1.0), and any Mix Shader + Transparent BSDF setup will be collapsed into a direct shader connection", 0), ("CLIP", 'Alpha Clip', 'Pixels will be either 100 percent transparent or 100 percent opaque', 1), ("BLEND", 'Alpha Blend', 'Pixels will be anywhere between 0 to 100 percent transparent', 2)], default=0)
    AlphaBlendFilter: bpy.props.EnumProperty(
        name="Filter", description="Only materials that satisfy this filter will be modified", items=[("NOFILTER", 'None', 'No filter. All materials will be modified', 0), ("PRINCIPLEDNODE", 'Principled BSDF Alpha', 'There must be a Principled node in the material, and its "Alpha" input is either connected to another node or is less than 1.000', 1), ("TRANSPARENTNODE", 'Transparent BSDF', 'There must be at least one Transparent BSDF in the material', 2)], default=0)
    AlphaThreshold: bpy.props.FloatProperty(
        name="Clip Threshold", subtype="FACTOR", description="This setting is used only by Alpha Clip", default=0.5, min=0.0, max=1.0)
    SavedNodeName: bpy.props.StringProperty(
        name="Copied Node", description="The name of the node from which settings were copied", default="", maxlen=200)
    SavedNodeType: bpy.props.StringProperty(
        name="Copied Node Type", description="The type of the node from which settings were copied", default="", maxlen=200)
    SavedNodeMaterial: bpy.props.StringProperty(
        name="Copied Node Material", description="The name of the material containing the node from which settings were copied", default="", maxlen=200)
    UnifyFilterLabel: bpy.props.StringProperty(
        name="Label Filter", description="If specified, the Unify button will only affect any nodes that have this custom label. Case sensitive! Leave blank if you want to alter ALL nodes of the same type as the template node", default="", maxlen=100)
    SwitchShaderTarget: bpy.props.EnumProperty(
        name="Shader", description="The shader to switch in all materials in all selected objects to. For example, if you select Principled, any Emission nodes will be switched to Principled", items=[("EMISSION", 'Emission', 'Fullbright / shadeless shader - not affected by scene lighting', 0), ("BSDF_PRINCIPLED", 'Principled BSDF', 'Standard shader in Blender, affected by scene lighting', 1)], default=0)
    CopiedTexture: bpy.props.StringProperty(
        name="Copied Texture Name", description="The name of the active image texture copied from a selected face", default="", maxlen=200)
    Template: bpy.props.EnumProperty(
        name="Template", description="The node graph template to apply to all materials in all selected objects", items=[("ECT", 'Emissive + Color + Texture', 'Blends vertex color onto texture, if one exists', 0),
                                                                                                                         ("EC", 'Emissive + Color', 'Ignores image textures completely', 1),
                                                                                                                         ("ACCT", 'Alpha Clip + Color + Texture', 'Transparency via alpha clip, and emission', 2),
                                                                                                                         ("ACT", 'Additive + Color + Texture', 'Combines transparency and emission for an additive effect', 3),
                                                                                                                         ("AC", 'Additive + Color', 'Combines transparency and emission for an additive effect', 4),
                                                                                                                         ("PT", 'Principled + Texture', 'Principled shading, with texture', 5),
                                                                                                                         ("PC", 'Principled + Color', 'Principled shading, with vertex color', 6),
                                                                                                                         ("HDRT", 'HDR Lightmap', "Emissive but with an HDR lightmap applied for baked lighting. Your HDR's UV map must be named 'lightmap', and your HDR's filename must contain either 'light_', '.hdr' or '.exr' to be detected automatically", 7),
                                                                                                                         ("HDRTA", "HDR Lightmap with Alpha", "Same as the HDR Lightmap template, but with transparency, using the diffuse/albedo texture's alpha channel", 8),
                                                                                                                         ("PP", 'Mirror UV', "Mirroring / ping pong effect applied to any UV Maps, on both X and Y axis", 9),
                                                                                                                         ("NO_PP", 'Unmirror UV', "Removes the mirror / ping pong effect from any UV Maps, on both X and Y axis", 10),
                                                                                                                         ("CUSTOM", 'Custom Template', "Copies the node graph of the material chosen below onto the other materials, while keeping each material's own diffuse/albedo texture", 11),
                                                                                                                         ], default=0)
    CustomTemplateMaterial: bpy.props.PointerProperty(
        type=bpy.types.Material, name="Custom Template", description="The material whose node graph is used by the 'Custom Template' option. The diffuse/albedo texture slot is detected automatically, or you can mark it yourself by giving an Image Texture node the label 'Albedo'. Later changes to this material are picked up the next time the template is applied")
    SkipTexture: bpy.props.StringProperty(
        name="Skip Texture", description="Any texture containing this string in its filename will NOT be assigned in any image texture when applying a material template (optional - leave blank if unneeded)", default="", maxlen=200)
    BackfaceCamera: bpy.props.BoolProperty(
        name="Camera", description="Affects whether backface culling is enabled for the active camera", default=True)
    BackfaceShadow: bpy.props.BoolProperty(
        name="Shadow", description="Affects whether backface culling is enabled for shadows", default=True)
    BackfaceLightProbe: bpy.props.BoolProperty(
        name="Light Probe Volume", description="Affects whether backface culling is enabled for light probe volume capture", default=True)
    IsolateCollection: bpy.props.BoolProperty(
        name="Isolate to Collection", description="If enabled, any isolated meshes are moved to a separate collection for easier finding", default=True)
    IsolateTrait: bpy.props.EnumProperty(
        name="Trait", description="The trait to look for in materials, in order to isolate their assigned faces into a separate object", items=[("transparent", 'Transparent', "Material uses alpha transparency, via Transparent BSDF or Principled BSDF's alpha slot.", 0),
                                                                                                                         ("emissive", 'Emissive', "Material uses Emission shader or Principled BSDF's Emission slot", 1),
                                                                                                                         ("animated", 'Animated', "Material uses an Image Sequence node, or contains animation data from keyframes and/or drivers", 2),
                                                                                                                         ], default=0)


# FUNCTION DEFINITIONS

NO_MATERIALS_MSG = "There are no valid materials in the selected objects"


def tr(message, **values):
    '''Translates a message shown to the user (report, pop-up or error) into the user's language, then fills in its
    {placeholders}. Every literal message passed to tr() must have an entry in translations.py'''
    translated = rpt_(message)
    return translated.format(**values) if values else translated


def display_msg_box(message="", title="Info", icon='INFO'):
    ''' Open a pop-up message box to notify the user of something. The message must already be translated,
    the title is translated here. Example:
    display_msg_box(tr("This is a message"), "Info", "ERROR") '''

    def draw(self, context):
        lines = message.split("\n")
        for line in lines:
            self.layout.label(text=line, translate=False)
            print(line)

    # The add-on's own context, so Blender's translation of a common word like "Info" (e.g. "Info window") isn't used
    bpy.context.window_manager.popup_menu(draw, title=iface_(title, translations.ADDON_CONTEXT), icon=icon)


def get_props(context):
    return context.scene.MatBatchProperties


def get_selected_meshes(context):
    return [obj for obj in context.selected_objects if obj.type == "MESH"]


def ensure_node_tree(material):
    '''Makes sure the material has a node tree. Blender 5.0+ materials always use nodes, so this only matters in older versions'''
    if bpy.app.version < (5, 0, 0) and not material.use_nodes:
        material.use_nodes = True
    return material.node_tree is not None


def get_selected_materials(context, require_nodes=True, create_node_trees=False):
    '''Returns every unique, editable material assigned to the selected mesh objects, as a list of material datablocks.
    Materials linked from another .blend file are skipped, because changes to them can't be saved'''
    materials = []
    seen = set()

    for obj in get_selected_meshes(context):
        for slot in obj.material_slots:
            material = slot.material
            # slot.material can be None if the slot is empty
            if material is None or material in seen:
                continue
            seen.add(material)
            if material.library is not None:
                continue
            if create_node_trees:
                ensure_node_tree(material)
            if require_nodes and material.node_tree is None:
                continue
            materials.append(material)

    return materials


def get_output_node(material):
    '''Returns the active Material Output node. Falls back to the first Material Output node found, or None'''
    first_output = None
    for node in material.node_tree.nodes:
        if node.type == 'OUTPUT_MATERIAL':
            if node.is_active_output:
                return node
            if first_output is None:
                first_output = node
    return first_output


def get_connected_nodes(material):
    '''Returns the names of all nodes that are connected (directly or indirectly) to the final Material Output.
    Each node is visited only once, so this stays fast on large or heavily branching graphs. Call it once per
    material and reuse the result, rather than checking nodes one at a time'''
    connected = set()
    output_node = get_output_node(material)
    if output_node is None:
        return connected

    connected.add(output_node.name)
    stack = [output_node]
    while stack:
        current_node = stack.pop()
        for input_socket in current_node.inputs:
            for link in input_socket.links:
                source_node = link.from_node
                if source_node.name not in connected:
                    connected.add(source_node.name)
                    stack.append(source_node)

    return connected


def find_upstream_link(start_node, end_node_type):
    '''Searches upstream through a node's input links, breadth-first, for the closest node of the specified type.
    Returns the link that leads out of that node, or None if no such node is found.'''
    visited = set()
    queue = [start_node]

    while queue:
        current_node = queue.pop(0)
        for node_input in current_node.inputs:
            for link in node_input.links:
                upstream_node = link.from_node
                if upstream_node.type == end_node_type:
                    return link
                if upstream_node.name not in visited:
                    visited.add(upstream_node.name)
                    queue.append(upstream_node)

    return None


def find_upstream_image_node(start_socket, require_image=True):
    '''Searches upstream from a single input socket, breadth-first, for the closest Image Texture node that has an image loaded
    (or any Image Texture node, if require_image is False). Only color (RGBA) connections are followed, so textures that only
    feed factors, masks, vectors or normals (e.g. a normal map through a Normal Map node) are never returned'''
    visited = set()
    queue = [start_socket]

    while queue:
        socket = queue.pop(0)
        for link in socket.links:
            if not link.is_valid or link.is_muted or link.from_socket.type != 'RGBA':
                continue
            upstream_node = link.from_node
            if upstream_node.type == 'TEX_IMAGE' and (upstream_node.image or not require_image):
                return upstream_node
            if upstream_node.name not in visited:
                visited.add(upstream_node.name)
                # Keep following the color inputs of this node (e.g. a Mix node's A and B, or a Hue/Saturation's Color)
                queue.extend(node_input for node_input in upstream_node.inputs if node_input.type == 'RGBA')

    return None


def find_diffuse_node(material, require_image=True, fallback=True):
    '''Finds the Image Texture node that holds the diffuse/albedo texture of a material. Nodes without an image loaded
    are ignored, unless require_image is False. Only shaders connected to the Material Output are checked. Search order:
    1. A texture connected (directly or indirectly) to a Principled BSDF's Base Color input
    2. A texture connected to a Principled BSDF's Emission Color input, or an Emission shader's Color input
       (unlit, glowing or additive materials)
    3. A texture connected to any other shader's Color input (such as a Diffuse BSDF)
    4. If fallback is True: the first Image Texture node in the material'''
    if material.node_tree is None:
        return None

    # Collect every shader node connected to the Material Output, closest first
    shader_nodes = []
    output_node = get_output_node(material)
    if output_node is not None:
        visited = set()
        queue = [output_node]
        while queue:
            current_node = queue.pop(0)
            for input_socket in current_node.inputs:
                for link in input_socket.links:
                    upstream_node = link.from_node
                    if upstream_node.name in visited:
                        continue
                    visited.add(upstream_node.name)
                    queue.append(upstream_node)
                    if len(upstream_node.outputs) > 0 and upstream_node.outputs[0].type == 'SHADER':
                        shader_nodes.append(upstream_node)

    search_tiers = (
        lambda node: "Base Color" if node.type == 'BSDF_PRINCIPLED' else None,
        lambda node: {'BSDF_PRINCIPLED': "Emission Color", 'EMISSION': "Color"}.get(node.type),
        lambda node: None if node.type in {'BSDF_PRINCIPLED', 'EMISSION', 'BSDF_TRANSPARENT'} else "Color",
    )
    for get_input_name in search_tiers:
        for shader_node in shader_nodes:
            input_name = get_input_name(shader_node)
            if input_name is not None and input_name in shader_node.inputs:
                found_node = find_upstream_image_node(shader_node.inputs[input_name], require_image)
                if found_node is not None:
                    return found_node

    if fallback:
        for node in material.node_tree.nodes:
            if node.type == 'TEX_IMAGE' and (node.image or not require_image):
                return node
    return None


def get_active_face_material(obj):
    '''Returns the material assigned to the active face if the object is in Edit mode. Otherwise returns the active material'''
    if obj.type == "MESH" and obj.mode == 'EDIT':
        bm = bmesh.from_edit_mesh(obj.data)
        face = bm.faces.active
        if face is not None and face.material_index < len(obj.material_slots):
            face_material = obj.material_slots[face.material_index].material
            if face_material is not None:
                return face_material
    return obj.active_material


def is_lightmap_image(image):
    '''Checks if an image looks like an HDR lightmap, judging by its name or file format'''
    return ('light_' in image.name_full or '_light' in image.name_full or 'lightmap' in image.name_full
            or 'OPEN_EXR' in image.file_format or 'HDR' in image.file_format)


def update_alpha_settings(material, alpha_mode, alpha_threshold):
    '''Applies a blend mode (OPAQUE, CLIP or BLEND) to a material. Since Blender 4.2 there is no material-level
    alpha clip setting, so Alpha Clip is done with a Math "Greater Than" node instead'''
    node_tree = material.node_tree
    nodes = node_tree.nodes
    links = node_tree.links

    if alpha_mode != "CLIP":
        # Remove the Math "Greater Than" node if one exists, bridging its
        # source (e.g. an Image Texture's Alpha output) directly to its
        # destination(s) (e.g. a Mix Shader's Factor) so the alpha
        # connection is preserved
        for node in nodes:
            if node.type == 'MATH' and node.operation == "GREATER_THAN":
                from_socket = None
                if node.inputs[0].links:
                    from_socket = node.inputs[0].links[0].from_socket
                if from_socket is not None:
                    for link in list(node.outputs[0].links):
                        links.new(from_socket, link.to_socket)
                nodes.remove(node)
                break

        material.surface_render_method = 'BLENDED' if alpha_mode == "BLEND" else 'DITHERED'
        return

    # Alpha Clip - search for existing nodes first
    greaterthan_node = None
    principled_node = None
    mix_shader_node = None
    for node in nodes:
        if node.type == 'MATH' and node.operation == "GREATER_THAN":
            greaterthan_node = node
        elif node.type == 'MIX_SHADER':
            mix_shader_node = node
        elif node.type == "BSDF_PRINCIPLED":
            principled_node = node
    img_tex_node = find_diffuse_node(material)

    if img_tex_node is not None and (principled_node is not None or mix_shader_node is not None):
        if greaterthan_node is None:
            greaterthan_node = nodes.new(type='ShaderNodeMath')
            greaterthan_node.operation = "GREATER_THAN"
        greaterthan_node.location = (img_tex_node.location.x + 100, img_tex_node.location.y - 286)
        links.new(img_tex_node.outputs[1], greaterthan_node.inputs[0])
        if principled_node is not None:
            links.new(greaterthan_node.outputs[0], principled_node.inputs["Alpha"])
        elif mix_shader_node is not None:
            links.new(greaterthan_node.outputs[0], mix_shader_node.inputs[0])

    if greaterthan_node is not None:
        greaterthan_node.inputs[1].default_value = alpha_threshold

    material.surface_render_method = 'DITHERED'


def find_faces_with_material(mesh_obj, material):
    '''Returns the indices of all faces in the mesh that have the given material assigned'''
    slot_indices = [index for index, slot in enumerate(mesh_obj.material_slots) if slot.material == material]
    if len(slot_indices) == 0:
        return []

    material_indices = np.empty(len(mesh_obj.data.polygons), dtype=np.int32)
    mesh_obj.data.polygons.foreach_get("material_index", material_indices)
    return np.flatnonzero(np.isin(material_indices, slot_indices)).tolist()


def separate_faces(context, mesh_obj, face_indices):
    '''Separates the given faces of a mesh object into a new object, and returns the new object'''
    # Only this object may be selected, otherwise other objects would be pulled into Edit mode too
    bpy.ops.object.select_all(action='DESELECT')
    mesh_obj.select_set(True)
    context.view_layer.objects.active = mesh_obj

    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.reveal()
    bpy.ops.mesh.select_all(action='DESELECT')
    bpy.ops.mesh.select_mode(use_extend=False, use_expand=False, type='FACE')
    bpy.ops.object.mode_set(mode='OBJECT')

    select_mask = np.zeros(len(mesh_obj.data.polygons), dtype=bool)
    select_mask[[i for i in face_indices if i < len(mesh_obj.data.polygons)]] = True
    mesh_obj.data.polygons.foreach_set("select", select_mask)

    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.separate(type='SELECTED')
    bpy.ops.object.mode_set(mode='OBJECT')

    new_objs = [obj for obj in context.selected_objects if obj != mesh_obj]

    # Remove the material slots that each half no longer uses
    for obj in [mesh_obj] + new_objs:
        if len(obj.material_slots) == 0:
            continue
        try:
            with context.temp_override(object=obj, active_object=obj, selected_objects=[obj]):
                bpy.ops.object.material_slot_remove_unused()
        except RuntimeError:
            # Unused slots are harmless, so a failed cleanup shouldn't stop the separation
            pass

    mesh_obj.select_set(False)
    if len(new_objs) == 0:
        return None
    context.view_layer.objects.active = new_objs[0]
    return new_objs[0]


# Properties that are never copied from one node to another by copy_node_settings()
NODE_PROPS_DO_NOT_COPY = {'rna_type', 'type', 'location', 'location_absolute', 'width', 'height', 'dimensions', 'name', 'label', 'inputs', 'outputs', 'internal_links', 'parent', 'use_custom_color', 'color', 'select', 'show_options',
                          'show_preview', 'hide', 'mute', 'show_texture', 'bl_idname', 'bl_label', 'bl_description', 'bl_icon', 'bl_static_type', 'bl_width_default', 'bl_width_min', 'bl_width_max', 'bl_height_default', 'bl_height_min', 'bl_height_max', 'image'}


def copy_node_settings(template_node, node):
    '''Copies the input values and settings of the template node into another node of the same type'''

    # Copy and paste inputs from template node. Sockets are matched by position, whether or not they hold a value
    for template_input, node_input in zip(template_node.inputs, node.inputs):
        if hasattr(node_input, "default_value") and hasattr(template_input, "default_value"):
            try:
                node_input.default_value = template_input.default_value
            except (TypeError, ValueError, AttributeError):
                pass

    # Copy and paste properties from template node, but exclude the properties contained in the "do not copy" list
    for prop in template_node.bl_rna.properties.keys():
        if prop in NODE_PROPS_DO_NOT_COPY or node.is_property_readonly(prop):
            continue
        try:
            setattr(node, prop, getattr(template_node, prop))
        except (TypeError, ValueError, AttributeError):
            pass

    copy_node_special_data(template_node, node)


def copy_node_special_data(template_node, node):
    '''Copies the node data that plain property copying can't reach: curve points and color ramp stops'''

    # Special operations for curve nodes - copying template curve data over
    if 'CURVE' in template_node.type and 'CURVE' in node.type:
        for template_curve, curve in zip(template_node.mapping.curves, node.mapping.curves):
            # Match the point count first. A curve always keeps at least 2 points
            while len(curve.points) > max(2, len(template_curve.points)):
                curve.points.remove(curve.points[len(curve.points) - 1])
            while len(curve.points) < len(template_curve.points):
                curve.points.new(1, 1)

            for template_point, point in zip(template_curve.points, curve.points):
                point.location = template_point.location
                point.handle_type = template_point.handle_type

        node.mapping.use_clip = template_node.mapping.use_clip
        node.mapping.clip_min_x = template_node.mapping.clip_min_x
        node.mapping.clip_min_y = template_node.mapping.clip_min_y
        node.mapping.clip_max_x = template_node.mapping.clip_max_x
        node.mapping.clip_max_y = template_node.mapping.clip_max_y
        node.mapping.update()

    # Special operations for color ramp nodes - copying template gradient data over
    if 'VALTORGB' in template_node.type and 'VALTORGB' in node.type:
        template_stops = template_node.color_ramp.elements
        stops = node.color_ramp.elements

        # Match the stop count first. A color ramp always keeps at least 1 stop
        while len(stops) > max(1, len(template_stops)):
            stops.remove(stops[len(stops) - 1])
        while len(stops) < len(template_stops):
            stops.new(1.0)

        for template_stop, stop in zip(template_stops, stops):
            stop.position = template_stop.position
            stop.color = template_stop.color

        node.color_ramp.color_mode = template_node.color_ramp.color_mode
        node.color_ramp.hue_interpolation = template_node.color_ramp.hue_interpolation
        node.color_ramp.interpolation = template_node.color_ramp.interpolation
        stops.update()


# MATERIAL TEMPLATES

# Each shading template is described by a handful of options, and built by apply_shading_template()
#   shader          - 'EMISSION' or 'PRINCIPLED'
#   texture         - keep the material's albedo texture, if one exists
#   vertex_color    - add a Color Attribute node (multiplied onto the texture, if there is one)
#   lightmap        - add an HDR lightmap texture (multiplied onto the texture, if there is one)
#   additive        - add a Transparent BSDF to the shader, for an additive effect
#   alpha           - 'CLIP' or 'BLEND': mix with a Transparent BSDF, using the albedo texture's alpha channel
#   keep_alpha      - if the albedo texture was used for transparency before, connect it to the shader's Alpha again
#   skip_texture    - whether the user's "Skip Texture" setting applies to this template
#   render_method   - the material's Render Method
_TEMPLATE_DEFAULTS = {"shader": 'EMISSION', "texture": False, "vertex_color": False, "lightmap": False, "additive": False,
                      "alpha": None, "keep_alpha": False, "skip_texture": True, "render_method": 'DITHERED'}

SHADING_TEMPLATES = {
    "ECT": dict(_TEMPLATE_DEFAULTS, texture=True, vertex_color=True),
    "EC": dict(_TEMPLATE_DEFAULTS, vertex_color=True),
    "ACCT": dict(_TEMPLATE_DEFAULTS, texture=True, vertex_color=True, alpha='CLIP'),
    "ACT": dict(_TEMPLATE_DEFAULTS, texture=True, vertex_color=True, additive=True, render_method='BLENDED'),
    "AC": dict(_TEMPLATE_DEFAULTS, vertex_color=True, additive=True, render_method='BLENDED'),
    "PT": dict(_TEMPLATE_DEFAULTS, shader='PRINCIPLED', texture=True, keep_alpha=True, skip_texture=False),
    "PC": dict(_TEMPLATE_DEFAULTS, shader='PRINCIPLED', vertex_color=True),
    "HDRT": dict(_TEMPLATE_DEFAULTS, texture=True, lightmap=True, render_method='BLENDED'),
    "HDRTA": dict(_TEMPLATE_DEFAULTS, texture=True, lightmap=True, alpha='BLEND', render_method='BLENDED'),
}


def find_alpha_output_index(image_node):
    '''Checks if an Image Texture node was being used for transparency. Returns the index of the output socket
    used for it (0 = Color, 1 = Alpha), or None if the texture wasn't used for transparency'''
    for output_index in (1, 0):
        for link in image_node.outputs[output_index].links:
            to_node = link.to_node
            if (to_node.type == "BSDF_PRINCIPLED" and link.to_socket.identifier == "Alpha") or (to_node.type == "MIX_SHADER" and link.to_socket.identifier == "Fac") or (to_node.type == "MATH" and to_node.operation == "GREATER_THAN"):
                return output_index
    return None


def apply_shading_template(material, obj, template, skip_texture):
    '''Replaces the material's node graph with one of the built-in shading templates, while attempting to retain
    the original base color and albedo texture. UV map and vertex color names are read from the given object'''
    spec = SHADING_TEMPLATES[template]
    nodes = material.node_tree.nodes
    links = material.node_tree.links
    connected = get_connected_nodes(material)

    # Store the color of the existing Principled BSDF or Emission node (if any)
    stored_color = None
    for node in nodes:
        if node.type in {'BSDF_PRINCIPLED', 'EMISSION'} and node.name in connected:
            stored_color = tuple(node.inputs[0].default_value)
            break

    # Store the image of the existing albedo and HDR lightmap texture nodes (if any)
    albedo_image = None
    lightmap_image = None
    alpha_output_index = None

    if spec["texture"]:
        if spec["lightmap"]:
            # The detected albedo texture node is tried first, then every other node, with an
            # extra check to make sure we're not using the HDR texture as the albedo
            for node in [find_diffuse_node(material)] + list(nodes):
                if node is not None and node.type == 'TEX_IMAGE' and node.image and node.name in connected and not is_lightmap_image(node.image):
                    albedo_image = node.image
                    break

            # Find the HDR texture in the material, if one was already present
            for node in nodes:
                if node.type == 'TEX_IMAGE' and node.image and is_lightmap_image(node.image):
                    lightmap_image = node.image
                    break
        else:
            albedo_node = find_diffuse_node(material)
            if albedo_node is not None:
                albedo_image = albedo_node.image
                # Check if the found texture was being used for transparency previously
                if spec["keep_alpha"]:
                    alpha_output_index = find_alpha_output_index(albedo_node)

    # Clear existing nodes, and check if the designated "skipped texture" was stored
    nodes.clear()
    if albedo_image is not None and spec["skip_texture"] and skip_texture != "" and skip_texture in albedo_image.filepath:
        albedo_image = None

    material.surface_render_method = spec["render_method"]

    # Shader
    is_principled = spec["shader"] == 'PRINCIPLED'
    shader_node = nodes.new(type='ShaderNodeBsdfPrincipled' if is_principled else 'ShaderNodeEmission')
    shader_node.location = (0, 100)
    if stored_color is not None:
        # Copy the original base color over
        shader_node.inputs[0].default_value = stored_color

    # Albedo texture, with the object's first UV map
    image_node = None
    uv_map_node = None
    texture_socket = None
    if albedo_image is not None:
        uv_map_node = nodes.new(type='ShaderNodeUVMap')
        uv_map_node.location = (-700, 0)
        if len(obj.data.uv_layers) > 0:
            uv_map_node.uv_map = obj.data.uv_layers[0].name
        image_node = nodes.new(type='ShaderNodeTexImage')
        image_node.location = (-500, 0)
        image_node.image = albedo_image
        links.new(uv_map_node.outputs[0], image_node.inputs[0])
        texture_socket = image_node.outputs[0]

    # Second color source: vertex color or HDR lightmap
    second_socket = None
    if spec["vertex_color"]:
        color_attr_node = nodes.new(type='ShaderNodeVertexColor')
        color_attr_node.location = (-400, 150) if image_node is not None else (-200, 100)
        if len(obj.data.color_attributes) > 0:
            color_attr_node.layer_name = obj.data.color_attributes[0].name
        second_socket = color_attr_node.outputs[0]

    elif spec["lightmap"]:
        hdr_tex_node = nodes.new(type='ShaderNodeTexImage')
        hdr_tex_node.location = (-500, 350)
        hdr_tex_node.label = "HDR Lightmap"
        uv_hdr_map_node = nodes.new(type='ShaderNodeUVMap')
        uv_hdr_map_node.location = (-700, 350)
        uv_hdr_map_node.label = "HDR UV"
        uv_hdr_map_node.uv_map = "lightmap"
        links.new(uv_hdr_map_node.outputs[0], hdr_tex_node.inputs[0])

        # Look for an HDR texture already stored in this Blender file, if one wasn't found earlier
        if lightmap_image is not None:
            hdr_tex_node.image = lightmap_image
        else:
            for searched_img in bpy.data.images:
                if 'OPEN_EXR' in searched_img.file_format or 'HDR' in searched_img.file_format or 'lightmap' in searched_img.name_full:
                    hdr_tex_node.image = searched_img

        if image_node is not None:
            image_node.label = "Albedo"
            uv_map_node.label = "Albedo UV"
        second_socket = hdr_tex_node.outputs[0]

    # Multiply the two color sources together if both exist, then connect the result to the shader
    color_socket = texture_socket if texture_socket is not None else second_socket
    if texture_socket is not None and second_socket is not None:
        mix_color_node = nodes.new(type='ShaderNodeMix')
        mix_color_node.location = (-200, 100)
        mix_color_node.data_type = 'RGBA'
        mix_color_node.blend_type = 'MULTIPLY'
        mix_color_node.inputs[0].default_value = 1.0  # Set the factor to 1.0
        if spec["lightmap"]:
            # HDR values go above 1.0, so they must not be clamped
            mix_color_node.clamp_factor = False
            mix_color_node.clamp_result = False
            links.new(texture_socket, mix_color_node.inputs[6])
            links.new(second_socket, mix_color_node.inputs[7])
        else:
            links.new(second_socket, mix_color_node.inputs[6])
            links.new(texture_socket, mix_color_node.inputs[7])
        color_socket = mix_color_node.outputs[2]

    if color_socket is not None:
        links.new(color_socket, shader_node.inputs[0])

    # Reconnect the albedo texture to the Principled BSDF's alpha, with a Math node for alpha clipping
    if alpha_output_index is not None and image_node is not None and is_principled:
        greaterthan_node = nodes.new(type='ShaderNodeMath')
        greaterthan_node.operation = 'GREATER_THAN'
        greaterthan_node.location = (-200, -150)
        links.new(image_node.outputs[alpha_output_index], greaterthan_node.inputs[0])
        links.new(greaterthan_node.outputs[0], shader_node.inputs["Alpha"])

    # Surface: the shader on its own, or combined with a Transparent BSDF
    surface_socket = shader_node.outputs[0]
    next_x = 300 if is_principled else 200

    if spec["additive"] or spec["alpha"] is not None:
        transparent_node = nodes.new(type='ShaderNodeBsdfTransparent')
        transparent_node.location = (0, -100)

        if spec["additive"]:
            combine_node = nodes.new(type='ShaderNodeAddShader')
            links.new(shader_node.outputs[0], combine_node.inputs[0])
            links.new(transparent_node.outputs[0], combine_node.inputs[1])
        else:
            combine_node = nodes.new(type='ShaderNodeMixShader')
            links.new(transparent_node.outputs[0], combine_node.inputs[1])
            links.new(shader_node.outputs[0], combine_node.inputs[2])

            if image_node is None:
                # No texture to read alpha from, so the material stays fully visible
                combine_node.inputs[0].default_value = 1.0
            elif spec["alpha"] == 'CLIP':
                # Blender 4.2 got rid of the alpha clip setting, so we use the Math node instead
                greaterthan_node = nodes.new(type='ShaderNodeMath')
                greaterthan_node.operation = 'GREATER_THAN'
                greaterthan_node.location = (-200, -140)
                links.new(image_node.outputs[1], greaterthan_node.inputs[0])
                links.new(greaterthan_node.outputs[0], combine_node.inputs[0])
            else:
                links.new(image_node.outputs[1], combine_node.inputs[0])

        combine_node.location = (next_x, 100)
        surface_socket = combine_node.outputs[0]
        next_x += 200

    material_output_node = nodes.new(type='ShaderNodeOutputMaterial')
    material_output_node.location = (next_x, 100)
    links.new(surface_socket, material_output_node.inputs[0])


def apply_mirror_uv(material):
    '''Adds a mirroring / ping pong effect after every UV Map node in the material, on both X and Y axis'''
    node_tree = material.node_tree

    uv_map_nodes = [node for node in node_tree.nodes if node.type == 'UVMAP']

    for uv_map_node in uv_map_nodes:
        connections = [link.to_socket for link in uv_map_node.outputs[0].links]

        # Skip UV Map nodes that are already mirrored, so the effect doesn't stack
        if any(socket.node.label == "Ping Pong Separate" for socket in connections):
            continue

        # Create a Separate XYZ node
        separate_xyz_node = node_tree.nodes.new(type='ShaderNodeSeparateXYZ')
        separate_xyz_node.label = "Ping Pong Separate"
        separate_xyz_node.location = uv_map_node.location.x, uv_map_node.location.y + 200
        node_tree.links.new(uv_map_node.outputs[0], separate_xyz_node.inputs[0])

        # Create the first Math node
        math_node_1 = node_tree.nodes.new(type='ShaderNodeMath')
        math_node_1.operation = 'PINGPONG'
        math_node_1.label = "Ping Pong X"
        math_node_1.inputs[1].default_value = 1.0
        math_node_1.location = separate_xyz_node.location.x + 200, separate_xyz_node.location.y
        node_tree.links.new(separate_xyz_node.outputs[0], math_node_1.inputs[0])

        # Create the second Math node
        math_node_2 = node_tree.nodes.new(type='ShaderNodeMath')
        math_node_2.operation = 'PINGPONG'
        math_node_2.label = "Ping Pong Y"
        math_node_2.inputs[1].default_value = 1.0
        math_node_2.location = separate_xyz_node.location.x + 200, separate_xyz_node.location.y - 100
        node_tree.links.new(separate_xyz_node.outputs[1], math_node_2.inputs[0])

        # Create the Combine XYZ node
        combine_xyz_node = node_tree.nodes.new(type='ShaderNodeCombineXYZ')
        combine_xyz_node.location = math_node_1.location.x + 200, (math_node_1.location.y + math_node_2.location.y) / 2
        combine_xyz_node.label = "Ping Pong Combine"
        combine_xyz_node.inputs[2].default_value = 0.0
        node_tree.links.new(math_node_1.outputs['Value'], combine_xyz_node.inputs[0])
        node_tree.links.new(math_node_2.outputs['Value'], combine_xyz_node.inputs[1])

        # Reconnect the original connections to the Combine XYZ node
        for socket in connections:
            node_tree.links.new(combine_xyz_node.outputs['Vector'], socket)


def remove_mirror_uv(material):
    '''Removes the mirror / ping pong effect created by apply_mirror_uv()'''
    node_tree = material.node_tree

    pp_separate_nodes = [node for node in node_tree.nodes if node.label == 'Ping Pong Separate']

    for pp_separate_node in pp_separate_nodes:
        # Gather the ping pong chain defensively - parts of it may have been deleted or rewired by the user
        in_socket = pp_separate_node.inputs[0].links[0].from_socket if pp_separate_node.inputs[0].links else None
        pp_math_nodes = {link.to_node.name: link.to_node for output in list(pp_separate_node.outputs)[:2] for link in output.links if link.to_node.label in {"Ping Pong X", "Ping Pong Y"}}
        pp_combine_nodes = {link.to_node.name: link.to_node for math_node in pp_math_nodes.values() for link in math_node.outputs[0].links if link.to_node.label == "Ping Pong Combine"}
        out_sockets = [link.to_socket for combine_node in pp_combine_nodes.values() for link in combine_node.outputs[0].links]

        # Reconnect the original connections
        if in_socket is not None:
            for out_socket in out_sockets:
                node_tree.links.new(in_socket, out_socket)

        # Remove Ping Pong nodes
        for pp_node in list(pp_math_nodes.values()) + list(pp_combine_nodes.values()):
            node_tree.nodes.remove(pp_node)
        node_tree.nodes.remove(pp_separate_node)


def material_has_trait(material, trait):
    '''Checks if a material is transparent, emissive or animated. Only nodes that are actually connected to the Material Output are considered'''
    connected = get_connected_nodes(material)
    connected_nodes = [node for node in material.node_tree.nodes if node.name in connected]

    if trait == "transparent":
        for node in connected_nodes:
            # Transparency scenario 1 - Principled BSDF with alpha input
            if node.type == "BSDF_PRINCIPLED":
                if len(node.inputs["Alpha"].links) > 0 or node.inputs["Alpha"].default_value != 1:
                    return True
            # Transparency scenario 2 - Transparent BSDF
            elif node.type == "BSDF_TRANSPARENT":
                return True

    elif trait == "emissive":
        for node in connected_nodes:
            # Emissive scenario 1 - Principled BSDF with emissive input.
            # Looked up by name - the socket indices have shifted between Blender versions
            if node.type == "BSDF_PRINCIPLED":
                em_color_slot = node.inputs["Emission Color"]
                em_strength_slot = node.inputs["Emission Strength"]
                if em_strength_slot.default_value != 0.0 or len(em_strength_slot.links) > 0:
                    if len(em_color_slot.links) > 0:
                        return True
                    if list(em_color_slot.default_value)[:3] != [0.0, 0.0, 0.0]:
                        return True
            # Emissive scenario 2 - Emission shader
            elif node.type == "EMISSION":
                return True

    elif trait == "animated":
        # Animated scenario 1 - Animation data exists
        if len(connected_nodes) > 0 and material.node_tree.animation_data is not None:
            return True
        # Animated scenario 2 - Image Sequence node
        for node in connected_nodes:
            if node.type == "TEX_IMAGE" and node.image and node.image.source == 'SEQUENCE':
                return True

    return False


# CUSTOM TEMPLATE

# Node properties that can't or shouldn't be copied when cloning a whole node graph
NODE_PROPS_DO_NOT_CLONE = {'rna_type', 'type', 'inputs', 'outputs', 'internal_links', 'dimensions', 'parent', 'select', 'location', 'location_absolute',
                           'bl_idname', 'bl_label', 'bl_description', 'bl_icon', 'bl_static_type', 'bl_width_default', 'bl_width_min', 'bl_width_max',
                           'bl_height_default', 'bl_height_min', 'bl_height_max'}

# Material settings that are copied from the custom template material along with its node graph
CUSTOM_TEMPLATE_MATERIAL_SETTINGS = ('surface_render_method', 'use_backface_culling', 'use_backface_culling_shadow', 'use_backface_culling_lightprobe_volume',
                                     'use_transparency_overlap', 'use_raytrace_refraction', 'thickness_mode', 'use_thickness_from_shadow',
                                     'displacement_method', 'max_vertex_displacement', 'volume_intersection_method', 'use_transparent_shadow')


def clone_node_tree(source_tree, target_tree):
    '''Replaces the contents of the target node tree with a copy of the source node tree: all nodes, their settings,
    their socket values and the links between them. Node groups are shared, not duplicated.
    Returns a dictionary that maps each source node's name to its new copy'''
    target_tree.nodes.clear()
    new_nodes = {}

    for source_node in source_tree.nodes:
        try:
            node = target_tree.nodes.new(source_node.bl_idname)
        except RuntimeError:
            # Undefined node type, e.g. from an add-on that isn't installed
            continue

        for prop in source_node.bl_rna.properties:
            if prop.identifier in NODE_PROPS_DO_NOT_CLONE or prop.is_readonly:
                continue
            try:
                setattr(node, prop.identifier, getattr(source_node, prop.identifier))
            except (TypeError, ValueError, AttributeError):
                pass

        copy_node_special_data(source_node, node)

        # Image sequence / movie settings
        if source_node.type == 'TEX_IMAGE':
            for setting in ('frame_duration', 'frame_start', 'frame_offset', 'use_cyclic', 'use_auto_refresh'):
                setattr(node.image_user, setting, getattr(source_node.image_user, setting))

        # Socket values. Sockets are matched by position
        for source_sockets, sockets in ((source_node.inputs, node.inputs), (source_node.outputs, node.outputs)):
            for source_socket, socket in zip(source_sockets, sockets):
                socket.hide = source_socket.hide
                if hasattr(source_socket, "default_value") and hasattr(socket, "default_value"):
                    try:
                        socket.default_value = source_socket.default_value
                    except (TypeError, ValueError, AttributeError):
                        pass

        new_nodes[source_node.name] = node

    # Frames are assigned once every node exists. A node's location is relative to its frame,
    # so locations are set afterwards
    for source_node in source_tree.nodes:
        node = new_nodes.get(source_node.name)
        if node is not None and source_node.parent is not None and source_node.parent.name in new_nodes:
            node.parent = new_nodes[source_node.parent.name]
    for source_node in source_tree.nodes:
        node = new_nodes.get(source_node.name)
        if node is not None:
            node.location = source_node.location

    def socket_index(sockets, socket):
        for index, candidate in enumerate(sockets):
            if candidate == socket:
                return index
        return None

    for link in source_tree.links:
        from_node = new_nodes.get(link.from_node.name)
        to_node = new_nodes.get(link.to_node.name)
        if from_node is None or to_node is None:
            continue
        from_index = socket_index(link.from_node.outputs, link.from_socket)
        to_index = socket_index(link.to_node.inputs, link.to_socket)
        if from_index is None or to_index is None or from_index >= len(from_node.outputs) or to_index >= len(to_node.inputs):
            continue
        new_link = target_tree.links.new(from_node.outputs[from_index], to_node.inputs[to_index])
        new_link.is_muted = link.is_muted

    if source_tree.nodes.active is not None:
        target_tree.nodes.active = new_nodes.get(source_tree.nodes.active.name)

    return new_nodes


def find_template_albedo_node(template_material):
    '''Finds the Image Texture node in a custom template material that receives each material's own albedo texture.
    An Image Texture node labeled "Albedo" always wins. Otherwise the node is detected automatically'''
    for node in template_material.node_tree.nodes:
        if node.type == 'TEX_IMAGE' and node.label.strip().lower() == "albedo":
            return node
    return find_diffuse_node(template_material, require_image=False)


def apply_custom_template(material, template_material, skip_texture):
    '''Replaces the material's node graph with a copy of the template material's node graph, while keeping the
    material's own diffuse/albedo texture. Returns True if an albedo texture was found and carried over'''

    # Detect the albedo texture before the original nodes are cleared: a texture connected to Base Color
    # is preferred. If there is none, a texture connected to an Emission shader or slot is assumed to be it
    albedo_image = None
    albedo_node = find_diffuse_node(material)
    if albedo_node is not None:
        albedo_image = albedo_node.image
    if albedo_image is not None and skip_texture != "" and skip_texture in albedo_image.filepath:
        albedo_image = None

    template_albedo_node = find_template_albedo_node(template_material)
    template_albedo_name = template_albedo_node.name if template_albedo_node is not None else None

    new_nodes = clone_node_tree(template_material.node_tree, material.node_tree)

    # The template's albedo slot gets this material's own texture. If the material had none, the slot is
    # left empty rather than showing the template material's texture
    if template_albedo_name in new_nodes:
        new_nodes[template_albedo_name].image = albedo_image

    for setting in CUSTOM_TEMPLATE_MATERIAL_SETTINGS:
        if hasattr(template_material, setting):
            try:
                setattr(material, setting, getattr(template_material, setting))
            except (TypeError, ValueError, AttributeError):
                pass

    return albedo_image is not None and template_albedo_name in new_nodes


# MATERIAL AUDIT

def image_file_is_missing(image):
    '''Checks if an image is supposed to be loaded from a file that can no longer be found. Packed and generated images are never missing'''
    if image.source not in {'FILE', 'SEQUENCE', 'MOVIE'} or image.packed_file is not None or image.filepath == "":
        return False
    return not os.path.exists(bpy.path.abspath(image.filepath, library=image.library))


def format_name_list(names, limit=5):
    '''Joins names into a short, readable list, e.g. "Cube, Sphere and 3 more"'''
    names = sorted(names)
    if len(names) > limit:
        return tr("{names} and {count} more", names=", ".join(names[:limit]), count=len(names) - limit)
    return ", ".join(names)


def audit_material(material, objects):
    '''Looks for common problems in a material, and returns a description of each one found. Only nodes that are
    actually connected to the Material Output are checked. UV map and color attribute names are checked against
    the given mesh objects, which should be the objects that use the material'''
    if material.node_tree is None or len(material.node_tree.nodes) == 0:
        return [tr("Has no nodes")]

    problems = []
    output_node = get_output_node(material)
    if output_node is None:
        problems.append(tr("Has no Material Output node"))
    elif not any(len(node_input.links) > 0 for node_input in output_node.inputs):
        problems.append(tr("Nothing is connected to the Material Output node"))

    connected = get_connected_nodes(material)
    for node in material.node_tree.nodes:
        if node.name not in connected:
            continue

        # Missing images
        if node.type == 'TEX_IMAGE':
            if node.image is None:
                problems.append(tr('Image Texture node "{node}" has no image', node=node.name))
            elif image_file_is_missing(node.image):
                problems.append(tr('Image "{image}" can\'t be found at: {path}', image=node.image.name, path=node.image.filepath))

        # Missing UV maps. An empty name is fine - it means "use the default UV map"
        if node.type in {'UVMAP', 'NORMAL_MAP'} or (node.type == 'TANGENT' and node.direction_type == 'UV_MAP'):
            if node.uv_map != "":
                missing_on = [obj.name for obj in objects if node.uv_map not in obj.data.uv_layers]
                if len(missing_on) > 0:
                    problems.append(tr('UV map "{name}" (node "{node}") doesn\'t exist on: {objects}', name=node.uv_map, node=node.name, objects=format_name_list(missing_on)))

        # Missing color attributes
        elif node.type == 'VERTEX_COLOR':
            if node.layer_name != "":
                missing_on = [obj.name for obj in objects if node.layer_name not in obj.data.color_attributes]
                if len(missing_on) > 0:
                    problems.append(tr('Color attribute "{name}" (node "{node}") doesn\'t exist on: {objects}', name=node.layer_name, node=node.name, objects=format_name_list(missing_on)))

        elif node.type == 'ATTRIBUTE' and node.attribute_type == 'GEOMETRY':
            if node.attribute_name != "":
                missing_on = [obj.name for obj in objects if node.attribute_name not in obj.data.attributes]
                if len(missing_on) > 0:
                    problems.append(tr('Attribute "{name}" (node "{node}") doesn\'t exist on: {objects}', name=node.attribute_name, node=node.name, objects=format_name_list(missing_on)))

    return problems


# TEXTURE SETS

# Filename suffixes that mark a texture as the albedo of a texture set, e.g. "brick_albedo.png"
ALBEDO_SUFFIXES = ("albedo", "diffuse", "diff", "basecolor", "base_color", "base", "color", "col", "alb", "bc", "d")

# Filename suffixes of the other textures in a set, e.g. "brick_n.png". Checked in this order
TEXTURE_SET_SUFFIXES = {
    "Normal": ("normal", "normalgl", "normal_gl", "norm", "nrm", "nor", "nml", "n"),
    "Roughness": ("roughness", "rough", "rgh", "r"),
    "Metallic": ("metallic", "metalness", "metal", "mtl", "m"),
    "Ambient Occlusion": ("ambientocclusion", "ambient_occlusion", "occlusion", "occ", "ao"),
}

TEXTURE_SUFFIX_SEPARATORS = ("_", "-", ".", " ")
TEXTURE_FILE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".tga", ".tif", ".tiff", ".bmp", ".exr", ".hdr", ".dds", ".webp", ".jp2"}


def get_texture_stem(name):
    '''Returns a texture's name without its file extension, and without the ".001" suffix Blender adds to duplicate names'''
    name = re.sub(r"\.\d{3}$", "", os.path.basename(name))
    stem, extension = os.path.splitext(name)
    return stem if extension.lower() in TEXTURE_FILE_EXTENSIONS else name


def get_texture_set_base_name(albedo_stem):
    '''Removes the albedo suffix (if any) from an albedo texture's name. "brick_albedo" and "brick" both give "brick"'''
    lowered = albedo_stem.lower()
    for suffix in sorted(ALBEDO_SUFFIXES, key=len, reverse=True):
        for separator in TEXTURE_SUFFIX_SEPARATORS:
            if lowered.endswith(separator + suffix) and len(albedo_stem) > len(suffix) + 1:
                return albedo_stem[:-(len(suffix) + 1)]
    return albedo_stem


def find_texture_set(albedo_image):
    '''Finds the textures that belong to the same texture set as the given albedo texture, going by their names.
    Files in the albedo texture's folder are checked first, then the images already in this Blender file.
    Returns a dictionary of map type ("Normal", "Roughness", "Metallic", "Ambient Occlusion") to image'''
    albedo_path = bpy.path.abspath(albedo_image.filepath, library=albedo_image.library) if albedo_image.filepath != "" else ""
    albedo_stem = get_texture_stem(albedo_path if albedo_path != "" else albedo_image.name)
    albedo_extension = os.path.splitext(albedo_path)[1].lower()
    base_name = get_texture_set_base_name(albedo_stem).lower()
    if base_name == "":
        return {}

    # Texture files next to the albedo texture, by lowercase name without extension
    directory = os.path.dirname(albedo_path)
    files = {}
    if directory != "" and os.path.isdir(directory):
        for filename in sorted(os.listdir(directory)):
            stem, extension = os.path.splitext(filename)
            if extension.lower() not in TEXTURE_FILE_EXTENSIONS:
                continue
            # If the same name exists in several formats, the albedo texture's own format is preferred
            if stem.lower() not in files or extension.lower() == albedo_extension:
                files[stem.lower()] = os.path.join(directory, filename)

    # Images already in this Blender file (this also covers packed images, which have no folder to search)
    loaded_images = {}
    for image in bpy.data.images:
        if image != albedo_image:
            loaded_images.setdefault(get_texture_stem(image.name).lower(), image)

    texture_set = {}
    for map_type, suffixes in TEXTURE_SET_SUFFIXES.items():
        candidates = [base_name + separator + suffix for suffix in suffixes for separator in TEXTURE_SUFFIX_SEPARATORS]

        for candidate in candidates:
            if candidate in files:
                try:
                    texture_set[map_type] = bpy.data.images.load(files[candidate], check_existing=True)
                    break
                except RuntimeError:
                    # Not a readable image file
                    continue
        if map_type in texture_set:
            continue

        for candidate in candidates:
            if candidate in loaded_images:
                texture_set[map_type] = loaded_images[candidate]
                break

    return texture_set


def hookup_texture_set(material):
    '''Finds the normal, roughness, metallic and ambient occlusion textures that belong to the material's albedo
    texture, and connects them to the material's Principled BSDF. Inputs that are already connected are left alone.
    Returns the list of map types that were connected'''
    nodes = material.node_tree.nodes
    links = material.node_tree.links

    albedo_node = find_diffuse_node(material)
    if albedo_node is None:
        return []

    # Find the Principled BSDF. The one that the albedo texture feeds is preferred
    connected = get_connected_nodes(material)
    principled_nodes = [node for node in nodes if node.type == 'BSDF_PRINCIPLED' and node.name in connected]
    if len(principled_nodes) == 0:
        return []
    principled_node = principled_nodes[0]
    for node in principled_nodes:
        if find_upstream_image_node(node.inputs["Base Color"]) == albedo_node:
            principled_node = node
            break

    texture_set = find_texture_set(albedo_node.image)
    hooked_up = []

    # New texture nodes use the same texture coordinates as the albedo texture, and are stacked below it
    vector_socket = albedo_node.inputs[0].links[0].from_socket if albedo_node.inputs[0].links else None
    next_y = albedo_node.location.y - 300

    for map_type in TEXTURE_SET_SUFFIXES:
        image = texture_set.get(map_type)
        if image is None:
            continue

        if map_type == "Ambient Occlusion":
            # Ambient occlusion is multiplied onto whatever feeds the Base Color, so there has to be something there
            base_color_input = principled_node.inputs["Base Color"]
            if len(base_color_input.links) == 0 or any(node.label == "AO Multiply" for node in nodes):
                continue
        elif len(principled_node.inputs[map_type].links) > 0:
            continue

        texture_node = nodes.new(type='ShaderNodeTexImage')
        texture_node.image = image
        texture_node.label = map_type
        texture_node.location = (albedo_node.location.x, next_y)
        texture_node.interpolation = albedo_node.interpolation
        texture_node.extension = albedo_node.extension
        texture_node.projection = albedo_node.projection
        if vector_socket is not None:
            links.new(vector_socket, texture_node.inputs[0])

        # These textures hold data, not colors
        try:
            image.colorspace_settings.name = 'Non-Color'
        except TypeError:
            pass

        if map_type == "Normal":
            normal_map_node = nodes.new(type='ShaderNodeNormalMap')
            normal_map_node.location = (albedo_node.location.x + 300, next_y)
            links.new(texture_node.outputs[0], normal_map_node.inputs["Color"])
            links.new(normal_map_node.outputs[0], principled_node.inputs["Normal"])

        elif map_type == "Ambient Occlusion":
            base_color_socket = base_color_input.links[0].from_socket
            mix_node = nodes.new(type='ShaderNodeMix')
            mix_node.label = "AO Multiply"
            mix_node.location = (albedo_node.location.x + 300, next_y)
            mix_node.data_type = 'RGBA'
            mix_node.blend_type = 'MULTIPLY'
            mix_node.inputs[0].default_value = 1.0  # Set the factor to 1.0
            links.new(base_color_socket, mix_node.inputs[6])
            links.new(texture_node.outputs[0], mix_node.inputs[7])
            links.new(mix_node.outputs[2], base_color_input)

        else:
            links.new(texture_node.outputs[0], principled_node.inputs[map_type])

        hooked_up.append(map_type)
        next_y -= 300

    return hooked_up


# DUPLICATE MATERIALS

# Node properties that don't affect how a material renders, and are ignored when comparing materials
NODE_PROPS_COSMETIC = {'rna_type', 'name', 'label', 'location', 'location_absolute', 'width', 'height', 'dimensions', 'select', 'hide', 'color',
                       'use_custom_color', 'show_options', 'show_preview', 'show_texture', 'parent', 'inputs', 'outputs', 'internal_links',
                       'warning_propagation'}

# Material properties that are ignored when comparing materials (on top of the ones every datablock has, such as the name)
MATERIAL_PROPS_NOT_COMPARED = {'rna_type', 'node_tree', 'use_nodes', 'texture_paint_images', 'texture_paint_slots', 'paint_active_slot',
                               'paint_clone_slot', 'grease_pencil'}


def get_image_pixel_hash(image):
    '''Generates an MD5 hash from an image's pixels'''
    pixels = np.empty(len(image.pixels), dtype=np.float32)
    image.pixels.foreach_get(pixels)
    return hashlib.md5(pixels.tobytes()).hexdigest()


def build_image_content_keys(images):
    '''Returns a dictionary of image to "content key". Two images get the same key only if their pixels are identical,
    so duplicated image datablocks (e.g. "wood.png" and "wood.png.001") count as the same texture.
    Pixels are only hashed for images that share their size with another image, to keep this fast'''
    keys = {}
    buckets = {}

    for image in images:
        if len(image.pixels) == 0:
            # No pixel data (e.g. missing file) - fall back to the file path, or to the image datablock itself
            if image.filepath != "":
                keys[image] = ('path', os.path.normcase(bpy.path.abspath(image.filepath, library=image.library)))
            else:
                keys[image] = ('id', image.name_full)
        else:
            buckets.setdefault((tuple(image.size), image.channels, image.source), []).append(image)

    for bucket_key, bucket in buckets.items():
        if len(bucket) == 1:
            keys[bucket[0]] = ('id', bucket[0].name_full)
            continue

        # Unmodified images loaded from the very same file don't need to be hashed twice
        hash_by_path = {}
        for image in bucket:
            path = None
            if image.filepath != "" and image.packed_file is None and not image.is_dirty:
                path = os.path.normcase(bpy.path.abspath(image.filepath, library=image.library))
            if path is not None and path in hash_by_path:
                pixel_hash = hash_by_path[path]
            else:
                pixel_hash = get_image_pixel_hash(image)
                if path is not None:
                    hash_by_path[path] = pixel_hash
            keys[image] = ('pixels', bucket_key, pixel_hash)

    return keys


def normalize_value(value):
    '''Converts a property value into something that can be compared and hashed. Floats are rounded to hide tiny precision differences'''
    if isinstance(value, float):
        return round(value, 6)
    if value is None or isinstance(value, (bool, int, str)):
        return value
    if isinstance(value, (set, frozenset)):
        return tuple(sorted(value))
    if isinstance(value, bpy.types.ID):
        return ('ID', value.name_full)
    try:
        return tuple(normalize_value(item) for item in value)
    except TypeError:
        return repr(value)


def get_rna_fingerprint(struct, skip, image_keys, depth=3):
    '''Collects the property values of a Blender data structure into a nested tuple, for comparing two structures.
    Nested structures (color ramps, curves, image settings, etc.) are followed up to the given depth'''
    result = []

    for prop in struct.bl_rna.properties:
        identifier = prop.identifier
        if identifier in skip or identifier.startswith("bl_"):
            continue
        try:
            value = getattr(struct, identifier)
        except (AttributeError, TypeError, ValueError):
            continue

        if prop.type == 'POINTER':
            if value is None:
                result.append((identifier, None))
            elif isinstance(value, bpy.types.Image):
                # Images are compared by content, plus the settings that change how they are read
                content_key = image_keys.get(value, ('id', value.name_full))
                result.append((identifier, (content_key, value.colorspace_settings.name, value.alpha_mode)))
            elif isinstance(value, bpy.types.ID):
                result.append((identifier, ('ID', value.name_full)))
            elif depth > 0:
                result.append((identifier, get_rna_fingerprint(value, {'rna_type', 'select'}, image_keys, depth - 1)))

        elif prop.type == 'COLLECTION':
            if depth > 0:
                items = []
                for item in value:
                    if isinstance(item, bpy.types.ID):
                        items.append(('ID', item.name_full))
                    else:
                        items.append(get_rna_fingerprint(item, {'rna_type', 'select'}, image_keys, depth - 1))
                result.append((identifier, tuple(items)))

        elif not prop.is_readonly:
            result.append((identifier, normalize_value(value)))

    return tuple(result)


def get_material_fingerprint(material, image_keys):
    '''Describes everything that affects how a material renders, as a nested tuple: its settings, its nodes, their values
    and how they are connected. Two materials with the same fingerprint are interchangeable. Node names, labels, positions,
    colors and frames are ignored. Returns None for materials that should never be merged (animated materials)'''
    if material.animation_data is not None:
        return None

    id_props = set(bpy.types.ID.bl_rna.properties.keys())
    settings = get_rna_fingerprint(material, id_props | MATERIAL_PROPS_NOT_COMPARED, image_keys, depth=1)
    if bpy.app.version < (5, 0, 0):
        settings += (('use_nodes', material.use_nodes),)

    node_tree = material.node_tree
    if node_tree is None:
        return (settings, None)
    if node_tree.animation_data is not None:
        return None

    signatures = {}
    in_progress = set()

    def get_node_signature(node):
        '''A node's signature covers its own settings and, through its input links, everything upstream of it'''
        if node.name in signatures:
            return signatures[node.name]
        if node.name in in_progress:
            return ('CYCLE',)
        in_progress.add(node.name)

        inputs = []
        for node_input in node.inputs:
            if len(node_input.links) > 0:
                link = node_input.links[0]
                from_index = next((index for index, output in enumerate(link.from_node.outputs) if output == link.from_socket), -1)
                inputs.append(('LINK', get_node_signature(link.from_node), from_index, link.is_muted))
            elif hasattr(node_input, "default_value"):
                inputs.append(('VALUE', normalize_value(node_input.default_value)))
            else:
                inputs.append(('EMPTY',))

        # The output values only matter on nodes that have no inputs, such as the Value and RGB nodes
        outputs = ()
        if len(node.inputs) == 0:
            outputs = tuple(normalize_value(output.default_value) for output in node.outputs if hasattr(output, "default_value"))

        signature = (node.bl_idname, get_rna_fingerprint(node, NODE_PROPS_COSMETIC, image_keys), tuple(inputs), outputs)
        # Deep graphs produce deeply nested tuples, so each signature is reduced to a short hash
        signature = hashlib.md5(repr(signature).encode()).hexdigest()

        in_progress.discard(node.name)
        signatures[node.name] = signature
        return signature

    try:
        # Frames are purely cosmetic
        node_signatures = sorted(get_node_signature(node) for node in node_tree.nodes if node.bl_idname != 'NodeFrame')
    except RecursionError:
        return None

    return (settings, tuple(node_signatures))


def collapse_duplicate_slots(mesh, users, materials):
    '''Merges the material slots of a mesh that hold the same material, for the given materials only. Faces assigned to a
    removed slot are moved to the slot that is kept. "users" are all objects that use the mesh: because a slot can be linked
    to the object instead of the mesh, two slots are only merged if they match on every one of those objects.
    Returns the number of slots removed'''
    slot_count = len(mesh.materials)
    slot_materials = [[slot.material for slot in obj.material_slots] for obj in users]
    if slot_count < 2 or any(len(obj_materials) != slot_count for obj_materials in slot_materials):
        return 0

    # Map every slot to the first slot that holds the same material
    remap = list(range(slot_count))
    for index in range(1, slot_count):
        for earlier in range(index):
            if remap[earlier] != earlier or slot_materials[0][earlier] not in materials:
                continue
            if all(obj_materials[earlier] is not None and obj_materials[earlier] == obj_materials[index] for obj_materials in slot_materials):
                remap[index] = earlier
                break

    removed_slots = [index for index in range(slot_count) if remap[index] != index]
    if len(removed_slots) == 0:
        return 0

    # Move the faces over first, then remove the emptied slots. Removing a slot shifts the faces of the slots after it
    # down by one, so the slots are removed from the last to the first
    if len(mesh.polygons) > 0:
        material_indices = np.empty(len(mesh.polygons), dtype=np.int32)
        mesh.polygons.foreach_get("material_index", material_indices)
        material_indices = np.array(remap, dtype=np.int32)[np.clip(material_indices, 0, slot_count - 1)]
        mesh.polygons.foreach_set("material_index", material_indices)

    for index in sorted(removed_slots, reverse=True):
        mesh.materials.pop(index=index)
    mesh.update()

    return len(removed_slots)


# OPERATORS

class MatBatchOperator:
    '''Shared behavior for all Material Batch Tools operators. By default, an operator is only available when at least one mesh object is selected'''
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        if not any(obj.type == "MESH" for obj in context.selected_objects):
            cls.poll_message_set(tip_("Select at least one mesh object first"))
            return False
        return True

    def error(self, message, **values):
        '''Reports an error to the user (Blender shows it in a pop-up) and cancels the operator.
        The message is translated and its {placeholders} are filled in from values'''
        self.report({'ERROR'}, tr(message, **values))
        return {'CANCELLED'}

    def finish(self, message, **values):
        '''Reports the result to the user, in the status bar / Info editor and in a pop-up message box.
        The message is translated and its {placeholders} are filled in from values'''
        message = tr(message, **values)
        self.report({'INFO'}, message.replace("\n", " "))
        display_msg_box(message, 'Info', 'INFO')
        return {'FINISHED'}


def poll_active_material(cls, context):
    '''Poll for operators that work on the active object's material, rather than on all selected objects'''
    obj = context.active_object
    if obj is None or obj.type != "MESH" or obj.active_material is None or obj.active_material.node_tree is None:
        cls.poll_message_set(tip_("Select a mesh object that has a material with nodes first"))
        return False
    return True


# Bake Target copy operator

class CopyBakeTargetNode(MatBatchOperator, bpy.types.Operator):
    """Copy the currently active Image Texture node and set it as a preset for baking."""
    bl_idname = "material.copy_bake_target"
    bl_label = "Copy"

    @classmethod
    def poll(cls, context):
        return poll_active_material(cls, context)

    def execute(self, context):
        active_node = context.active_object.active_material.node_tree.nodes.active

        # Check if the selected, active node is actually an Image Texture with an image loaded
        if active_node is None or active_node.type != "TEX_IMAGE" or active_node.image is None:
            return self.error(
                "There is no active Image Texture node with an image loaded. Click on an Image Texture node to set it as active first")

        bake_node_preset["image"] = active_node.image.name
        bake_node_preset["interpolation"] = active_node.interpolation
        bake_node_preset["projection"] = active_node.projection
        bake_node_preset["projection_blend"] = active_node.projection_blend
        bake_node_preset["extension"] = active_node.extension

        self.report({'INFO'}, tr('Copied "{image}" as the Bake Target.', image=active_node.image.name))
        return {'FINISHED'}


# Bake Target paste operator

class PasteBakeTargetNode(MatBatchOperator, bpy.types.Operator):
    """Paste the Bake Target Node in all materials in selected objects, using the node settings previously copied with Copy button"""
    bl_idname = "material.paste_bake_target"
    bl_label = "Paste"

    def execute(self, context):
        props = get_props(context)
        num_processed = 0

        # Check if an image texture has actually been copied yet
        if bake_node_preset["image"] == "":
            return self.error("There is no currently set Bake Target. Use the Copy button first to set one.")

        # Check if the previously copied image texture still exists under the same name
        bake_image = bpy.data.images.get(bake_node_preset["image"])
        if bake_image is None:
            return self.error("The previously copied Bake Target image texture can no longer be found.")

        materials = get_selected_materials(context)
        if len(materials) == 0:
            return self.error(NO_MATERIALS_MSG)

        for material in materials:
            nodes = material.node_tree.nodes

            # Find the Material Output node. If none exists, look for an alternative reference node instead
            reference_node = get_output_node(material)
            if reference_node is None:
                for node in nodes:
                    if node.type in {"BSDF_PRINCIPLED", "EMISSION"}:
                        reference_node = node
                        break
            if reference_node is None:
                continue

            # Check if Bake Target Node already exists. If so, reset it.
            new_image_node = None
            for node in nodes:
                node.select = False
                if new_image_node is None and "Bake Target Node" in node.name:
                    new_image_node = node

            if new_image_node is None:
                # Create Image Texture node if Bake Target Node doesn't already exist
                new_image_node = nodes.new('ShaderNodeTexImage')

            new_image_node.image = bake_image
            new_image_node.location = (reference_node.location[0] + 180, reference_node.location[1])
            new_image_node.interpolation = bake_node_preset["interpolation"]
            new_image_node.projection = bake_node_preset["projection"]
            new_image_node.projection_blend = bake_node_preset["projection_blend"]
            new_image_node.extension = bake_node_preset["extension"]
            new_image_node.color = props.BakeTargetNodeColor
            new_image_node.use_custom_color = props.BakeTargetNodeColorEnable

            new_image_node.name = "Bake Target Node"
            new_image_node.label = "Bake Target"
            new_image_node.select = True
            nodes.active = new_image_node
            num_processed += 1

        return self.finish('Created bake target in {count} material(s).', count=num_processed)


# Bake Target delete operator

class DeleteBakeTargetNode(MatBatchOperator, bpy.types.Operator):
    """Delete the Bake Target Node, if present, in all materials in selected objects"""
    bl_idname = "material.delete_bake_target"
    bl_label = "Delete"

    def execute(self, context):
        num_processed = 0

        # Deleting doesn't depend on a previously copied preset, so it still works after reopening the file
        materials = get_selected_materials(context)
        if len(materials) == 0:
            return self.error(NO_MATERIALS_MSG)

        for material in materials:
            # Check if Bake Target Node already exists. If so, delete it.
            for node in material.node_tree.nodes:
                if "Bake Target Node" in node.name:
                    material.node_tree.nodes.remove(node)
                    num_processed += 1
                    break

        return self.finish('Deleted {count} bake target node(s).', count=num_processed)


# Assign UV Map Node operator

class AssignUVMapNode(MatBatchOperator, bpy.types.Operator):
    """Assign a UV Map node to any Image Texture that satisfies the entered Filter, in all materials in selected objects"""
    bl_idname = "material.assign_uv_map_node"
    bl_label = "Assign UV Map Node"

    def execute(self, context):
        props = get_props(context)
        num_processed = 0

        materials = get_selected_materials(context)
        if len(materials) == 0:
            return self.error(NO_MATERIALS_MSG)

        # Special checks for JPEG > JPG and Targa > TGA
        format_filter = props.UVMapNodeExtensionFilter.lower()
        format_filter = {"jpg": "jpeg", "tga": "targa"}.get(format_filter, format_filter)

        for material in materials:
            nodetree = material.node_tree

            # Look for Image Texture nodes. Bake Target nodes are skipped
            image_nodes = [node for node in nodetree.nodes if node.type == "TEX_IMAGE" and node.image and node.label != "Bake Target"]

            for node in image_nodes:

                # Check if Image Texture is in the user's entered format
                if format_filter not in node.image.file_format.lower():
                    continue

                # Find the closest UV Map node already feeding this Image Texture (directly, or through other
                # nodes such as a Mapping node). The new UV Map node takes over that node's connection
                old_link = find_upstream_link(node, "UVMAP")
                if old_link is not None:
                    old_uv_node = old_link.from_node
                    target_socket = old_link.to_socket
                else:
                    old_uv_node = None
                    target_socket = node.inputs[0]

                # Create new UV Map node
                reference_node = target_socket.node
                new_UV_node = nodetree.nodes.new("ShaderNodeUVMap")
                new_UV_node.name = "Batch UV Map"
                new_UV_node.uv_map = props.UVMapNodeTarget
                new_UV_node.location = (reference_node.location[0] - 200, reference_node.location[1] - 150)
                nodetree.links.new(new_UV_node.outputs[0], target_socket)

                # Delete the old UV Map node, unless something else still uses it
                if old_uv_node is not None and not any(len(output.links) > 0 for output in old_uv_node.outputs):
                    nodetree.nodes.remove(old_uv_node)

                num_processed += 1

        return self.finish('Created and assigned {count} UV Map node(s).', count=num_processed)


# Overwrite UV Slot Name operator

class OverwriteUVSlotName(MatBatchOperator, bpy.types.Operator):
    """Using the specified UV Map name above, this button will overwrite the name of the UV Map in the specified UV slot, in all selected objects. If UV Map slot doesn't exist, a new UV Map will be created with that name"""
    bl_idname = "object.overwrite_uv_slot_name"
    bl_label = "Overwrite UV Slot Name"

    def execute(self, context):
        props = get_props(context)
        num_processed = 0
        uvslot_index = int(props.UVSlotIndex)
        uvname = props.UVMapNodeTarget

        for obj in get_selected_meshes(context):
            uvslots = obj.data.uv_layers

            # If another slot already uses the name, move it out of the way first
            counter = 0
            for slot in uvslots:
                if slot.name == uvname:
                    if counter != uvslot_index - 1:
                        slot.name = slot.name + ".001"
                else:
                    counter += 1

            if len(uvslots) == 0 and uvslot_index == 1:
                uvslots.new(name=uvname)
            elif len(uvslots) == 1 and uvslot_index == 2:
                uvslots.new(name=uvname)
            elif len(uvslots) == 0 and uvslot_index == 2:
                uvslots.new(name=uvname + ".001")
                uvslots.new(name=uvname)
            elif len(uvslots) >= uvslot_index:
                uvslots[uvslot_index - 1].name = uvname
            num_processed += 1
            obj.data.update()

        return self.finish('Renamed the UV map layer for {count} object(s).', count=num_processed)


# Set UV Slot as Active operator

class SetUVSlotAsActive(MatBatchOperator, bpy.types.Operator):
    """Sets the currently selected UV Slot above as the 'active' slot in all selected objects. Does not modify the UV map name"""
    bl_idname = "object.set_uv_slot_as_active"
    bl_label = "Set UV Slot as Active"

    def execute(self, context):
        num_processed = 0
        uvslot_index = int(get_props(context).UVSlotIndex)

        for obj in get_selected_meshes(context):
            uvslots = obj.data.uv_layers
            if len(uvslots) >= uvslot_index:
                uvslots.active = uvslots[uvslot_index - 1]
                num_processed += 1
            obj.data.update()

        return self.finish('Set the active UV slot for {count} object(s).', count=num_processed)


# Assign Vertex Color to Nodes operator

class AssignVCToNodes(MatBatchOperator, bpy.types.Operator):
    """Assign the Vertex Color name above to all Color Attribute nodes, in all materials in selected objects"""
    bl_idname = "material.assign_vc_to_nodes"
    bl_label = "Assign Name to Color Nodes"

    def execute(self, context):
        vcname = get_props(context).VCName
        num_processed = 0

        materials = get_selected_materials(context)
        if len(materials) == 0:
            return self.error(NO_MATERIALS_MSG)

        for material in materials:
            for node in material.node_tree.nodes:
                if node.type == "VERTEX_COLOR":
                    node.layer_name = vcname
                elif node.type == "ATTRIBUTE":
                    node.attribute_name = vcname
            num_processed += 1

        return self.finish('Assigned vertex color layer in {count} material(s).', count=num_processed)


# Rename Vertex Color Slot operator

class RenameVertexColorSlot(MatBatchOperator, bpy.types.Operator):
    """Rename the selected Vertex Color slot in all selected objects, using the name specified above. Objects that don't have that slot are skipped"""
    bl_idname = "object.rename_vertex_color"
    bl_label = "Rename Vertex Color Slot"

    def execute(self, context):
        props = get_props(context)
        num_processed = 0
        num_skipped = 0
        vcslot_index = props.VCIndex - 1

        for obj in get_selected_meshes(context):
            vcslots = obj.data.color_attributes

            if len(vcslots) > vcslot_index:
                vcslots[vcslot_index].name = props.VCName
                num_processed += 1
                obj.data.update()
            else:
                num_skipped += 1

        msg = tr('Renamed vertex color slot in {count} object(s).', count=num_processed)
        if num_skipped > 0:
            msg += "\n" + tr("{count} object(s) skipped - slot {slot} doesn't exist.", count=num_skipped, slot=props.VCIndex)
            msg += "\n" + tr("Use 'Create Vertex Color Layer(s)' to add missing slots first.")
        return self.finish(msg)


# Create Vertex Color Layer(s) operator

class CreateVertexColorLayers(MatBatchOperator, bpy.types.Operator):
    """Ensures every selected object has at least as many Vertex Color slots as the slot number selected above, creating placeholder layers where needed. New layers use the Domain and Data Type chosen below"""
    bl_idname = "object.create_vertex_color_layers"
    bl_label = "Create Vertex Color Layer(s)"

    def execute(self, context):
        props = get_props(context)
        num_processed = 0
        num_created = 0
        new_domain = props.VCConvertDomain
        new_type = props.VCConvertDataType
        target_count = props.VCIndex

        for obj in get_selected_meshes(context):
            mesh = obj.data
            vcslots = mesh.color_attributes

            # Pad out any meshes that have fewer slots than the target count
            if len(vcslots) < target_count:
                while len(vcslots) < target_count:
                    vcslots.new(name="Attribute", type=new_type, domain=new_domain)
                    num_created += 1
                num_processed += 1
                mesh.update()

            # Set the user's selected slot as the active color attribute,
            # so it's ready to be modified (painted, converted, etc.)
            if len(vcslots) >= target_count:
                vcslots.active_color = vcslots[target_count - 1]

        type_name = bpy.types.UILayout.enum_item_name(props, "VCConvertDataType", new_type)
        domain_name = bpy.types.UILayout.enum_item_name(props, "VCConvertDomain", new_domain)
        return self.finish(tr('Created {count} vertex color layer(s) across {objects} object(s).', count=num_created, objects=num_processed)
                           + "\n" + tr('Data type: {type} / Domain: {domain}', type=type_name, domain=domain_name))


# Convert Vertex Color operator

class ConvertVertexColor(MatBatchOperator, bpy.types.Operator):
    """Converts the selected Color Attribute slot in all selected objects to the Domain and Data Type chosen above. Slots that already match are skipped, as are objects that don't have the selected slot"""
    bl_idname = "object.convert_vertex_color"
    bl_label = "Convert Vertex Color Slot"

    def execute(self, context):
        props = get_props(context)
        num_processed = 0
        num_matched = 0
        num_skipped = 0
        vcslot_index = props.VCIndex - 1
        new_domain = props.VCConvertDomain
        new_type = props.VCConvertDataType

        for obj in get_selected_meshes(context):
            vcslots = obj.data.color_attributes

            if len(vcslots) <= vcslot_index:
                num_skipped += 1
                continue

            slot = vcslots[vcslot_index]

            # Set the user's selected slot as the active color attribute,
            # so it's ready to be modified (painted, etc.) even if no
            # conversion is needed
            vcslots.active_color = slot

            if slot.data_type == new_type and slot.domain == new_domain:
                num_matched += 1
                continue

            # The convert operator works on the active color attribute,
            # and preserves both the color data and the slot's position
            with context.temp_override(object=obj, active_object=obj, selected_objects=[obj]):
                bpy.ops.geometry.color_attribute_convert(domain=new_domain, data_type=new_type)
            num_processed += 1
            obj.data.update()

        msg = tr('Converted color attribute slot in {count} object(s).', count=num_processed)
        if num_matched > 0:
            msg += "\n" + tr('{count} object(s) already matched the chosen combination.', count=num_matched)
        if num_skipped > 0:
            msg += "\n" + tr("{count} object(s) skipped - slot {slot} doesn't exist.", count=num_skipped, slot=props.VCIndex)
            msg += "\n" + tr("Use 'Create Vertex Color Layer(s)' to add missing slots first.")
        return self.finish(msg)


# Set Blend Mode operator

class SetBlendMode(MatBatchOperator, bpy.types.Operator):
    """Applies the currently selected Blend Mode above to all materials, in all selected objects, by setting their Render Method and alpha nodes"""
    bl_idname = "material.set_blend_mode"
    bl_label = "Set Blend Mode"

    def execute(self, context):
        props = get_props(context)
        alpha_mode = props.AlphaBlendMode
        filter_mode = props.AlphaBlendFilter
        num_processed = 0

        materials = get_selected_materials(context)
        if len(materials) == 0:
            return self.error(NO_MATERIALS_MSG)

        for material in materials:
            node_tree = material.node_tree
            principled_nodes = [node for node in node_tree.nodes if node.type == "BSDF_PRINCIPLED"]

            # Check the filter first, before any nodes are modified

            # Filter 1 - Principled BSDF with Alpha
            if filter_mode == "PRINCIPLEDNODE":
                if not any(len(node.inputs["Alpha"].links) > 0 or node.inputs["Alpha"].default_value < 1.0 for node in principled_nodes):
                    continue

            # Filter 2 - Transparent BSDF
            elif filter_mode == "TRANSPARENTNODE":
                if not any(node.type == "BSDF_TRANSPARENT" for node in node_tree.nodes):
                    continue

            # Opaque means no transparency - always disconnect the Principled BSDF's Alpha input and reset it
            if alpha_mode == "OPAQUE":
                for node in principled_nodes:
                    alpha_input = node.inputs["Alpha"]
                    if len(alpha_input.links) > 0:
                        node_tree.links.remove(alpha_input.links[0])
                    alpha_input.default_value = 1.0

                # Also collapse any Mix Shader + Transparent BSDF setup (e.g. Emission-based
                # transparency): connect the other mixed shader directly to the Mix Shader's
                # target, then delete the Mix Shader and Transparent BSDF nodes
                for mix_node in [n for n in node_tree.nodes if n.type == 'MIX_SHADER']:
                    transparent_node = None
                    kept_socket = None
                    for socket in [mix_node.inputs[1], mix_node.inputs[2]]:
                        if socket.links:
                            from_link = socket.links[0]
                            if from_link.from_node.type == 'BSDF_TRANSPARENT' and transparent_node is None:
                                transparent_node = from_link.from_node
                            else:
                                kept_socket = from_link.from_socket
                    if transparent_node is None or kept_socket is None:
                        continue
                    for link in list(mix_node.outputs[0].links):
                        node_tree.links.new(kept_socket, link.to_socket)
                    node_tree.nodes.remove(mix_node)
                    # Keep the Transparent BSDF if something else still uses it
                    if not any(len(output.links) > 0 for output in transparent_node.outputs):
                        node_tree.nodes.remove(transparent_node)

            update_alpha_settings(material, alpha_mode, props.AlphaThreshold)
            num_processed += 1

        return self.finish('Updated alpha settings for {count} material(s).', count=num_processed)


# Copy Node Settings operator

class SetAsTemplateNode(MatBatchOperator, bpy.types.Operator):
    """Stores the currently active, selected node as a template"""
    bl_idname = "material.set_as_template_node"
    bl_label = "Set as Template Node"

    @classmethod
    def poll(cls, context):
        return poll_active_material(cls, context)

    def execute(self, context):
        props = get_props(context)
        active_material = context.active_object.active_material
        active_node = active_material.node_tree.nodes.active

        if active_node is None:
            return self.error("There is no active node. Click on a node to set one as active")

        # Stored in the scene (not just in memory), so the template survives reloading the file
        props.SavedNodeName = active_node.name
        props.SavedNodeType = active_node.bl_label
        props.SavedNodeMaterial = active_material.name

        self.report({'INFO'}, tr('Set "{node}" as the template node.', node=active_node.name))
        return {'FINISHED'}


# Unify Node Settings operator

class UnifyNodeSettings(MatBatchOperator, bpy.types.Operator):
    """Searches for all nodes of the same type, in all materials on selected objects, and copies the template node's settings into those other nodes' settings. The original template node is not modified and must still exist"""
    bl_idname = "material.unify_node_settings"
    bl_label = "Unify Node Settings"

    def execute(self, context):
        props = get_props(context)
        num_processed = 0

        # Check if there are any previously copied node settings
        if props.SavedNodeName == "":
            return self.error("You haven't set a template yet. Use the Set as Template button to set one.")

        # Check if template node's material still exists
        template_material = bpy.data.materials.get(props.SavedNodeMaterial)
        if template_material is None or template_material.node_tree is None:
            return self.error(
                "The template node's parent material no longer exists. Use the Set as Template button to set a new one")

        # Check if template node still exists
        template_node = template_material.node_tree.nodes.get(props.SavedNodeName)
        if template_node is None:
            return self.error("The template node no longer exists. Use the Set as Template button to set a new one")

        materials = get_selected_materials(context)
        if len(materials) == 0:
            return self.error(NO_MATERIALS_MSG)

        label_filter = props.UnifyFilterLabel

        for material in materials:

            # Find nodes of the saved type. If a Label Filter was specified, the node's label must match it
            valid_nodes = [node for node in material.node_tree.nodes
                           if node.type == template_node.type and node != template_node
                           and (label_filter == "" or node.label == label_filter)]

            if len(valid_nodes) > 0:
                num_processed += 1

            for node in valid_nodes:
                copy_node_settings(template_node, node)

        return self.finish('Applied unified node settings in {count} material(s).', count=num_processed)


# Shader Switch operator

class SwitchShader(MatBatchOperator, bpy.types.Operator):
    """Finds all Principled BSDF or Emission shader nodes, in all materials in all selected objects, and switches them to the shader selected above"""
    bl_idname = "material.switch_shader"
    bl_label = "Switch Shader"

    def execute(self, context):
        num_processed = 0

        materials = get_selected_materials(context)
        if len(materials) == 0:
            return self.error(NO_MATERIALS_MSG)

        target_shader_type = get_props(context).SwitchShaderTarget

        if target_shader_type == "EMISSION":  # If user wants to switch to Emission
            old_shader_type = "BSDF_PRINCIPLED"
            new_shader_idname = "ShaderNodeEmission"
        else:
            old_shader_type = "EMISSION"
            new_shader_idname = "ShaderNodeBsdfPrincipled"

        for material in materials:
            nodes = material.node_tree.nodes
            links = material.node_tree.links

            # Find the other shader(s). If none are found, this material is left alone
            old_shaders = [node for node in nodes if node.type == old_shader_type]

            for old_shader in old_shaders:
                color_input = tuple(old_shader.inputs[0].default_value)
                input_socket = old_shader.inputs[0].links[0].from_socket if old_shader.inputs[0].links else None
                output_sockets = [link.to_socket for link in old_shader.outputs[0].links]

                # Create new shader, and place it in the old shader's location
                new_shader = nodes.new(new_shader_idname)
                new_shader.location = old_shader.location
                if input_socket is not None:
                    links.new(input_socket, new_shader.inputs[0])
                for output_socket in output_sockets:
                    links.new(new_shader.outputs[0], output_socket)

                # Restore the original color input
                new_shader.inputs[0].default_value = color_input

                nodes.remove(old_shader)
                num_processed += 1

        return self.finish('Switched shader in {count} material(s).', count=num_processed)


# Apply Material Template operator

class ApplyMatTemplate(MatBatchOperator, bpy.types.Operator):
    """Applies the selected material template, to all materials in all selected objects, while attempting to retain the albedo image texture if one exists"""
    bl_idname = "material.apply_mat_template"
    bl_label = "Apply Material Template"

    def execute(self, context):
        props = get_props(context)
        num_processed = 0
        target_template = props.Template
        skip_texture = props.SkipTexture

        materials = get_selected_materials(context, create_node_trees=True)
        if len(materials) == 0:
            return self.error(NO_MATERIALS_MSG)

        # Map each material to the first selected mesh object that uses it,
        # so UV map and vertex color names can be read from that object
        mat_to_obj = {}
        for obj in get_selected_meshes(context):
            for slot in obj.material_slots:
                if slot.material is not None and slot.material not in mat_to_obj:
                    mat_to_obj[slot.material] = obj

        # The custom template needs a template material that still exists and has nodes
        custom_template = props.CustomTemplateMaterial
        num_textures_kept = 0
        if target_template == "CUSTOM":
            if custom_template is None:
                return self.error(
                    "No custom template has been set yet. Use the 'Set Active Material as Template' button, or pick a material in the Custom Template field")
            if custom_template.node_tree is None:
                return self.error('The custom template material "{material}" has no nodes.', material=custom_template.name)
            # The template material itself is never modified
            materials = [material for material in materials if material != custom_template]
            if len(materials) == 0:
                return self.error("The only selected material is the custom template itself. Select objects with other materials to apply it to")

        for material in materials:
            if target_template == "PP":
                apply_mirror_uv(material)
            elif target_template == "NO_PP":
                remove_mirror_uv(material)
            elif target_template == "CUSTOM":
                if apply_custom_template(material, custom_template, skip_texture):
                    num_textures_kept += 1
            else:
                apply_shading_template(material, mat_to_obj[material], target_template, skip_texture)
            num_processed += 1

        if target_template == "CUSTOM":
            return self.finish(tr('Applied custom template "{material}" to {count} material(s).', material=custom_template.name, count=num_processed)
                               + "\n" + tr('Kept the albedo texture in {count} of them.', count=num_textures_kept))
        return self.finish('Applied template to {count} material(s).', count=num_processed)


# Set Custom Template operator

class SetCustomTemplate(MatBatchOperator, bpy.types.Operator):
    """Sets the active material as the Custom Template. Its node setup can then be applied to other materials with the 'Custom Template' option"""
    bl_idname = "material.set_custom_template"
    bl_label = "Set Active Material as Template"

    @classmethod
    def poll(cls, context):
        return poll_active_material(cls, context)

    def execute(self, context):
        material = context.active_object.active_material
        get_props(context).CustomTemplateMaterial = material

        albedo_node = find_template_albedo_node(material)
        if albedo_node is not None:
            self.report({'INFO'}, tr('Set "{material}" as the custom template. Albedo texture slot: node "{node}".', material=material.name, node=albedo_node.name))
        else:
            self.report({'WARNING'}, tr('Set "{material}" as the custom template. It has no Image Texture node, so no albedo textures will be kept.', material=material.name))
        return {'FINISHED'}


# Find Active Face Texture operator

class FindActiveFaceTexture(MatBatchOperator, bpy.types.Operator):
    """Finds the diffuse texture assigned to the current active face, and selects it in the Image Editor"""
    bl_idname = "image.find_active_diffuse"
    bl_label = "Find Active Face Texture"

    @classmethod
    def poll(cls, context):
        return poll_active_material(cls, context)

    def execute(self, context):
        material = get_active_face_material(context.active_object)
        if material is None or material.node_tree is None:
            return self.error('The active face has no material with nodes assigned to it.')

        diffuse = find_diffuse_node(material)
        if diffuse is None:
            return self.error(
                'No texture was found. Make sure the active object has at least 1 material, with at least 1 texture assigned to it. Then go into Edit mode and select a face, then try running the operation again')

        # Show the texture in every open image editor
        for area in context.screen.areas:
            if area.type == "IMAGE_EDITOR":
                for space in area.spaces:
                    if space.type == "IMAGE_EDITOR":
                        space.image = diffuse.image

        return {'FINISHED'}


# Copy Active Face Texture operator

class CopyActiveFaceTexture(MatBatchOperator, bpy.types.Operator):
    """Copies the diffuse texture assigned to the current active face, and stores it for pasting in another face's material"""
    bl_idname = "image.copy_active_diffuse"
    bl_label = "Copy Active Face Texture"

    @classmethod
    def poll(cls, context):
        return poll_active_material(cls, context)

    def execute(self, context):
        material = get_active_face_material(context.active_object)
        if material is None or material.node_tree is None:
            return self.error('The active face has no material with nodes assigned to it.')

        diffuse = find_diffuse_node(material)
        if diffuse is None:
            return self.error(
                'No texture was found. Make sure the active object has at least 1 material, with at least 1 texture assigned to it. Then go into Edit mode and select a face, then try running the operation again')

        get_props(context).CopiedTexture = diffuse.image.name
        self.report({'INFO'}, tr('Copied texture "{image}".', image=diffuse.image.name))
        return {'FINISHED'}


# Paste Active Face Texture operator

class PasteActiveFaceTexture(MatBatchOperator, bpy.types.Operator):
    """Pastes the previously copied diffuse texture into the selected, active face's active material"""
    bl_idname = "image.paste_active_diffuse"
    bl_label = "Paste Active Face Texture"

    @classmethod
    def poll(cls, context):
        return poll_active_material(cls, context)

    def execute(self, context):
        material = get_active_face_material(context.active_object)
        if material is None or material.node_tree is None:
            return self.error('The active face has no material with nodes assigned to it.')

        # Check if a texture was already copied, and still exists
        copied_tex = get_props(context).CopiedTexture
        if copied_tex == "":
            return self.error('No texture has been copied yet. Use Copy Active Face Texture first.')
        copied_image = bpy.data.images.get(copied_tex)
        if copied_image is None:
            return self.error('The copied texture "{image}" can no longer be found.', image=copied_tex)

        diffuse = find_diffuse_node(material, require_image=False)
        if diffuse is None:
            return self.error(
                'No image texture node was found. Make sure the active object has at least 1 material, with at least 1 image texture node in its node tree.')

        diffuse.image = copied_image
        return {'FINISHED'}


# Copy Texture to Material Name operator

class CopyTexToMatName(MatBatchOperator, bpy.types.Operator):
    """Finds the diffuse texture of every material in the selected objects, and renames the material to the texture's name (minus the file extension). Materials that share a diffuse texture but differ in other ways are numbered (_2, _3, etc). Exact duplicates are replaced by the material that already has the name"""
    bl_idname = "material.copy_tex_to_mat_name"
    bl_label = "Copy Diffuse Texture to Material Name"

    def execute(self, context):
        materials = get_selected_materials(context)
        if len(materials) == 0:
            return self.error(NO_MATERIALS_MSG)

        # Work out the base name of every material: its diffuse texture's name, without the file extension.
        # No fallback is used, so materials without a real diffuse texture keep their name
        base_names = {}
        for material in materials:
            diffuse_node = find_diffuse_node(material, fallback=False)
            if diffuse_node is not None:
                base_names[material] = diffuse_node.image.name.split(".", 1)[0]
        if len(base_names) == 0:
            return self.error("No diffuse textures were found in the selected materials")

        def get_name_number(name, base):
            '''Returns 1 for "base", N for "base_N", or None if the name doesn't belong to that base name'''
            if name == base:
                return 1
            prefix = base + "_"
            if name.startswith(prefix) and name[len(prefix):].isdigit():
                return int(name[len(prefix):])
            return None

        def get_name_base(name):
            '''Returns the name without a trailing "_N" number'''
            head, _, tail = name.rpartition("_")
            return head if head and tail.isdigit() else name

        # Materials are compared by content, so only exact duplicates get merged. The images of every
        # material that could be compared are keyed by their pixels, so duplicated image datablocks match
        bases = set(base_names.values())
        related = set(base_names)
        for material in bpy.data.materials:
            if material.name in bases or get_name_base(material.name) in bases:
                related.add(material)
        images = set()
        for material in related:
            if material.node_tree is not None:
                for node in material.node_tree.nodes:
                    image = getattr(node, "image", None)
                    if image is not None:
                        images.add(image)
        image_keys = build_image_content_keys(images)

        fingerprints = {}
        def get_fingerprint(material):
            if material not in fingerprints:
                fingerprints[material] = get_material_fingerprint(material, image_keys)
            return fingerprints[material]

        # Materials that already have a numbered name are handled in that order, so running this again keeps their numbers
        order = sorted(base_names, key=lambda material: (base_names[material],
                                                         get_name_number(material.name, base_names[material]) or float("inf"),
                                                         material.name))

        # Move the materials out of the way first, so their current names don't block each other
        original_names = {material: material.name for material in order}
        for index, material in enumerate(order):
            material.name = f"MatBatchTools_temp_{index}"

        selected_meshes = get_selected_meshes(context)
        merged = []
        for material in order:
            base = base_names[material]
            fingerprint = get_fingerprint(material)
            number = 1
            while True:
                name = base if number == 1 else f"{base}_{number}"
                existing = bpy.data.materials.get(name)
                if existing is None:
                    material.name = name
                    break
                if fingerprint is not None and get_fingerprint(existing) == fingerprint:
                    # An identical material already has this name, so the selected objects are switched over to it instead
                    for obj in selected_meshes:
                        for slot in obj.material_slots:
                            if slot.material == material:
                                slot.material = existing
                    merged.append(material)
                    break
                number += 1

        # Materials that were replaced get their old name back
        for material in merged:
            material.name = original_names[material]

        num_renamed = sum(1 for material in order if material not in merged and material.name != original_names[material])
        message = tr('Renamed {count} material(s).', count=num_renamed)
        if merged:
            message += "\n" + tr('Replaced {count} duplicate material(s).', count=len(merged))
        return self.finish(message)


# Isolate by Material Trait operator

class IsolateByMatTrait(MatBatchOperator, bpy.types.Operator):
    """Searches any currently selected meshes for assigned materials with a specific trait, and isolates those polygons into a separate object (and optionally, a dedicated collection)"""
    bl_idname = "material.isolate_by_trait"
    bl_label = "Isolate by Material Trait"

    def execute(self, context):
        props = get_props(context)
        trait = props.IsolateTrait
        separated_objs = []
        materials_matched_count = 0

        materials = get_selected_materials(context)
        if len(materials) == 0:
            return self.error(NO_MATERIALS_MSG)

        # Each material is only analyzed once, no matter how many of the selected objects use it
        matching_materials = [material for material in materials if material_has_trait(material, trait)]

        if len(matching_materials) > 0:

            # Search all selected mesh objects for faces that have a matching material assigned.
            mesh_objects = [obj for obj in get_selected_meshes(context) if not obj.name.endswith("_" + trait)]
            if len(mesh_objects) == 0:
                return self.finish('Selected trait has already been fully isolated in the selected object(s).')

            if context.mode != 'OBJECT':
                bpy.ops.object.mode_set(mode='OBJECT')

            for obj in mesh_objects:
                obj.hide_set(False)

                matching_faces = set()
                for material in matching_materials:
                    faces = find_faces_with_material(obj, material)
                    if len(faces) > 0:
                        matching_faces.update(faces)
                        materials_matched_count += 1

                # Nothing to separate if no faces match, or if the whole object matches
                if len(matching_faces) == 0 or len(obj.data.polygons) == len(matching_faces):
                    continue

                separated_obj = separate_faces(context, obj, matching_faces)
                if separated_obj is None:
                    continue
                separated_obj.name = obj.name + "_" + trait
                separated_objs.append(separated_obj)

            if props.IsolateCollection and len(separated_objs) > 0:
                collection_name = trait.capitalize()
                root_collection = context.scene.collection.children.get(collection_name)
                if root_collection is None:
                    root_collection = bpy.data.collections.new(collection_name)
                    context.scene.collection.children.link(root_collection)

                for obj in separated_objs:
                    # Unlink the new object from other collections
                    for collection in list(obj.users_collection):
                        collection.objects.unlink(obj)
                    root_collection.objects.link(obj)

            # Leave the new objects selected
            bpy.ops.object.select_all(action='DESELECT')
            for obj in separated_objs:
                obj.select_set(True)
                context.view_layer.objects.active = obj

        trait_name = bpy.types.UILayout.enum_item_name(props, "IsolateTrait", trait)
        return self.finish('Isolated {count} material(s) with the trait "{trait}" into {objects} separate object(s).',
                           count=materials_matched_count, trait=trait_name, objects=len(separated_objs))


# Update Backface Culling operator

class UpdateBackfaceCulling(MatBatchOperator, bpy.types.Operator):
    """Updates the backface culling settings in all materials in all selected objects, based on the settings above"""
    bl_idname = "material.update_backface_culling"
    bl_label = "Update Backface Culling"

    def execute(self, context):
        props = get_props(context)
        num_processed = 0

        materials = get_selected_materials(context, require_nodes=False)
        if len(materials) == 0:
            return self.error(NO_MATERIALS_MSG)

        for material in materials:
            material.use_backface_culling = props.BackfaceCamera
            material.use_backface_culling_shadow = props.BackfaceShadow
            material.use_backface_culling_lightprobe_volume = props.BackfaceLightProbe
            num_processed += 1

        return self.finish('Updated backface culling settings in {count} material(s).', count=num_processed)


# Rename All Textures by Hash

class RenameTexturesByHash(MatBatchOperator, bpy.types.Operator):
    """Rename ALL textures in this Blender file by generating a unique MD5-generated hash for each texture"""
    bl_idname = "material.rename_textures_by_hash"
    bl_label = "Rename All Textures by Hash"

    @classmethod
    def poll(cls, context):
        if len(bpy.data.images) == 0:
            cls.poll_message_set(tip_("There are no textures in this Blender file"))
            return False
        return True

    def execute(self, context):
        num_processed = 0
        num_dupes_removed = 0

        # Skip images with no pixel data (missing source files, Render
        # Result, etc.) - they would all hash identically and get merged
        original_images = [image for image in bpy.data.images if len(image.pixels) > 0]
        if len(original_images) == 0:
            return self.error('No textures found.')

        # The first image found for each hash is kept. Any later image with the same
        # hash is a duplicate: all of its users (material nodes, node groups, worlds,
        # brushes, etc.) are remapped to the kept image before it is removed
        kept_images = {}
        duplicates_to_remove = []
        for image in sorted(original_images, key=lambda img: img.name):
            hash_name = get_image_pixel_hash(image)[:32]
            if hash_name in kept_images:
                image.user_remap(kept_images[hash_name])
                duplicates_to_remove.append(image)
                continue
            kept_images[hash_name] = image
            num_processed += 1

        for image in duplicates_to_remove:
            bpy.data.images.remove(image)
            num_dupes_removed += 1

        # Rename in two passes, so an image that already carries another image's
        # hash as its name can't force Blender to add a ".001" suffix
        for index, image in enumerate(kept_images.values()):
            image.name = f"mbt_tmp_rename_{index}"
        for hash_name, image in kept_images.items():
            image.name = hash_name

        return self.finish(tr('Renamed {count} texture(s).', count=num_processed)
                           + "\n" + tr('Removed {count} duplicate texture(s).', count=num_dupes_removed))


# Audit Materials operator

class AuditMaterials(MatBatchOperator, bpy.types.Operator):
    """Checks all materials in all selected objects for common problems: missing images, UV map or color attribute names that don't exist on the object, no Material Output, and empty material slots. Nothing is modified. The full report is written to a text in the Text Editor"""
    bl_idname = "material.audit_materials"
    bl_label = "Audit Materials"

    REPORT_NAME = "Material Audit Report"
    MAX_POPUP_LINES = 15

    def execute(self, context):
        meshes = get_selected_meshes(context)

        # Every material is audited once, against all of the selected objects that use it.
        # Unlike the other operators, this includes materials linked from other .blend files
        material_users = {}
        empty_slots = {}
        for obj in meshes:
            for slot in obj.material_slots:
                if slot.material is None:
                    empty_slots[obj.name] = empty_slots.get(obj.name, 0) + 1
                else:
                    material_users.setdefault(slot.material, [])
                    if obj not in material_users[slot.material]:
                        material_users[slot.material].append(obj)

        lines = []
        num_problems = 0
        num_materials_with_problems = 0

        for material in sorted(material_users, key=lambda mat: mat.name_full):
            problems = audit_material(material, material_users[material])
            if len(problems) == 0:
                continue
            num_problems += len(problems)
            num_materials_with_problems += 1
            lines.append(tr('{material}  (used by: {objects})', material=material.name_full, objects=format_name_list([obj.name for obj in material_users[material]])))
            for problem in problems:
                lines.append(f'    - {problem}')

        for obj_name in sorted(empty_slots):
            num_problems += 1
            lines.append(tr('Object "{object}" has {count} empty material slot(s)', object=obj_name, count=empty_slots[obj_name]))

        objects_without_materials = sorted(obj.name for obj in meshes if len(obj.material_slots) == 0)
        if len(objects_without_materials) > 0:
            num_problems += 1
            lines.append(tr('Object(s) with no materials at all: {objects}', objects=format_name_list(objects_without_materials)))

        summary = tr('Audited {count} material(s) on {objects} object(s).', count=len(material_users), objects=len(meshes))
        if num_problems == 0:
            summary += "\n" + tr('No problems found.')
        else:
            summary += "\n" + tr('Found {count} problem(s), {materials} material(s) affected.', count=num_problems, materials=num_materials_with_problems)

        # The full report goes into a text datablock, since a pop-up can only show so many lines
        report_text = bpy.data.texts.get(self.REPORT_NAME)
        if report_text is None:
            report_text = bpy.data.texts.new(self.REPORT_NAME)
        report_text.clear()
        report_text.write(summary + "\n\n" + "\n".join(lines) + "\n")

        self.report({'INFO'}, summary.replace("\n", " "))
        message = summary
        if len(lines) > 0:
            message += "\n\n" + "\n".join(lines[:self.MAX_POPUP_LINES])
            if len(lines) > self.MAX_POPUP_LINES:
                message += "\n" + tr('... and {count} more line(s).', count=len(lines) - self.MAX_POPUP_LINES)
            message += "\n\n" + tr('Full report: Text Editor > "{name}"', name=self.REPORT_NAME)
        display_msg_box(message, 'Material Audit', 'ERROR' if num_problems > 0 else 'INFO')
        return {'FINISHED'}


# Hook Up Texture Set operator

class HookupTextureSet(MatBatchOperator, bpy.types.Operator):
    """Finds the normal, roughness, metallic and ambient occlusion textures that belong to each material's albedo texture (by filename, e.g. brick_n, brick_r, brick_m, brick_ao) and connects them to the Principled BSDF, in all materials in all selected objects. Inputs that are already connected are left alone"""
    bl_idname = "material.hookup_texture_set"
    bl_label = "Hook Up Texture Sets"

    def execute(self, context):
        materials = get_selected_materials(context)
        if len(materials) == 0:
            return self.error(NO_MATERIALS_MSG)

        num_processed = 0
        map_counts = {map_type: 0 for map_type in TEXTURE_SET_SUFFIXES}

        for material in materials:
            hooked_up = hookup_texture_set(material)
            if len(hooked_up) > 0:
                num_processed += 1
            for map_type in hooked_up:
                map_counts[map_type] += 1

        msg = tr('Hooked up textures in {count} of {total} material(s).', count=num_processed, total=len(materials))
        if num_processed > 0:
            msg += "\n" + ", ".join(f'{iface_(map_type)}: {count}' for map_type, count in map_counts.items())
        else:
            msg += "\n" + tr("Nothing new to connect: the textures are already hooked up, no matching textures were found next to the albedo textures, or there is no Principled BSDF.")
        return self.finish(msg)


# Merge Duplicate Materials operator

class MergeDuplicateMaterials(MatBatchOperator, bpy.types.Operator):
    """Finds materials in the selected objects that are identical in content - same settings, same nodes, same values, same connections and same texture pixels - and merges them into one. Names are ignored, so 'Brick' and 'Brick.001' are only merged if they really are the same, while identical materials with unrelated names are merged too. Every user of a duplicate in this Blender file is switched to the kept material, and material slots that end up holding the same material are collapsed into one"""
    bl_idname = "material.merge_duplicate_materials"
    bl_label = "Merge Duplicate Materials"

    MAX_POPUP_LINES = 15

    def execute(self, context):
        materials = get_selected_materials(context, require_nodes=False)
        if len(materials) == 0:
            return self.error(NO_MATERIALS_MSG)

        # Textures are compared by their pixels, so duplicated image datablocks don't keep materials apart
        images = set()
        for material in materials:
            if material.node_tree is not None:
                for node in material.node_tree.nodes:
                    image = getattr(node, "image", None)
                    if image is not None:
                        images.add(image)
        image_keys = build_image_content_keys(images)

        # Group the materials by content
        groups = {}
        for material in materials:
            fingerprint = get_material_fingerprint(material, image_keys)
            if fingerprint is not None:
                groups.setdefault(fingerprint, []).append(material)

        def keeper_priority(material):
            # Prefer names without a ".001" style suffix, then shorter names
            return (re.search(r"\.\d{3,}$", material.name) is not None, len(material.name), material.name)

        num_merged = 0
        lines = []
        kept_materials = set()
        for group in groups.values():
            if len(group) < 2:
                continue

            keeper = min(group, key=keeper_priority)
            kept_materials.add(keeper)
            removed_names = []
            for duplicate in group:
                if duplicate == keeper:
                    continue
                removed_names.append(duplicate.name)
                # Switch every user in this Blender file (material slots of all objects, in all scenes) to the kept material
                duplicate.user_remap(keeper)
                bpy.data.materials.remove(duplicate)
                num_merged += 1
            lines.append(f'{keeper.name}  <-  {format_name_list(removed_names)}')

        if num_merged == 0:
            return self.finish('No duplicates found among {count} material(s).', count=len(materials))

        # After merging, an object can have several slots that hold the same material. Those are collapsed into one,
        # on every mesh in this Blender file that uses a kept material. Face data can't be changed in Edit mode
        was_in_edit_mode = context.mode == 'EDIT_MESH'
        if was_in_edit_mode:
            bpy.ops.object.mode_set(mode='OBJECT')

        mesh_users = {}
        for obj in bpy.data.objects:
            if obj.type == "MESH" and obj.data.library is None:
                mesh_users.setdefault(obj.data, []).append(obj)

        num_slots_removed = 0
        num_meshes_collapsed = 0
        for mesh, users in mesh_users.items():
            if not any(slot.material in kept_materials for obj in users for slot in obj.material_slots):
                continue
            removed = collapse_duplicate_slots(mesh, users, kept_materials)
            if removed > 0:
                num_slots_removed += removed
                num_meshes_collapsed += 1

        if was_in_edit_mode:
            bpy.ops.object.mode_set(mode='EDIT')

        summary = tr('Merged {count} duplicate material(s) into {kept} material(s).', count=num_merged, kept=len(lines))
        if num_slots_removed > 0:
            summary += "\n" + tr('Collapsed {count} duplicate material slot(s) on {meshes} mesh(es).', count=num_slots_removed, meshes=num_meshes_collapsed)
        self.report({'INFO'}, summary.replace("\n", " "))
        message = summary + "\n\n" + "\n".join(sorted(lines)[:self.MAX_POPUP_LINES])
        if len(lines) > self.MAX_POPUP_LINES:
            message += "\n" + tr('... and {count} more.', count=len(lines) - self.MAX_POPUP_LINES)
        display_msg_box(message, 'Merge Duplicate Materials', 'INFO')
        return {'FINISHED'}

# End classes


def material_menu_func(self, context):
    '''Adds entries to the Material Specials menu - the small down arrow button next to the material slot list'''
    self.layout.separator()
    self.layout.operator(AuditMaterials.bl_idname, icon='VIEWZOOM')
    self.layout.operator(MergeDuplicateMaterials.bl_idname, icon='AUTOMERGE_ON')


def imageeditor_menu_func(self, context):
    self.layout.operator(FindActiveFaceTexture.bl_idname)
    self.layout.operator(CopyActiveFaceTexture.bl_idname)
    self.layout.operator(PasteActiveFaceTexture.bl_idname)
    self.layout.operator(RenameTexturesByHash.bl_idname)
    self.layout.operator(CopyTexToMatName.bl_idname)
    
# MATERIALS PANEL


class MaterialBatchToolsPanel(bpy.types.Panel):
    bl_label = 'Material Batch Tools'
    bl_idname = "MATERIAL_PT_matbatchtools"
    bl_space_type = 'PROPERTIES'
    bl_region_type = 'WINDOW'
    bl_context = 'material'

    @ classmethod
    def poll(cls, context):
        return (context.object != None)

    def draw(self, context):
        # Everything is drawn by the sub-panels below
        pass

class MaterialBatchToolsSubPanel_Nodes(bpy.types.Panel):
    bl_parent_id = "MATERIAL_PT_matbatchtools"
    bl_label = 'Nodes'
    bl_idname = "MATERIAL_PT_matbatchtools_nodes"
    bl_space_type = 'PROPERTIES'
    bl_region_type = 'WINDOW'
    bl_options = {"DEFAULT_CLOSED"}
    bl_context = 'material'

    @ classmethod
    def poll(cls, context):
        return (context.object != None)

    def draw(self, context):
        layout = self.layout

        # Node Unify UI
        boxUnify = layout.box()
        boxUnify.label(text="Node Unify")
        rowUnify1 = boxUnify.row()
        rowUnify1.label(text=iface_("Saved Node:") + " " + iface_(bpy.context.scene.MatBatchProperties.SavedNodeType), translate=False)
        rowUnify2 = boxUnify.row()
        rowUnify3 = boxUnify.row()
        rowUnify4 = boxUnify.row()

        rowUnify2.prop(
            bpy.context.scene.MatBatchProperties, "UnifyFilterLabel")
        rowUnify3.operator("material.set_as_template_node")
        rowUnify4.operator("material.unify_node_settings")
        rowUnify4.enabled = (
            bpy.context.scene.MatBatchProperties.SavedNodeName != "")

        layout.separator()

        # Bake Target Node UI
        boxBakeTarget = layout.box()
        boxBakeTarget.label(text="Bake Target Node")

        rowBakeTarget0 = boxBakeTarget.row()
        rowBakeTarget1 = boxBakeTarget.row()
        rowBakeTarget2 = boxBakeTarget.row()

        rowBakeTarget0.operator("material.copy_bake_target")
        rowBakeTarget0.operator("material.paste_bake_target")
        rowBakeTarget1.operator("material.delete_bake_target")
        rowBakeTarget2.prop(
            bpy.context.scene.MatBatchProperties, "BakeTargetNodeColorEnable")
        rowBakeTarget2.prop(
            bpy.context.scene.MatBatchProperties, "BakeTargetNodeColor")

        layout.separator()

        # Material Template UI
        boxTemplate = layout.box()
        boxTemplate.label(text="Material Templates")
        rowSwitchShader1 = boxTemplate.row()
        rowSwitchShader2 = boxTemplate.row()
        rowTemplate1 = boxTemplate.row()
        colCustomTemplate = boxTemplate.column()
        rowTemplate2 = boxTemplate.row()
        rowTemplate3 = boxTemplate.row()

        rowSwitchShader1.prop(
            bpy.context.scene.MatBatchProperties, "SwitchShaderTarget")
        rowSwitchShader2.operator("material.switch_shader")

        rowTemplate1.prop(bpy.context.scene.MatBatchProperties, "Template")

        # The custom template's material picker is only shown while the Custom Template option is selected
        if bpy.context.scene.MatBatchProperties.Template == "CUSTOM":
            colCustomTemplate.prop(
                bpy.context.scene.MatBatchProperties, "CustomTemplateMaterial")
            colCustomTemplate.operator("material.set_custom_template")
        rowTemplate2.prop(bpy.context.scene.MatBatchProperties, "SkipTexture")
        rowTemplate3.operator("material.apply_mat_template")

        layout.separator()

        # Texture Set UI
        boxTextureSet = layout.box()
        boxTextureSet.label(text="Texture Sets")
        boxTextureSet.operator("material.hookup_texture_set")

class MaterialBatchToolsSubPanel_Transparency(bpy.types.Panel):
    bl_parent_id = "MATERIAL_PT_matbatchtools"
    bl_label = 'Transparency & Backface Culling'
    bl_idname = "MATERIAL_PT_matbatchtools_transparency"
    bl_space_type = 'PROPERTIES'
    bl_region_type = 'WINDOW'
    bl_options = {"DEFAULT_CLOSED"}
    bl_context = 'material'

    @ classmethod
    def poll(cls, context):
        return (context.object != None)

    def draw(self, context):
        layout = self.layout

        # Transparency UI
        boxTransparency = layout.box()
        boxTransparency.label(text="Transparency")
        rowTransparency1 = boxTransparency.row()
        rowTransparency2 = boxTransparency.row()
        rowTransparency3 = boxTransparency.row()
        rowTransparency4 = boxTransparency.row()
        rowTransparency1.prop(
            bpy.context.scene.MatBatchProperties, "AlphaBlendMode")
        rowTransparency2.prop(bpy.context.scene.MatBatchProperties,
                              "AlphaBlendFilter")
        rowTransparency3.prop(bpy.context.scene.MatBatchProperties,
                              "AlphaThreshold")
        rowTransparency3.enabled = (
            bpy.context.scene.MatBatchProperties.AlphaBlendMode == "CLIP")
        rowTransparency4.operator("material.set_blend_mode")

        # Backface Culling UI
        boxBackfaceCulling = layout.box()
        boxBackfaceCulling.label(text="Backface Culling")
        rowBackfaceCulling1 = boxBackfaceCulling.row()
        rowBackfaceCulling2 = boxBackfaceCulling.row()
        rowBackfaceCulling3 = boxBackfaceCulling.row()
        rowBackfaceCulling4 = boxBackfaceCulling.row()
        rowBackfaceCulling1.prop(
            bpy.context.scene.MatBatchProperties, "BackfaceCamera")
        rowBackfaceCulling2.prop(bpy.context.scene.MatBatchProperties,
                              "BackfaceShadow")
        rowBackfaceCulling3.prop(bpy.context.scene.MatBatchProperties,
                              "BackfaceLightProbe")
        rowBackfaceCulling4.operator("material.update_backface_culling")

class MaterialBatchToolsSubPanel_UV_VC(bpy.types.Panel):
    bl_parent_id = "MATERIAL_PT_matbatchtools"
    bl_label = 'UV & Vertex Colors'
    bl_idname = "MATERIAL_PT_matbatchtools_uv_vc"
    bl_space_type = 'PROPERTIES'
    bl_region_type = 'WINDOW'
    bl_options = {"DEFAULT_CLOSED"}
    bl_context = 'material'

    @ classmethod
    def poll(cls, context):
        return (context.object != None)

    def draw(self, context):
        layout = self.layout

        # UV Map Node UI
        boxUVMap1 = layout.box()
        rowUVMap1 = boxUVMap1.row()
        rowUVMap2 = boxUVMap1.row()
        rowUVMap3 = boxUVMap1.row()

        rowUVMap1.prop(bpy.context.scene.MatBatchProperties,
                       "UVMapNodeTarget")
        rowUVMap2.prop(bpy.context.scene.MatBatchProperties,
                       "UVMapNodeExtensionFilter")
        rowUVMap3.operator("material.assign_uv_map_node")

        boxUVMap2 = boxUVMap1.box()
        rowUVMap4 = boxUVMap2.row()
        rowUVMap5 = boxUVMap2.row()
        rowUVMap6 = boxUVMap2.row()

        # UV Slot UI
        rowUVMap4.prop(bpy.context.scene.MatBatchProperties, "UVSlotIndex")
        rowUVMap5.operator("object.overwrite_uv_slot_name")
        rowUVMap6.operator("object.set_uv_slot_as_active")\

        layout.separator()

        # Vertex Colors UI
        boxVertexColors = layout.box()
        boxVertexColors.label(text="Vertex Colors")
        rowVertexColors1 = boxVertexColors.row()
        rowVertexColors2 = boxVertexColors.row()
        rowVertexColors3 = boxVertexColors.row()
        rowVertexColors4 = boxVertexColors.row()

        rowVertexColors1.prop(bpy.context.scene.MatBatchProperties, "VCName")
        rowVertexColors2.prop(bpy.context.scene.MatBatchProperties, "VCIndex")
        rowVertexColors3.operator("material.assign_vc_to_nodes")
        rowVertexColors4.operator("object.rename_vertex_color")

        # Sub-box for the operators that use the Domain and Data Type settings
        boxVCType = boxVertexColors.box()
        rowVCType1 = boxVCType.row()
        rowVCType2 = boxVCType.row()
        rowVCType3 = boxVCType.row()
        rowVCType4 = boxVCType.row()

        rowVCType1.prop(bpy.context.scene.MatBatchProperties, "VCConvertDomain")
        rowVCType2.prop(bpy.context.scene.MatBatchProperties, "VCConvertDataType")
        rowVCType3.operator("object.create_vertex_color_layers")
        rowVCType4.operator("object.convert_vertex_color")

class MaterialBatchToolsSubPanel_Isolate(bpy.types.Panel):
    bl_parent_id = "MATERIAL_PT_matbatchtools"
    bl_label = 'Isolate'
    bl_idname = "MATERIAL_PT_matbatchtools_isolate"
    bl_space_type = 'PROPERTIES'
    bl_region_type = 'WINDOW'
    bl_options = {"DEFAULT_CLOSED"}
    bl_context = 'material'

    @ classmethod
    def poll(cls, context):
        return (context.object != None)

    def draw(self, context):
        layout = self.layout

        # UV Map Node UI
        boxIsolate = layout.box()
        rowIsolate1 = boxIsolate.row()
        rowIsolate2 = boxIsolate.row()
        rowIsolate3 = boxIsolate.row()

        rowIsolate1.prop(bpy.context.scene.MatBatchProperties, "IsolateCollection")
        rowIsolate2.prop(bpy.context.scene.MatBatchProperties, "IsolateTrait")
        rowIsolate3.operator("material.isolate_by_trait")


# End of classes


classes = (
    MatBatchProperties,
    CopyBakeTargetNode,
    PasteBakeTargetNode,
    DeleteBakeTargetNode,
    AssignUVMapNode,
    OverwriteUVSlotName,
    SetUVSlotAsActive,
    AssignVCToNodes,
    CreateVertexColorLayers,
    RenameVertexColorSlot,
    ConvertVertexColor,
    SetBlendMode,
    SetAsTemplateNode,
    UnifyNodeSettings,
    SwitchShader,
    ApplyMatTemplate,
    SetCustomTemplate,
    FindActiveFaceTexture,
    CopyActiveFaceTexture,
    PasteActiveFaceTexture,
    CopyTexToMatName,
    IsolateByMatTrait,
    UpdateBackfaceCulling,
    RenameTexturesByHash,
    AuditMaterials,
    HookupTextureSet,
    MergeDuplicateMaterials,
    MaterialBatchToolsPanel,
    MaterialBatchToolsSubPanel_Nodes,
    MaterialBatchToolsSubPanel_UV_VC,
    MaterialBatchToolsSubPanel_Transparency,
    MaterialBatchToolsSubPanel_Isolate
)


def register():
    translations.register(__name__)
    for cls in classes:
        bpy.utils.register_class(cls)

    bpy.types.Scene.MatBatchProperties = bpy.props.PointerProperty(
        type=MatBatchProperties)

    bpy.types.IMAGE_MT_image.append(imageeditor_menu_func)
    bpy.types.MATERIAL_MT_context_menu.append(material_menu_func)


def unregister():
    for cls in classes:
        bpy.utils.unregister_class(cls)

    del bpy.types.Scene.MatBatchProperties

    bpy.types.IMAGE_MT_image.remove(imageeditor_menu_func)
    bpy.types.MATERIAL_MT_context_menu.remove(material_menu_func)
    translations.unregister(__name__)


if __name__ == "__main__":
    register()
