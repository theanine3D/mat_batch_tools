"""German (de_DE) translations of Material Batch Tools. Keys are the English text used in the add-on.
Text in {braces} is filled in by the add-on and must be kept as is."""

TRANSLATIONS = {
    'There are no valid materials in the selected objects':
        'In den ausgewählten Objekten gibt es keine gültigen Materialien',
    'Info':
        'Info',
    'Normal':
        'Normalen',
    'Roughness':
        'Rauheit',
    'Metallic':
        'Metallisch',
    'Ambient Occlusion':
        'Ambient Occlusion',
    'Copy the currently active Image Texture node and set it as a preset for baking.':
        'Kopiert den aktiven Bildtextur-Knoten und legt ihn als Vorlage zum Backen fest.',
    'Copy':
        'Kopieren',
    'Paste the Bake Target Node in all materials in selected objects, using the node settings previously copied with Copy button':
        'Fügt den Bake-Ziel-Knoten in alle Materialien der ausgewählten Objekte ein, mit den zuvor über die Schaltfläche „Kopieren“ kopierten Knoteneinstellungen',
    'Paste':
        'Einfügen',
    'Delete the Bake Target Node, if present, in all materials in selected objects':
        'Löscht den Bake-Ziel-Knoten, falls vorhanden, in allen Materialien der ausgewählten Objekte',
    'Delete':
        'Löschen',
    'Assign a UV Map node to any Image Texture that satisfies the entered Filter, in all materials in selected objects':
        'Weist jeder Bildtextur, die dem eingegebenen Filter entspricht, einen UV-Map-Knoten zu, in allen Materialien der ausgewählten Objekte',
    'Assign UV Map Node':
        'UV-Map-Knoten zuweisen',
    "Using the specified UV Map name above, this button will overwrite the name of the UV Map in the specified UV slot, in all selected objects. If UV Map slot doesn't exist, a new UV Map will be created with that name":
        'Überschreibt mit dem oben angegebenen UV-Map-Namen den Namen der UV-Map im gewählten UV-Slot, in allen ausgewählten Objekten. Existiert der UV-Slot nicht, wird eine neue UV-Map mit diesem Namen erstellt',
    'Overwrite UV Slot Name':
        'UV-Slot-Namen überschreiben',
    "Sets the currently selected UV Slot above as the 'active' slot in all selected objects. Does not modify the UV map name":
        'Setzt den oben gewählten UV-Slot in allen ausgewählten Objekten als „aktiven“ Slot. Der Name der UV-Map wird nicht geändert',
    'Set UV Slot as Active':
        'UV-Slot als aktiv setzen',
    'Assign the Vertex Color name above to all Color Attribute nodes, in all materials in selected objects':
        'Weist den oben angegebenen Punktfarben-Namen allen Farbattribut-Knoten zu, in allen Materialien der ausgewählten Objekte',
    'Assign Name to Color Nodes':
        'Namen den Farbknoten zuweisen',
    "Rename the selected Vertex Color slot in all selected objects, using the name specified above. Objects that don't have that slot are skipped":
        'Benennt den gewählten Punktfarben-Slot in allen ausgewählten Objekten mit dem oben angegebenen Namen um. Objekte ohne diesen Slot werden übersprungen',
    'Rename Vertex Color Slot':
        'Punktfarben-Slot umbenennen',
    'Ensures every selected object has at least as many Vertex Color slots as the slot number selected above, creating placeholder layers where needed. New layers use the Domain and Data Type chosen below':
        'Stellt sicher, dass jedes ausgewählte Objekt mindestens so viele Punktfarben-Slots hat wie die oben gewählte Slot-Nummer, und erstellt bei Bedarf Platzhalter-Ebenen. Neue Ebenen verwenden den unten gewählten Wirkungsraum und Datentyp',
    'Create Vertex Color Layer(s)':
        'Punktfarben-Ebene(n) erstellen',
    "Converts the selected Color Attribute slot in all selected objects to the Domain and Data Type chosen above. Slots that already match are skipped, as are objects that don't have the selected slot":
        'Konvertiert den gewählten Farbattribut-Slot in allen ausgewählten Objekten in den oben gewählten Wirkungsraum und Datentyp. Bereits passende Slots werden übersprungen, ebenso Objekte ohne den gewählten Slot',
    'Convert Vertex Color Slot':
        'Punktfarben-Slot konvertieren',
    'Applies the currently selected Blend Mode above to all materials, in all selected objects, by setting their Render Method and alpha nodes':
        'Wendet den oben gewählten Mischmodus auf alle Materialien der ausgewählten Objekte an, indem deren Render Method und Alpha-Knoten gesetzt werden',
    'Set Blend Mode':
        'Mischmodus setzen',
    'Stores the currently active, selected node as a template':
        'Speichert den aktiven, ausgewählten Knoten als Vorlage',
    'Set as Template Node':
        'Als Vorlagenknoten setzen',
    "Searches for all nodes of the same type, in all materials on selected objects, and copies the template node's settings into those other nodes' settings. The original template node is not modified and must still exist":
        'Sucht in allen Materialien der ausgewählten Objekte alle Knoten desselben Typs und kopiert die Einstellungen des Vorlagenknotens in diese Knoten. Der ursprüngliche Vorlagenknoten wird nicht verändert und muss weiterhin existieren',
    'Unify Node Settings':
        'Knoteneinstellungen vereinheitlichen',
    'Finds all Principled BSDF or Emission shader nodes, in all materials in all selected objects, and switches them to the shader selected above':
        'Sucht alle Principled-BSDF- oder Emission-Shader-Knoten in allen Materialien der ausgewählten Objekte und wechselt sie zum oben gewählten Shader',
    'Switch Shader':
        'Shader wechseln',
    'Applies the selected material template, to all materials in all selected objects, while attempting to retain the albedo image texture if one exists':
        'Wendet die gewählte Materialvorlage auf alle Materialien der ausgewählten Objekte an und versucht dabei, die Albedo-Bildtextur zu behalten, falls vorhanden',
    'Apply Material Template':
        'Materialvorlage anwenden',
    "Sets the active material as the Custom Template. Its node setup can then be applied to other materials with the 'Custom Template' option":
        'Setzt das aktive Material als benutzerdefinierte Vorlage. Sein Knotenaufbau kann dann mit der Option „Benutzerdefinierte Vorlage“ auf andere Materialien angewendet werden',
    'Set Active Material as Template':
        'Aktives Material als Vorlage setzen',
    'Finds the diffuse texture assigned to the current active face, and selects it in the Image Editor':
        'Findet die Diffus-Textur der aktiven Fläche und wählt sie im Bildeditor aus',
    'Find Active Face Texture':
        'Textur der aktiven Fläche finden',
    "Copies the diffuse texture assigned to the current active face, and stores it for pasting in another face's material":
        'Kopiert die Diffus-Textur der aktiven Fläche und speichert sie zum Einfügen in das Material einer anderen Fläche',
    'Copy Active Face Texture':
        'Textur der aktiven Fläche kopieren',
    "Pastes the previously copied diffuse texture into the selected, active face's active material":
        'Fügt die zuvor kopierte Diffus-Textur in das aktive Material der ausgewählten, aktiven Fläche ein',
    'Paste Active Face Texture':
        'Textur der aktiven Fläche einfügen',
    "Finds the diffuse texture of every material in the selected objects, and renames the material to the texture's name (minus the file extension). Materials that share a diffuse texture but differ in other ways are numbered (_2, _3, etc). Exact duplicates are replaced by the material that already has the name":
        'Findet die Diffus-Textur jedes Materials in den ausgewählten Objekten und benennt das Material nach dem Namen der Textur um (ohne Dateiendung). Materialien mit derselben Diffus-Textur, die sich sonst unterscheiden, werden nummeriert (_2, _3 usw.). Exakte Duplikate werden durch das Material ersetzt, das den Namen bereits trägt',
    'Copy Diffuse Texture to Material Name':
        'Diffus-Textur in Materialnamen kopieren',
    'Searches any currently selected meshes for assigned materials with a specific trait, and isolates those polygons into a separate object (and optionally, a dedicated collection)':
        'Durchsucht die ausgewählten Meshes nach zugewiesenen Materialien mit einer bestimmten Eigenschaft und trennt die betroffenen Polygone in ein separates Objekt ab (optional in eine eigene Sammlung)',
    'Isolate by Material Trait':
        'Nach Materialeigenschaft isolieren',
    'Updates the backface culling settings in all materials in all selected objects, based on the settings above':
        'Aktualisiert die Backface-Culling-Einstellungen in allen Materialien der ausgewählten Objekte anhand der obigen Einstellungen',
    'Update Backface Culling':
        'Backface Culling aktualisieren',
    'Rename ALL textures in this Blender file by generating a unique MD5-generated hash for each texture':
        'Benennt ALLE Texturen in dieser Blender-Datei um, indem für jede Textur ein eindeutiger MD5-Hash erzeugt wird',
    'Rename All Textures by Hash':
        'Alle Texturen per Hash umbenennen',
    "Checks all materials in all selected objects for common problems: missing images, UV map or color attribute names that don't exist on the object, no Material Output, and empty material slots. Nothing is modified. The full report is written to a text in the Text Editor":
        'Prüft alle Materialien der ausgewählten Objekte auf häufige Probleme: fehlende Bilder, UV-Map- oder Farbattribut-Namen, die am Objekt nicht existieren, fehlende Material-Ausgabe und leere Materialslots. Es wird nichts verändert. Der vollständige Bericht wird als Text in den Texteditor geschrieben',
    'Audit Materials':
        'Materialien prüfen',
    "Finds the normal, roughness, metallic and ambient occlusion textures that belong to each material's albedo texture (by filename, e.g. brick_n, brick_r, brick_m, brick_ao) and connects them to the Principled BSDF, in all materials in all selected objects. Inputs that are already connected are left alone":
        'Findet die Normal-, Rauheits-, Metallisch- und Ambient-Occlusion-Texturen, die zur Albedo-Textur jedes Materials gehören (anhand des Dateinamens, z. B. brick_n, brick_r, brick_m, brick_ao), und verbindet sie mit dem Principled BSDF, in allen Materialien der ausgewählten Objekte. Bereits verbundene Eingänge bleiben unverändert',
    'Hook Up Texture Sets':
        'Textursets anschließen',
    "Finds materials in the selected objects that are identical in content - same settings, same nodes, same values, same connections and same texture pixels - and merges them into one. Names are ignored, so 'Brick' and 'Brick.001' are only merged if they really are the same, while identical materials with unrelated names are merged too. Every user of a duplicate in this Blender file is switched to the kept material, and material slots that end up holding the same material are collapsed into one":
        'Findet Materialien in den ausgewählten Objekten mit identischem Inhalt – gleiche Einstellungen, Knoten, Werte, Verbindungen und Texturpixel – und führt sie zu einem zusammen. Namen werden ignoriert: „Brick“ und „Brick.001“ werden nur zusammengeführt, wenn sie wirklich gleich sind, identische Materialien mit unterschiedlichen Namen dagegen auch. Alle Nutzer eines Duplikats in dieser Blender-Datei werden auf das behaltene Material umgestellt, und Materialslots mit demselben Material werden zu einem zusammengefasst',
    'Merge Duplicate Materials':
        'Doppelte Materialien zusammenführen',
    'Material Batch Tools':
        'Material Batch Tools',
    'Nodes':
        'Knoten',
    'Transparency & Backface Culling':
        'Transparenz & Backface Culling',
    'UV & Vertex Colors':
        'UV & Punktfarben',
    'Isolate':
        'Isolieren',
    'Enable':
        'Aktivieren',
    'Enable or disable the optional color decoration for the Bake Target Node':
        'Aktiviert oder deaktiviert die optionale Farbmarkierung für den Bake-Ziel-Knoten',
    'Color':
        'Farbe',
    'Color to use for the Bake Target Node. This is purely cosmetic - it just makes the node easier to find':
        'Farbe für den Bake-Ziel-Knoten. Rein kosmetisch – der Knoten ist damit nur leichter zu finden',
    'UV Map':
        'UV-Map',
    'Name of the UV map to set in the UV Map node':
        'Name der UV-Map, die im UV-Map-Knoten gesetzt wird',
    'Filter':
        'Filter',
    'Only the Image Texture nodes that are set to this file format will be modified':
        'Nur Bildtextur-Knoten mit diesem Dateiformat werden geändert',
    'UV Slot':
        'UV-Slot',
    'The UV Slot that will be modified by the buttons below':
        'Der UV-Slot, der von den Schaltflächen unten geändert wird',
    'UV Slot 1':
        'UV-Slot 1',
    'The first UV slot in the object mesh(es)':
        'Der erste UV-Slot im Objekt-Mesh bzw. in den Objekt-Meshes',
    'UV Slot 2':
        'UV-Slot 2',
    'The second UV slot in the object mesh(es)':
        'Der zweite UV-Slot im Objekt-Mesh bzw. in den Objekt-Meshes',
    'Name':
        'Name',
    'Name to set in the selected Vertex Color slot':
        'Name, der im gewählten Punktfarben-Slot gesetzt wird',
    'Slot':
        'Slot',
    'The Vertex Color slot (color attribute layer) that will be modified by the buttons below. Slot 1 is the first layer in the mesh':
        'Der Punktfarben-Slot (Farbattribut-Ebene), der von den Schaltflächen unten geändert wird. Slot 1 ist die erste Ebene im Mesh',
    'Domain':
        'Wirkungsraum',
    "The domain that the 'Convert Vertex Color Slot' button will convert the selected slot to":
        'Der Wirkungsraum, in den die Schaltfläche „Punktfarben-Slot konvertieren“ den gewählten Slot konvertiert',
    'Vertex':
        'Punkt',
    'One color per vertex':
        'Eine Farbe pro Punkt',
    'Face Corner':
        'Face Corner',
    'One color per face corner, allowing hard color splits between faces':
        'Eine Farbe pro Flächenecke, wodurch harte Farbübergänge zwischen Flächen möglich sind',
    'Data Type':
        'Datentyp',
    "The data type that the 'Convert Vertex Color Slot' button will convert the selected slot to":
        'Der Datentyp, in den die Schaltfläche „Punktfarben-Slot konvertieren“ den gewählten Slot konvertiert',
    '32-bit floating point color per channel - recommended for baked HDR light':
        '32-Bit-Gleitkommafarbe pro Kanal – empfohlen für gebackenes HDR-Licht',
    'Byte Color':
        'Byte Farbe',
    '8-bit integer color per channel - the most common format for game engines':
        '8-Bit-Ganzzahlfarbe pro Kanal – das gängigste Format für Game-Engines',
    'Blend Mode':
        'Mischmodus',
    "The blend mode to set in the material(s). Alpha Blend uses the 'Blended' Render Method. Opaque and Alpha Clip use 'Dithered'":
        'Der Mischmodus, der in den Materialien gesetzt wird. Alpha Blend verwendet die Render Method „Blended“, Deckend und Alpha Clip verwenden „Dithered“',
    'Opaque':
        'Deckend',
    "No transparency. Any Principled BSDF 'Alpha' input connection will be removed (value reset to 1.0), and any Mix Shader + Transparent BSDF setup will be collapsed into a direct shader connection":
        'Keine Transparenz. Jede Verbindung zum Eingang „Alpha“ des Principled BSDF wird entfernt (Wert auf 1,0 zurückgesetzt), und jeder Aufbau aus Shader mischen + Transparent BSDF wird zu einer direkten Shader-Verbindung zusammengefasst',
    'Alpha Clip':
        'Alpha Clip',
    'Pixels will be either 100 percent transparent or 100 percent opaque':
        'Pixel sind entweder zu 100 Prozent transparent oder zu 100 Prozent deckend',
    'Alpha Blend':
        'Alpha Blend',
    'Pixels will be anywhere between 0 to 100 percent transparent':
        'Pixel können zwischen 0 und 100 Prozent transparent sein',
    'Only materials that satisfy this filter will be modified':
        'Nur Materialien, die diesen Filter erfüllen, werden geändert',
    'None':
        'Keine',
    'No filter. All materials will be modified':
        'Kein Filter. Alle Materialien werden geändert',
    'Principled BSDF Alpha':
        'Principled BSDF Alpha',
    'There must be a Principled node in the material, and its "Alpha" input is either connected to another node or is less than 1.000':
        'Das Material muss einen Principled-Knoten enthalten, dessen Eingang „Alpha“ entweder mit einem anderen Knoten verbunden oder kleiner als 1,000 ist',
    'Transparent BSDF':
        'Transparent BSDF',
    'There must be at least one Transparent BSDF in the material':
        'Das Material muss mindestens einen Transparent BSDF enthalten',
    'Clip Threshold':
        'Clip-Schwellenwert',
    'This setting is used only by Alpha Clip':
        'Diese Einstellung wird nur von Alpha Clip verwendet',
    'Copied Node':
        'Kopierter Knoten',
    'The name of the node from which settings were copied':
        'Der Name des Knotens, dessen Einstellungen kopiert wurden',
    'Copied Node Type':
        'Typ des kopierten Knotens',
    'The type of the node from which settings were copied':
        'Der Typ des Knotens, dessen Einstellungen kopiert wurden',
    'Copied Node Material':
        'Material des kopierten Knotens',
    'The name of the material containing the node from which settings were copied':
        'Der Name des Materials mit dem Knoten, dessen Einstellungen kopiert wurden',
    'Label Filter':
        'Beschriftungsfilter',
    'If specified, the Unify button will only affect any nodes that have this custom label. Case sensitive! Leave blank if you want to alter ALL nodes of the same type as the template node':
        'Wenn angegeben, wirkt die Schaltfläche „Vereinheitlichen“ nur auf Knoten mit dieser Beschriftung. Groß-/Kleinschreibung beachten! Leer lassen, um ALLE Knoten desselben Typs wie der Vorlagenknoten zu ändern',
    'Shader':
        'Shader',
    'The shader to switch in all materials in all selected objects to. For example, if you select Principled, any Emission nodes will be switched to Principled':
        'Der Shader, zu dem in allen Materialien der ausgewählten Objekte gewechselt wird. Wählst du z. B. Principled, werden alle Emission-Knoten zu Principled gewechselt',
    'Emission':
        'Emission',
    'Fullbright / shadeless shader - not affected by scene lighting':
        'Vollhell / schattenlos – nicht von der Szenenbeleuchtung beeinflusst',
    'Principled BSDF':
        'Principled BSDF',
    'Standard shader in Blender, affected by scene lighting':
        'Standard-Shader in Blender, von der Szenenbeleuchtung beeinflusst',
    'Copied Texture Name':
        'Name der kopierten Textur',
    'The name of the active image texture copied from a selected face':
        'Der Name der aktiven Bildtextur, die von einer ausgewählten Fläche kopiert wurde',
    'Template':
        'Vorlage',
    'The node graph template to apply to all materials in all selected objects':
        'Die Knotenvorlage, die auf alle Materialien der ausgewählten Objekte angewendet wird',
    'Emissive + Color + Texture':
        'Emissiv + Farbe + Textur',
    'Blends vertex color onto texture, if one exists':
        'Mischt die Punktfarbe auf die Textur, falls vorhanden',
    'Emissive + Color':
        'Emissiv + Farbe',
    'Ignores image textures completely':
        'Ignoriert Bildtexturen vollständig',
    'Alpha Clip + Color + Texture':
        'Alpha Clip + Farbe + Textur',
    'Transparency via alpha clip, and emission':
        'Transparenz per Alpha Clip, plus Emission',
    'Additive + Color + Texture':
        'Additiv + Farbe + Textur',
    'Combines transparency and emission for an additive effect':
        'Kombiniert Transparenz und Emission für einen additiven Effekt',
    'Additive + Color':
        'Additiv + Farbe',
    'Principled + Texture':
        'Principled + Textur',
    'Principled shading, with texture':
        'Principled-Shading mit Textur',
    'Principled + Color':
        'Principled + Farbe',
    'Principled shading, with vertex color':
        'Principled-Shading mit Punktfarbe',
    'HDR Lightmap':
        'HDR-Lightmap',
    "Emissive but with an HDR lightmap applied for baked lighting. Your HDR's UV map must be named 'lightmap', and your HDR's filename must contain either 'light_', '.hdr' or '.exr' to be detected automatically":
        'Emissiv, aber mit einer HDR-Lightmap für gebackenes Licht. Die UV-Map deiner HDR muss „lightmap“ heißen, und ihr Dateiname muss „light_“, „.hdr“ oder „.exr“ enthalten, damit sie automatisch erkannt wird',
    'HDR Lightmap with Alpha':
        'HDR-Lightmap mit Alpha',
    "Same as the HDR Lightmap template, but with transparency, using the diffuse/albedo texture's alpha channel":
        'Wie die Vorlage HDR-Lightmap, aber mit Transparenz über den Alphakanal der Diffus-/Albedo-Textur',
    'Mirror UV':
        'UV spiegeln',
    'Mirroring / ping pong effect applied to any UV Maps, on both X and Y axis':
        'Spiegel-/Ping-Pong-Effekt auf alle UV-Maps, auf X- und Y-Achse',
    'Unmirror UV':
        'UV-Spiegelung entfernen',
    'Removes the mirror / ping pong effect from any UV Maps, on both X and Y axis':
        'Entfernt den Spiegel-/Ping-Pong-Effekt von allen UV-Maps, auf X- und Y-Achse',
    'Custom Template':
        'Benutzerdefinierte Vorlage',
    "Copies the node graph of the material chosen below onto the other materials, while keeping each material's own diffuse/albedo texture":
        'Kopiert den Knotenbaum des unten gewählten Materials auf die anderen Materialien, wobei jedes Material seine eigene Diffus-/Albedo-Textur behält',
    "The material whose node graph is used by the 'Custom Template' option. The diffuse/albedo texture slot is detected automatically, or you can mark it yourself by giving an Image Texture node the label 'Albedo'. Later changes to this material are picked up the next time the template is applied":
        'Das Material, dessen Knotenbaum von der Option „Benutzerdefinierte Vorlage“ verwendet wird. Der Slot für die Diffus-/Albedo-Textur wird automatisch erkannt, oder du markierst ihn selbst, indem du einem Bildtextur-Knoten die Beschriftung „Albedo“ gibst. Spätere Änderungen an diesem Material werden beim nächsten Anwenden der Vorlage übernommen',
    'Skip Texture':
        'Textur überspringen',
    'Any texture containing this string in its filename will NOT be assigned in any image texture when applying a material template (optional - leave blank if unneeded)':
        'Jede Textur, deren Dateiname diese Zeichenfolge enthält, wird beim Anwenden einer Materialvorlage NICHT in Bildtexturen zugewiesen (optional – leer lassen, wenn nicht benötigt)',
    'Camera':
        'Kamera',
    'Affects whether backface culling is enabled for the active camera':
        'Legt fest, ob Backface Culling für die aktive Kamera aktiviert ist',
    'Shadow':
        'Schatten',
    'Affects whether backface culling is enabled for shadows':
        'Legt fest, ob Backface Culling für Schatten aktiviert ist',
    'Light Probe Volume':
        'Light Probe Volume',
    'Affects whether backface culling is enabled for light probe volume capture':
        'Legt fest, ob Backface Culling bei der Erfassung von Light-Probe-Volumes aktiviert ist',
    'Isolate to Collection':
        'In Sammlung isolieren',
    'If enabled, any isolated meshes are moved to a separate collection for easier finding':
        'Wenn aktiviert, werden isolierte Meshes zur leichteren Auffindbarkeit in eine eigene Sammlung verschoben',
    'Trait':
        'Eigenschaft',
    'The trait to look for in materials, in order to isolate their assigned faces into a separate object':
        'Die Eigenschaft, nach der in Materialien gesucht wird, um deren zugewiesene Flächen in ein separates Objekt zu trennen',
    'Transparent':
        'Transparent',
    "Material uses alpha transparency, via Transparent BSDF or Principled BSDF's alpha slot.":
        'Das Material nutzt Alpha-Transparenz, über Transparent BSDF oder den Alpha-Eingang des Principled BSDF.',
    'Emissive':
        'Emissiv',
    "Material uses Emission shader or Principled BSDF's Emission slot":
        'Das Material nutzt einen Emission-Shader oder den Emission-Eingang des Principled BSDF',
    'Animated':
        'Animiert',
    'Material uses an Image Sequence node, or contains animation data from keyframes and/or drivers':
        'Das Material nutzt einen Bildsequenz-Knoten oder enthält Animationsdaten aus Schlüsselbildern und/oder Treibern',
    '{names} and {count} more':
        '{names} und {count} weitere',
    'Created bake target in {count} material(s).':
        'Bake-Ziel in {count} Material(ien) erstellt.',
    'Deleted {count} bake target node(s).':
        '{count} Bake-Ziel-Knoten gelöscht.',
    'Created and assigned {count} UV Map node(s).':
        '{count} UV-Map-Knoten erstellt und zugewiesen.',
    'Renamed the UV map layer for {count} object(s).':
        'UV-Map-Ebene für {count} Objekt(e) umbenannt.',
    'Set the active UV slot for {count} object(s).':
        'Aktiven UV-Slot für {count} Objekt(e) gesetzt.',
    'Assigned vertex color layer in {count} material(s).':
        'Punktfarben-Ebene in {count} Material(ien) zugewiesen.',
    'Renamed vertex color slot in {count} object(s).':
        'Punktfarben-Slot in {count} Objekt(en) umbenannt.',
    'Converted color attribute slot in {count} object(s).':
        'Farbattribut-Slot in {count} Objekt(en) konvertiert.',
    'Updated alpha settings for {count} material(s).':
        'Alpha-Einstellungen für {count} Material(ien) aktualisiert.',
    'Applied unified node settings in {count} material(s).':
        'Vereinheitlichte Knoteneinstellungen in {count} Material(ien) angewendet.',
    'Switched shader in {count} material(s).':
        'Shader in {count} Material(ien) gewechselt.',
    'Applied template to {count} material(s).':
        'Vorlage auf {count} Material(ien) angewendet.',
    'Renamed {count} material(s).':
        '{count} Material(ien) umbenannt.',
    'Isolated {count} material(s) with the trait "{trait}" into {objects} separate object(s).':
        '{count} Material(ien) mit der Eigenschaft „{trait}“ in {objects} separate(s) Objekt(e) isoliert.',
    'Updated backface culling settings in {count} material(s).':
        'Backface-Culling-Einstellungen in {count} Material(ien) aktualisiert.',
    'Audited {count} material(s) on {objects} object(s).':
        '{count} Material(ien) an {objects} Objekt(en) geprüft.',
    'Material Audit':
        'Materialprüfung',
    'Hooked up textures in {count} of {total} material(s).':
        'Texturen in {count} von {total} Material(ien) angeschlossen.',
    'Merged {count} duplicate material(s) into {kept} material(s).':
        '{count} doppelte(s) Material(ien) zu {kept} Material(ien) zusammengeführt.',
    'Node Unify':
        'Knoten vereinheitlichen',
    'Bake Target Node':
        'Bake-Ziel-Knoten',
    'Material Templates':
        'Materialvorlagen',
    'Texture Sets':
        'Textursets',
    'Transparency':
        'Transparenz',
    'Backface Culling':
        'Backface Culling',
    'Vertex Colors':
        'Punktfarben',
    'Has no nodes':
        'Hat keine Knoten',
    'Has no Material Output node':
        'Hat keinen Material-Ausgabe-Knoten',
    'Select a mesh object that has a material with nodes first':
        'Wähle zuerst ein Mesh-Objekt mit einem Material mit Knoten aus',
    'There is no active Image Texture node with an image loaded. Click on an Image Texture node to set it as active first':
        'Es gibt keinen aktiven Bildtextur-Knoten mit geladenem Bild. Klicke zuerst auf einen Bildtextur-Knoten, um ihn zu aktivieren',
    'Copied "{image}" as the Bake Target.':
        '„{image}“ als Bake-Ziel kopiert.',
    'There is no currently set Bake Target. Use the Copy button first to set one.':
        'Es ist kein Bake-Ziel gesetzt. Verwende zuerst die Schaltfläche „Kopieren“, um eines festzulegen.',
    'The previously copied Bake Target image texture can no longer be found.':
        'Die zuvor kopierte Bake-Ziel-Bildtextur ist nicht mehr auffindbar.',
    'There is no active node. Click on a node to set one as active':
        'Es gibt keinen aktiven Knoten. Klicke auf einen Knoten, um ihn zu aktivieren',
    'Set "{node}" as the template node.':
        '„{node}“ als Vorlagenknoten gesetzt.',
    "You haven't set a template yet. Use the Set as Template button to set one.":
        'Du hast noch keine Vorlage gesetzt. Verwende die Schaltfläche „Als Vorlagenknoten setzen“, um eine festzulegen.',
    "The template node's parent material no longer exists. Use the Set as Template button to set a new one":
        'Das Material des Vorlagenknotens existiert nicht mehr. Verwende die Schaltfläche „Als Vorlagenknoten setzen“, um eine neue festzulegen',
    'The template node no longer exists. Use the Set as Template button to set a new one':
        'Der Vorlagenknoten existiert nicht mehr. Verwende die Schaltfläche „Als Vorlagenknoten setzen“, um einen neuen festzulegen',
    'The active face has no material with nodes assigned to it.':
        'Der aktiven Fläche ist kein Material mit Knoten zugewiesen.',
    'No texture was found. Make sure the active object has at least 1 material, with at least 1 texture assigned to it. Then go into Edit mode and select a face, then try running the operation again':
        'Keine Textur gefunden. Stelle sicher, dass das aktive Objekt mindestens 1 Material mit mindestens 1 zugewiesenen Textur hat. Wechsle dann in den Bearbeitungsmodus, wähle eine Fläche aus und führe den Vorgang erneut aus',
    'Copied texture "{image}".':
        'Textur „{image}“ kopiert.',
    'No texture has been copied yet. Use Copy Active Face Texture first.':
        'Es wurde noch keine Textur kopiert. Verwende zuerst „Textur der aktiven Fläche kopieren“.',
    'The copied texture "{image}" can no longer be found.':
        'Die kopierte Textur „{image}“ ist nicht mehr auffindbar.',
    'No image texture node was found. Make sure the active object has at least 1 material, with at least 1 image texture node in its node tree.':
        'Kein Bildtextur-Knoten gefunden. Stelle sicher, dass das aktive Objekt mindestens 1 Material mit mindestens 1 Bildtextur-Knoten im Knotenbaum hat.',
    'No diffuse textures were found in the selected materials':
        'In den ausgewählten Materialien wurden keine Diffus-Texturen gefunden',
    'No textures found.':
        'Keine Texturen gefunden.',
    'No duplicates found among {count} material(s).':
        'Keine Duplikate unter {count} Material(ien) gefunden.',
    'Nothing is connected to the Material Output node':
        'Mit dem Material-Ausgabe-Knoten ist nichts verbunden',
    'Select at least one mesh object first':
        'Wähle zuerst mindestens ein Mesh-Objekt aus',
    "{count} object(s) skipped - slot {slot} doesn't exist.":
        '{count} Objekt(e) übersprungen – Slot {slot} existiert nicht.',
    "Use 'Create Vertex Color Layer(s)' to add missing slots first.":
        'Verwende „Punktfarben-Ebene(n) erstellen“, um fehlende Slots zuerst hinzuzufügen.',
    'Data type: {type} / Domain: {domain}':
        'Datentyp: {type} / Wirkungsraum: {domain}',
    '{count} object(s) already matched the chosen combination.':
        '{count} Objekt(e) entsprachen bereits der gewählten Kombination.',
    "No custom template has been set yet. Use the 'Set Active Material as Template' button, or pick a material in the Custom Template field":
        'Es wurde noch keine benutzerdefinierte Vorlage gesetzt. Verwende die Schaltfläche „Aktives Material als Vorlage setzen“ oder wähle ein Material im Feld „Benutzerdefinierte Vorlage“',
    'The custom template material "{material}" has no nodes.':
        'Das Vorlagenmaterial „{material}“ hat keine Knoten.',
    'The only selected material is the custom template itself. Select objects with other materials to apply it to':
        'Das einzige ausgewählte Material ist die Vorlage selbst. Wähle Objekte mit anderen Materialien aus, auf die sie angewendet werden soll',
    'Set "{material}" as the custom template. Albedo texture slot: node "{node}".':
        '„{material}“ als benutzerdefinierte Vorlage gesetzt. Slot der Albedo-Textur: Knoten „{node}“.',
    'Set "{material}" as the custom template. It has no Image Texture node, so no albedo textures will be kept.':
        '„{material}“ als benutzerdefinierte Vorlage gesetzt. Es hat keinen Bildtextur-Knoten, daher werden keine Albedo-Texturen behalten.',
    'Replaced {count} duplicate material(s).':
        '{count} doppelte(s) Material(ien) ersetzt.',
    'Selected trait has already been fully isolated in the selected object(s).':
        'Die gewählte Eigenschaft wurde in den ausgewählten Objekten bereits vollständig isoliert.',
    'There are no textures in this Blender file':
        'In dieser Blender-Datei gibt es keine Texturen',
    'Removed {count} duplicate texture(s).':
        '{count} doppelte Textur(en) entfernt.',
    '{material}  (used by: {objects})':
        '{material}  (verwendet von: {objects})',
    'Object "{object}" has {count} empty material slot(s)':
        'Objekt „{object}“ hat {count} leere(n) Materialslot(s)',
    'Object(s) with no materials at all: {objects}':
        'Objekt(e) ganz ohne Materialien: {objects}',
    'No problems found.':
        'Keine Probleme gefunden.',
    'Found {count} problem(s), {materials} material(s) affected.':
        '{count} Problem(e) gefunden, {materials} Material(ien) betroffen.',
    'Full report: Text Editor > "{name}"':
        'Vollständiger Bericht: Texteditor > „{name}“',
    'Nothing new to connect: the textures are already hooked up, no matching textures were found next to the albedo textures, or there is no Principled BSDF.':
        'Nichts Neues zu verbinden: Die Texturen sind bereits angeschlossen, neben den Albedo-Texturen wurden keine passenden Texturen gefunden, oder es gibt kein Principled BSDF.',
    'Collapsed {count} duplicate material slot(s) on {meshes} mesh(es).':
        '{count} doppelte(n) Materialslot(s) an {meshes} Mesh(es) zusammengefasst.',
    '... and {count} more.':
        '… und {count} weitere.',
    'Image Texture node "{node}" has no image':
        'Bildtextur-Knoten „{node}“ hat kein Bild',
    'Created {count} vertex color layer(s) across {objects} object(s).':
        '{count} Punktfarben-Ebene(n) in {objects} Objekt(en) erstellt.',
    'Kept the albedo texture in {count} of them.':
        'Albedo-Textur in {count} davon behalten.',
    'Renamed {count} texture(s).':
        '{count} Textur(en) umbenannt.',
    '... and {count} more line(s).':
        '… und {count} weitere Zeile(n).',
    'Image "{image}" can\'t be found at: {path}':
        'Bild „{image}“ nicht gefunden unter: {path}',
    'UV map "{name}" (node "{node}") doesn\'t exist on: {objects}':
        'UV-Map „{name}“ (Knoten „{node}“) existiert nicht in: {objects}',
    'Applied custom template "{material}" to {count} material(s).':
        'Benutzerdefinierte Vorlage „{material}“ auf {count} Material(ien) angewendet.',
    'Saved Node:':
        'Gespeicherter Knoten:',
    'Color attribute "{name}" (node "{node}") doesn\'t exist on: {objects}':
        'Farbattribut „{name}“ (Knoten „{node}“) existiert nicht in: {objects}',
    'Attribute "{name}" (node "{node}") doesn\'t exist on: {objects}':
        'Attribut „{name}“ (Knoten „{node}“) existiert nicht in: {objects}',
}
