"""Hindi (hi_IN) translations of Material Batch Tools. Keys are the English text used in the add-on.
Text in {braces} is filled in by the add-on and must be kept as is."""

TRANSLATIONS = {
    'There are no valid materials in the selected objects':
        'चयनित वस्तुओं में कोई मान्य पदार्थ नहीं है',
    'Info':
        'सूचना',
    'Normal':
        'Normal',
    'Roughness':
        'Roughness',
    'Metallic':
        'Metallic',
    'Ambient Occlusion':
        'Ambient Occlusion',
    'Copy the currently active Image Texture node and set it as a preset for baking.':
        'सक्रिय छवि बनावट (Image Texture) ग्रन्थि की प्रतिलिपि बनाता है और उसे भर्जन के लिए पूर्वनिर्धारित सेटिंग के रूप में तय करता है।',
    'Copy':
        'प्रतिलिपि',
    'Paste the Bake Target Node in all materials in selected objects, using the node settings previously copied with Copy button':
        'पहले "प्रतिलिपि" बटन से कॉपी की गई ग्रन्थि सेटिंग्स का उपयोग करके, चयनित वस्तुओं के सभी पदार्थों में भर्जन लक्ष्य ग्रन्थि चिपकाता है',
    'Paste':
        'चिपकाएँ',
    'Delete the Bake Target Node, if present, in all materials in selected objects':
        'चयनित वस्तुओं के सभी पदार्थों से भर्जन लक्ष्य ग्रन्थि हटाता है, यदि वह मौजूद हो',
    'Delete':
        'मिटाएँ',
    'Assign a UV Map node to any Image Texture that satisfies the entered Filter, in all materials in selected objects':
        'चयनित वस्तुओं के सभी पदार्थों में, दर्ज किए गए निस्पादक से मेल खाने वाली हर छवि बनावट को एक UV Map ग्रन्थि सौंपता है',
    'Assign UV Map Node':
        'UV Map ग्रन्थि सौंपें',
    "Using the specified UV Map name above, this button will overwrite the name of the UV Map in the specified UV slot, in all selected objects. If UV Map slot doesn't exist, a new UV Map will be created with that name":
        'ऊपर दिए गए UV Map नाम से, सभी चयनित वस्तुओं में चुने गए UV स्लॉट के UV Map का नाम बदल देता है। यदि UV स्लॉट मौजूद नहीं है, तो उस नाम से एक नया UV Map बनाया जाता है',
    'Overwrite UV Slot Name':
        'UV स्लॉट का नाम बदलें',
    "Sets the currently selected UV Slot above as the 'active' slot in all selected objects. Does not modify the UV map name":
        'ऊपर चुने गए UV स्लॉट को सभी चयनित वस्तुओं में "सक्रिय" स्लॉट बनाता है। UV Map का नाम नहीं बदलता',
    'Set UV Slot as Active':
        'UV स्लॉट को सक्रिय बनाएँ',
    'Assign the Vertex Color name above to all Color Attribute nodes, in all materials in selected objects':
        'ऊपर दिया गया शिरोबिन्दु रंग नाम, चयनित वस्तुओं के सभी पदार्थों की सभी Color Attribute ग्रन्थियों को सौंपता है',
    'Assign Name to Color Nodes':
        'रंग ग्रन्थियों को नाम सौंपें',
    "Rename the selected Vertex Color slot in all selected objects, using the name specified above. Objects that don't have that slot are skipped":
        'ऊपर दिए गए नाम से, सभी चयनित वस्तुओं में चुने गए शिरोबिन्दु रंग स्लॉट का नाम बदलता है। जिन वस्तुओं में वह स्लॉट नहीं है, उन्हें छोड़ दिया जाता है',
    'Rename Vertex Color Slot':
        'शिरोबिन्दु रंग स्लॉट का नाम बदलें',
    'Ensures every selected object has at least as many Vertex Color slots as the slot number selected above, creating placeholder layers where needed. New layers use the Domain and Data Type chosen below':
        'सुनिश्चित करता है कि हर चयनित वस्तु में ऊपर चुनी गई स्लॉट संख्या जितने शिरोबिन्दु रंग स्लॉट हों, और ज़रूरत पड़ने पर अस्थायी परतें बनाता है। नई परतें नीचे चुने गए प्रक्षेत्र और सामग्री प्रकार का उपयोग करती हैं',
    'Create Vertex Color Layer(s)':
        'शिरोबिन्दु रंग परत(ें) बनाएँ',
    "Converts the selected Color Attribute slot in all selected objects to the Domain and Data Type chosen above. Slots that already match are skipped, as are objects that don't have the selected slot":
        'सभी चयनित वस्तुओं में चुने गए Color Attribute स्लॉट को ऊपर चुने गए प्रक्षेत्र और सामग्री प्रकार में बदलता है। पहले से मेल खाने वाले स्लॉट, और चुना गया स्लॉट न रखने वाली वस्तुएँ छोड़ दी जाती हैं',
    'Convert Vertex Color Slot':
        'शिरोबिन्दु रंग स्लॉट बदलें',
    'Applies the currently selected Blend Mode above to all materials, in all selected objects, by setting their Render Method and alpha nodes':
        'ऊपर चुना गया Blend Mode चयनित वस्तुओं के सभी पदार्थों पर लागू करता है, उनकी Render Method और Alpha ग्रन्थियाँ सेट करके',
    'Set Blend Mode':
        'Blend Mode सेट करें',
    'Stores the currently active, selected node as a template':
        'सक्रिय, चयनित ग्रन्थि को टेम्पलेट के रूप में सहेजता है',
    'Set as Template Node':
        'टेम्पलेट ग्रन्थि के रूप में सेट करें',
    "Searches for all nodes of the same type, in all materials on selected objects, and copies the template node's settings into those other nodes' settings. The original template node is not modified and must still exist":
        'चयनित वस्तुओं के सभी पदार्थों में एक ही प्रकार की सभी ग्रन्थियाँ खोजता है, और टेम्पलेट ग्रन्थि की सेटिंग्स उन ग्रन्थियों में कॉपी करता है। मूल टेम्पलेट ग्रन्थि नहीं बदलती और उसका मौजूद रहना ज़रूरी है',
    'Unify Node Settings':
        'ग्रन्थि सेटिंग्स एकरूप करें',
    'Finds all Principled BSDF or Emission shader nodes, in all materials in all selected objects, and switches them to the shader selected above':
        'चयनित वस्तुओं के सभी पदार्थों में सभी Principled BSDF या Emission शेडर ग्रन्थियाँ खोजता है, और उन्हें ऊपर चुने गए शेडर में बदल देता है',
    'Switch Shader':
        'शेडर बदलें',
    'Applies the selected material template, to all materials in all selected objects, while attempting to retain the albedo image texture if one exists':
        'चुना गया पदार्थ टेम्पलेट चयनित वस्तुओं के सभी पदार्थों पर लागू करता है, और यदि albedo छवि बनावट हो तो उसे बनाए रखने का प्रयास करता है',
    'Apply Material Template':
        'पदार्थ टेम्पलेट लागू करें',
    "Sets the active material as the Custom Template. Its node setup can then be applied to other materials with the 'Custom Template' option":
        'सक्रिय पदार्थ को कस्टम टेम्पलेट बनाता है। फिर इसकी ग्रन्थि व्यवस्था "कस्टम टेम्पलेट" विकल्प से दूसरे पदार्थों पर लागू की जा सकती है',
    'Set Active Material as Template':
        'सक्रिय पदार्थ को टेम्पलेट बनाएँ',
    'Finds the diffuse texture assigned to the current active face, and selects it in the Image Editor':
        'वर्तमान सक्रिय फलक को सौंपी गई diffuse बनावट खोजता है और उसे छवि संपादक में चुनता है',
    'Find Active Face Texture':
        'सक्रिय फलक की बनावट खोजें',
    "Copies the diffuse texture assigned to the current active face, and stores it for pasting in another face's material":
        'वर्तमान सक्रिय फलक को सौंपी गई diffuse बनावट की प्रतिलिपि बनाता है, और उसे किसी दूसरे फलक के पदार्थ में चिपकाने के लिए रखता है',
    'Copy Active Face Texture':
        'सक्रिय फलक की बनावट कॉपी करें',
    "Pastes the previously copied diffuse texture into the selected, active face's active material":
        'पहले कॉपी की गई diffuse बनावट को चयनित, सक्रिय फलक के सक्रिय पदार्थ में चिपकाता है',
    'Paste Active Face Texture':
        'सक्रिय फलक की बनावट चिपकाएँ',
    "Finds the diffuse texture of every material in the selected objects, and renames the material to the texture's name (minus the file extension). Materials that share a diffuse texture but differ in other ways are numbered (_2, _3, etc). Exact duplicates are replaced by the material that already has the name":
        'चयनित वस्तुओं के हर पदार्थ की diffuse बनावट खोजता है, और पदार्थ का नाम बनावट के नाम (फ़ाइल एक्सटेंशन के बिना) पर रखता है। जिन पदार्थों की diffuse बनावट एक जैसी है पर बाकी बातें अलग हैं, उन्हें क्रमांक (_2, _3 आदि) दिए जाते हैं। हूबहू प्रतियों को उस पदार्थ से बदल दिया जाता है जिसके पास पहले से वह नाम है',
    'Copy Diffuse Texture to Material Name':
        'Diffuse बनावट को पदार्थ के नाम में कॉपी करें',
    'Searches any currently selected meshes for assigned materials with a specific trait, and isolates those polygons into a separate object (and optionally, a dedicated collection)':
        'चयनित जालों में किसी खास गुण वाले सौंपे गए पदार्थ खोजता है, और उन बहुभुजों को एक अलग वस्तु में (और वैकल्पिक रूप से एक अलग संग्रह में) अलग करता है',
    'Isolate by Material Trait':
        'पदार्थ के गुण से अलग करें',
    'Updates the backface culling settings in all materials in all selected objects, based on the settings above':
        'ऊपर की सेटिंग्स के आधार पर, चयनित वस्तुओं के सभी पदार्थों में Backface Culling सेटिंग्स अपडेट करता है',
    'Update Backface Culling':
        'Backface Culling अपडेट करें',
    'Rename ALL textures in this Blender file by generating a unique MD5-generated hash for each texture':
        'हर बनावट के लिए एक अनोखा MD5 हैश बनाकर इस Blender फ़ाइल की सभी बनावटों का नाम बदलता है',
    'Rename All Textures by Hash':
        'सभी बनावटों का नाम हैश से बदलें',
    "Checks all materials in all selected objects for common problems: missing images, UV map or color attribute names that don't exist on the object, no Material Output, and empty material slots. Nothing is modified. The full report is written to a text in the Text Editor":
        'चयनित वस्तुओं के सभी पदार्थों में आम समस्याएँ जाँचता है: गायब छवियाँ, ऐसे UV Map या Color Attribute नाम जो वस्तु पर मौजूद नहीं हैं, Material Output का न होना, और खाली पदार्थ स्लॉट। कुछ भी बदला नहीं जाता। पूरी रिपोर्ट पाठ संपादक के एक पाठ में लिखी जाती है',
    'Audit Materials':
        'पदार्थ जाँचें',
    "Finds the normal, roughness, metallic and ambient occlusion textures that belong to each material's albedo texture (by filename, e.g. brick_n, brick_r, brick_m, brick_ao) and connects them to the Principled BSDF, in all materials in all selected objects. Inputs that are already connected are left alone":
        'हर पदार्थ की albedo बनावट से जुड़ी normal, roughness, metallic और ambient occlusion बनावटें (फ़ाइल नाम से, जैसे brick_n, brick_r, brick_m, brick_ao) खोजता है, और चयनित वस्तुओं के सभी पदार्थों में उन्हें Principled BSDF से जोड़ता है। पहले से जुड़े इनपुट नहीं बदले जाते',
    'Hook Up Texture Sets':
        'बनावट सेट जोड़ें',
    "Finds materials in the selected objects that are identical in content - same settings, same nodes, same values, same connections and same texture pixels - and merges them into one. Names are ignored, so 'Brick' and 'Brick.001' are only merged if they really are the same, while identical materials with unrelated names are merged too. Every user of a duplicate in this Blender file is switched to the kept material, and material slots that end up holding the same material are collapsed into one":
        "चयनित वस्तुओं में ऐसे पदार्थ खोजता है जिनकी सामग्री एक जैसी है - वही सेटिंग्स, वही ग्रन्थियाँ, वही मान, वही कनेक्शन और वही बनावट पिक्सेल - और उन्हें एक में विलय करता है। नाम अनदेखे किए जाते हैं, इसलिए 'Brick' और 'Brick.001' तभी विलय होते हैं जब वे सच में एक जैसे हों, जबकि अलग-अलग नामों वाले एक जैसे पदार्थ भी विलय हो जाते हैं। इस Blender फ़ाइल में किसी प्रति के सभी उपयोगकर्ता रखे गए पदार्थ पर बदल दिए जाते हैं, और एक ही पदार्थ वाले पदार्थ स्लॉट एक में मिला दिए जाते हैं",
    'Merge Duplicate Materials':
        'दोहराए गए पदार्थों का विलय करें',
    'Material Batch Tools':
        'Material Batch Tools',
    'Nodes':
        'ग्रन्थियाँ',
    'Transparency & Backface Culling':
        'पारदर्शिता और Backface Culling',
    'UV & Vertex Colors':
        'UV और शिरोबिन्दु रंग',
    'Isolate':
        'अलग करें',
    'Enable':
        'सक्षम करें',
    'Enable or disable the optional color decoration for the Bake Target Node':
        'भर्जन लक्ष्य ग्रन्थि की वैकल्पिक रंग सजावट को सक्षम या अक्षम करता है',
    'Color':
        'रंग',
    'Color to use for the Bake Target Node. This is purely cosmetic - it just makes the node easier to find':
        'भर्जन लक्ष्य ग्रन्थि के लिए रंग। यह केवल दिखावट के लिए है - इससे ग्रन्थि ढूँढना आसान होता है',
    'UV Map':
        'UV Map',
    'Name of the UV map to set in the UV Map node':
        'UV Map ग्रन्थि में सेट किए जाने वाले UV Map का नाम',
    'Filter':
        'निस्पादक',
    'Only the Image Texture nodes that are set to this file format will be modified':
        'केवल इस फ़ाइल फ़ॉर्मेट वाली छवि बनावट ग्रन्थियाँ बदली जाएँगी',
    'UV Slot':
        'UV स्लॉट',
    'The UV Slot that will be modified by the buttons below':
        'वह UV स्लॉट जिसे नीचे के बटन बदलेंगे',
    'UV Slot 1':
        'UV स्लॉट 1',
    'The first UV slot in the object mesh(es)':
        'वस्तु के जाल में पहला UV स्लॉट',
    'UV Slot 2':
        'UV स्लॉट 2',
    'The second UV slot in the object mesh(es)':
        'वस्तु के जाल में दूसरा UV स्लॉट',
    'Name':
        'नाम',
    'Name to set in the selected Vertex Color slot':
        'चुने गए शिरोबिन्दु रंग स्लॉट में सेट किया जाने वाला नाम',
    'Slot':
        'स्लॉट',
    'The Vertex Color slot (color attribute layer) that will be modified by the buttons below. Slot 1 is the first layer in the mesh':
        'वह शिरोबिन्दु रंग स्लॉट (Color Attribute परत) जिसे नीचे के बटन बदलेंगे। स्लॉट 1 जाल की पहली परत है',
    'Domain':
        'प्रक्षेत्र',
    "The domain that the 'Convert Vertex Color Slot' button will convert the selected slot to":
        'वह प्रक्षेत्र जिसमें "शिरोबिन्दु रंग स्लॉट बदलें" बटन चुने गए स्लॉट को बदलेगा',
    'Vertex':
        'शिरोबिन्दु',
    'One color per vertex':
        'हर शिरोबिन्दु पर एक रंग',
    'Face Corner':
        'Face Corner',
    'One color per face corner, allowing hard color splits between faces':
        'हर फलक कोने पर एक रंग, जिससे फलकों के बीच तीखे रंग विभाजन संभव होते हैं',
    'Data Type':
        'सामग्री प्रकार',
    "The data type that the 'Convert Vertex Color Slot' button will convert the selected slot to":
        'वह सामग्री प्रकार जिसमें "शिरोबिन्दु रंग स्लॉट बदलें" बटन चुने गए स्लॉट को बदलेगा',
    '32-bit floating point color per channel - recommended for baked HDR light':
        'प्रति चैनल 32-बिट फ़्लोटिंग पॉइंट रंग - baked HDR प्रकाश के लिए अनुशंसित',
    'Byte Color':
        'Byte Color',
    '8-bit integer color per channel - the most common format for game engines':
        'प्रति चैनल 8-बिट पूर्णांक रंग - गेम इंजनों के लिए सबसे आम फ़ॉर्मेट',
    'Blend Mode':
        'Blend Mode',
    "The blend mode to set in the material(s). Alpha Blend uses the 'Blended' Render Method. Opaque and Alpha Clip use 'Dithered'":
        "पदार्थों में सेट किया जाने वाला Blend Mode। Alpha Blend 'Blended' Render Method का उपयोग करता है। अपारदर्शी और Alpha Clip 'Dithered' का उपयोग करते हैं",
    'Opaque':
        'अपारदर्शी',
    "No transparency. Any Principled BSDF 'Alpha' input connection will be removed (value reset to 1.0), and any Mix Shader + Transparent BSDF setup will be collapsed into a direct shader connection":
        "कोई पारदर्शिता नहीं। Principled BSDF के 'Alpha' इनपुट का हर कनेक्शन हटा दिया जाएगा (मान 1.0 पर रीसेट), और हर Mix Shader + Transparent BSDF व्यवस्था को सीधे शेडर कनेक्शन में बदल दिया जाएगा",
    'Alpha Clip':
        'Alpha Clip',
    'Pixels will be either 100 percent transparent or 100 percent opaque':
        'पिक्सेल या तो 100 प्रतिशत पारदर्शी होंगे या 100 प्रतिशत अपारदर्शी',
    'Alpha Blend':
        'Alpha Blend',
    'Pixels will be anywhere between 0 to 100 percent transparent':
        'पिक्सेल 0 से 100 प्रतिशत के बीच कितने भी पारदर्शी हो सकते हैं',
    'Only materials that satisfy this filter will be modified':
        'केवल इस निस्पादक को पूरा करने वाले पदार्थ बदले जाएँगे',
    'None':
        'कोई नहीं',
    'No filter. All materials will be modified':
        'कोई निस्पादक नहीं। सभी पदार्थ बदले जाएँगे',
    'Principled BSDF Alpha':
        'Principled BSDF Alpha',
    'There must be a Principled node in the material, and its "Alpha" input is either connected to another node or is less than 1.000':
        'पदार्थ में एक Principled ग्रन्थि होनी चाहिए, और उसका "Alpha" इनपुट या तो किसी दूसरी ग्रन्थि से जुड़ा हो या 1.000 से कम हो',
    'Transparent BSDF':
        'Transparent BSDF',
    'There must be at least one Transparent BSDF in the material':
        'पदार्थ में कम से कम एक Transparent BSDF होना चाहिए',
    'Clip Threshold':
        'Clip सीमा',
    'This setting is used only by Alpha Clip':
        'यह सेटिंग केवल Alpha Clip उपयोग करता है',
    'Copied Node':
        'कॉपी की गई ग्रन्थि',
    'The name of the node from which settings were copied':
        'उस ग्रन्थि का नाम जिसकी सेटिंग्स कॉपी की गईं',
    'Copied Node Type':
        'कॉपी की गई ग्रन्थि का प्रकार',
    'The type of the node from which settings were copied':
        'उस ग्रन्थि का प्रकार जिसकी सेटिंग्स कॉपी की गईं',
    'Copied Node Material':
        'कॉपी की गई ग्रन्थि का पदार्थ',
    'The name of the material containing the node from which settings were copied':
        'उस पदार्थ का नाम जिसमें वह ग्रन्थि है जिसकी सेटिंग्स कॉपी की गईं',
    'Label Filter':
        'सूचक पत्र निस्पादक',
    'If specified, the Unify button will only affect any nodes that have this custom label. Case sensitive! Leave blank if you want to alter ALL nodes of the same type as the template node':
        'यदि दिया गया हो, तो "एकरूप करें" बटन केवल इस कस्टम सूचक पत्र वाली ग्रन्थियों पर असर करेगा। बड़े-छोटे अक्षरों में अंतर किया जाता है! टेम्पलेट ग्रन्थि के प्रकार की सभी ग्रन्थियाँ बदलनी हों तो इसे खाली छोड़ें',
    'Shader':
        'शेडर',
    'The shader to switch in all materials in all selected objects to. For example, if you select Principled, any Emission nodes will be switched to Principled':
        'चयनित वस्तुओं के सभी पदार्थों में जिस शेडर पर बदलना है। उदाहरण के लिए, यदि आप Principled चुनते हैं, तो सभी Emission ग्रन्थियाँ Principled में बदल दी जाएँगी',
    'Emission':
        'Emission',
    'Fullbright / shadeless shader - not affected by scene lighting':
        'पूरी चमक / छाया-रहित शेडर - दृश्य की रोशनी से प्रभावित नहीं',
    'Principled BSDF':
        'Principled BSDF',
    'Standard shader in Blender, affected by scene lighting':
        'Blender का मानक शेडर, दृश्य की रोशनी से प्रभावित',
    'Copied Texture Name':
        'कॉपी की गई बनावट का नाम',
    'The name of the active image texture copied from a selected face':
        'चयनित फलक से कॉपी की गई सक्रिय छवि बनावट का नाम',
    'Template':
        'टेम्पलेट',
    'The node graph template to apply to all materials in all selected objects':
        'चयनित वस्तुओं के सभी पदार्थों पर लागू किया जाने वाला ग्रन्थि टेम्पलेट',
    'Emissive + Color + Texture':
        'उत्सर्जक + रंग + बनावट',
    'Blends vertex color onto texture, if one exists':
        'बनावट हो तो उस पर शिरोबिन्दु रंग मिलाता है',
    'Emissive + Color':
        'उत्सर्जक + रंग',
    'Ignores image textures completely':
        'छवि बनावटों को पूरी तरह अनदेखा करता है',
    'Alpha Clip + Color + Texture':
        'Alpha Clip + रंग + बनावट',
    'Transparency via alpha clip, and emission':
        'alpha clip से पारदर्शिता, और उत्सर्जन',
    'Additive + Color + Texture':
        'योगात्मक + रंग + बनावट',
    'Combines transparency and emission for an additive effect':
        'योगात्मक प्रभाव के लिए पारदर्शिता और उत्सर्जन को मिलाता है',
    'Additive + Color':
        'योगात्मक + रंग',
    'Principled + Texture':
        'Principled + बनावट',
    'Principled shading, with texture':
        'Principled shading, बनावट के साथ',
    'Principled + Color':
        'Principled + रंग',
    'Principled shading, with vertex color':
        'Principled shading, शिरोबिन्दु रंग के साथ',
    'HDR Lightmap':
        'HDR Lightmap',
    "Emissive but with an HDR lightmap applied for baked lighting. Your HDR's UV map must be named 'lightmap', and your HDR's filename must contain either 'light_', '.hdr' or '.exr' to be detected automatically":
        "उत्सर्जक, पर baked प्रकाश के लिए HDR lightmap के साथ। स्वचालित पहचान के लिए, आपके HDR के UV Map का नाम 'lightmap' होना चाहिए, और HDR के फ़ाइल नाम में 'light_', '.hdr' या '.exr' होना चाहिए",
    'HDR Lightmap with Alpha':
        'Alpha के साथ HDR Lightmap',
    "Same as the HDR Lightmap template, but with transparency, using the diffuse/albedo texture's alpha channel":
        'HDR Lightmap टेम्पलेट जैसा ही, पर diffuse/albedo बनावट के alpha चैनल से पारदर्शिता के साथ',
    'Mirror UV':
        'UV दर्पण करें',
    'Mirroring / ping pong effect applied to any UV Maps, on both X and Y axis':
        'सभी UV Maps पर X और Y दोनों अक्षों में दर्पण / पिंग-पोंग प्रभाव लागू',
    'Unmirror UV':
        'UV दर्पण हटाएँ',
    'Removes the mirror / ping pong effect from any UV Maps, on both X and Y axis':
        'सभी UV Maps से X और Y दोनों अक्षों में दर्पण / पिंग-पोंग प्रभाव हटाता है',
    'Custom Template':
        'कस्टम टेम्पलेट',
    "Copies the node graph of the material chosen below onto the other materials, while keeping each material's own diffuse/albedo texture":
        'नीचे चुने गए पदार्थ का ग्रन्थि वृक्ष दूसरे पदार्थों पर कॉपी करता है, और हर पदार्थ की अपनी diffuse/albedo बनावट बनाए रखता है',
    "The material whose node graph is used by the 'Custom Template' option. The diffuse/albedo texture slot is detected automatically, or you can mark it yourself by giving an Image Texture node the label 'Albedo'. Later changes to this material are picked up the next time the template is applied":
        "वह पदार्थ जिसका ग्रन्थि वृक्ष 'कस्टम टेम्पलेट' विकल्प उपयोग करता है। diffuse/albedo बनावट का स्लॉट स्वचालित रूप से पहचाना जाता है, या आप किसी छवि बनावट ग्रन्थि को 'Albedo' सूचक पत्र देकर उसे खुद चिह्नित कर सकते हैं। इस पदार्थ में बाद के बदलाव अगली बार टेम्पलेट लागू करने पर शामिल होते हैं",
    'Skip Texture':
        'बनावट छोड़ें',
    'Any texture containing this string in its filename will NOT be assigned in any image texture when applying a material template (optional - leave blank if unneeded)':
        'पदार्थ टेम्पलेट लागू करते समय, जिस बनावट के फ़ाइल नाम में यह पाठ हो, उसे किसी भी छवि बनावट में नहीं सौंपा जाएगा (वैकल्पिक - ज़रूरत न हो तो खाली छोड़ें)',
    'Camera':
        'प्रतिबिंबक',
    'Affects whether backface culling is enabled for the active camera':
        'तय करता है कि सक्रिय प्रतिबिंबक के लिए Backface Culling सक्षम है या नहीं',
    'Shadow':
        'छाया',
    'Affects whether backface culling is enabled for shadows':
        'तय करता है कि छायाओं के लिए Backface Culling सक्षम है या नहीं',
    'Light Probe Volume':
        'Light Probe Volume',
    'Affects whether backface culling is enabled for light probe volume capture':
        'तय करता है कि Light Probe Volume कैप्चर के लिए Backface Culling सक्षम है या नहीं',
    'Isolate to Collection':
        'संग्रह में अलग करें',
    'If enabled, any isolated meshes are moved to a separate collection for easier finding':
        'सक्षम होने पर, अलग की गई जालें आसानी से ढूँढने के लिए एक अलग संग्रह में ले जाई जाती हैं',
    'Trait':
        'गुण',
    'The trait to look for in materials, in order to isolate their assigned faces into a separate object':
        'पदार्थों में खोजा जाने वाला गुण, ताकि उन्हें सौंपे गए फलक एक अलग वस्तु में अलग किए जा सकें',
    'Transparent':
        'पारदर्शी',
    "Material uses alpha transparency, via Transparent BSDF or Principled BSDF's alpha slot.":
        'पदार्थ Transparent BSDF या Principled BSDF के alpha स्लॉट से alpha पारदर्शिता का उपयोग करता है।',
    'Emissive':
        'उत्सर्जक',
    "Material uses Emission shader or Principled BSDF's Emission slot":
        'पदार्थ Emission शेडर या Principled BSDF के Emission स्लॉट का उपयोग करता है',
    'Animated':
        'एनिमेटेड',
    'Material uses an Image Sequence node, or contains animation data from keyframes and/or drivers':
        'पदार्थ छवि अनुक्रम ग्रन्थि का उपयोग करता है, या उसमें keyframes और/या drivers से एनिमेशन सामग्री है',
    '{names} and {count} more':
        '{names} और {count} अन्य',
    'Created bake target in {count} material(s).':
        '{count} पदार्थ(ों) में भर्जन लक्ष्य बनाया गया।',
    'Deleted {count} bake target node(s).':
        '{count} भर्जन लक्ष्य ग्रन्थि(याँ) मिटाई गईं।',
    'Created and assigned {count} UV Map node(s).':
        '{count} UV Map ग्रन्थि(याँ) बनाई और सौंपी गईं।',
    'Renamed the UV map layer for {count} object(s).':
        '{count} वस्तु(ओं) के लिए UV Map परत का नाम बदला गया।',
    'Set the active UV slot for {count} object(s).':
        '{count} वस्तु(ओं) के लिए सक्रिय UV स्लॉट सेट किया गया।',
    'Assigned vertex color layer in {count} material(s).':
        '{count} पदार्थ(ों) में शिरोबिन्दु रंग परत सौंपी गई।',
    'Renamed vertex color slot in {count} object(s).':
        '{count} वस्तु(ओं) में शिरोबिन्दु रंग स्लॉट का नाम बदला गया।',
    'Converted color attribute slot in {count} object(s).':
        '{count} वस्तु(ओं) में Color Attribute स्लॉट बदला गया।',
    'Updated alpha settings for {count} material(s).':
        '{count} पदार्थ(ों) के लिए alpha सेटिंग्स अपडेट की गईं।',
    'Applied unified node settings in {count} material(s).':
        '{count} पदार्थ(ों) में एकरूप ग्रन्थि सेटिंग्स लागू की गईं।',
    'Switched shader in {count} material(s).':
        '{count} पदार्थ(ों) में शेडर बदला गया।',
    'Applied template to {count} material(s).':
        '{count} पदार्थ(ों) पर टेम्पलेट लागू किया गया।',
    'Renamed {count} material(s).':
        '{count} पदार्थ(ों) का नाम बदला गया।',
    'Isolated {count} material(s) with the trait "{trait}" into {objects} separate object(s).':
        '"{trait}" गुण वाले {count} पदार्थ(ों) को {objects} अलग वस्तु(ओं) में अलग किया गया।',
    'Updated backface culling settings in {count} material(s).':
        '{count} पदार्थ(ों) में Backface Culling सेटिंग्स अपडेट की गईं।',
    'Audited {count} material(s) on {objects} object(s).':
        '{objects} वस्तु(ओं) पर {count} पदार्थ(ों) की जाँच की गई।',
    'Material Audit':
        'पदार्थ जाँच',
    'Hooked up textures in {count} of {total} material(s).':
        '{total} में से {count} पदार्थ(ों) में बनावटें जोड़ी गईं।',
    'Merged {count} duplicate material(s) into {kept} material(s).':
        '{count} दोहराए गए पदार्थ(ों) का {kept} पदार्थ(ों) में विलय किया गया।',
    'Node Unify':
        'ग्रन्थि एकरूपता',
    'Bake Target Node':
        'भर्जन लक्ष्य ग्रन्थि',
    'Material Templates':
        'पदार्थ टेम्पलेट',
    'Texture Sets':
        'बनावट सेट',
    'Transparency':
        'पारदर्शिता',
    'Backface Culling':
        'Backface Culling',
    'Vertex Colors':
        'शिरोबिन्दु रंग',
    'Has no nodes':
        'कोई ग्रन्थि नहीं है',
    'Has no Material Output node':
        'कोई Material Output ग्रन्थि नहीं है',
    'Select a mesh object that has a material with nodes first':
        'पहले ऐसी जाल वस्तु चुनें जिसमें ग्रन्थियों वाला पदार्थ हो',
    'There is no active Image Texture node with an image loaded. Click on an Image Texture node to set it as active first':
        'छवि लोड की हुई कोई सक्रिय छवि बनावट ग्रन्थि नहीं है। पहले किसी छवि बनावट ग्रन्थि पर क्लिक करके उसे सक्रिय करें',
    'Copied "{image}" as the Bake Target.':
        '"{image}" को भर्जन लक्ष्य के रूप में कॉपी किया गया।',
    'There is no currently set Bake Target. Use the Copy button first to set one.':
        'कोई भर्जन लक्ष्य सेट नहीं है। पहले "प्रतिलिपि" बटन से एक सेट करें।',
    'The previously copied Bake Target image texture can no longer be found.':
        'पहले कॉपी की गई भर्जन लक्ष्य छवि बनावट अब नहीं मिल रही।',
    'There is no active node. Click on a node to set one as active':
        'कोई सक्रिय ग्रन्थि नहीं है। किसी ग्रन्थि पर क्लिक करके उसे सक्रिय करें',
    'Set "{node}" as the template node.':
        '"{node}" को टेम्पलेट ग्रन्थि के रूप में सेट किया गया।',
    "You haven't set a template yet. Use the Set as Template button to set one.":
        'आपने अभी तक टेम्पलेट सेट नहीं किया है। "टेम्पलेट ग्रन्थि के रूप में सेट करें" बटन से एक सेट करें।',
    "The template node's parent material no longer exists. Use the Set as Template button to set a new one":
        'टेम्पलेट ग्रन्थि वाला पदार्थ अब मौजूद नहीं है। नया सेट करने के लिए "टेम्पलेट ग्रन्थि के रूप में सेट करें" बटन का उपयोग करें',
    'The template node no longer exists. Use the Set as Template button to set a new one':
        'टेम्पलेट ग्रन्थि अब मौजूद नहीं है। नई सेट करने के लिए "टेम्पलेट ग्रन्थि के रूप में सेट करें" बटन का उपयोग करें',
    'The active face has no material with nodes assigned to it.':
        'सक्रिय फलक को ग्रन्थियों वाला कोई पदार्थ नहीं सौंपा गया है।',
    'No texture was found. Make sure the active object has at least 1 material, with at least 1 texture assigned to it. Then go into Edit mode and select a face, then try running the operation again':
        'कोई बनावट नहीं मिली। पक्का करें कि सक्रिय वस्तु में कम से कम 1 पदार्थ हो, जिसमें कम से कम 1 बनावट सौंपी गई हो। फिर संपादन रूप में जाकर एक फलक चुनें, और कार्रवाई फिर से चलाएँ',
    'Copied texture "{image}".':
        'बनावट "{image}" कॉपी की गई।',
    'No texture has been copied yet. Use Copy Active Face Texture first.':
        'अभी तक कोई बनावट कॉपी नहीं की गई है। पहले "सक्रिय फलक की बनावट कॉपी करें" का उपयोग करें।',
    'The copied texture "{image}" can no longer be found.':
        'कॉपी की गई बनावट "{image}" अब नहीं मिल रही।',
    'No image texture node was found. Make sure the active object has at least 1 material, with at least 1 image texture node in its node tree.':
        'कोई छवि बनावट ग्रन्थि नहीं मिली। पक्का करें कि सक्रिय वस्तु में कम से कम 1 पदार्थ हो, जिसके ग्रन्थि वृक्ष में कम से कम 1 छवि बनावट ग्रन्थि हो।',
    'No diffuse textures were found in the selected materials':
        'चयनित पदार्थों में कोई diffuse बनावट नहीं मिली',
    'No textures found.':
        'कोई बनावट नहीं मिली।',
    'No duplicates found among {count} material(s).':
        '{count} पदार्थ(ों) में कोई प्रति नहीं मिली।',
    'Nothing is connected to the Material Output node':
        'Material Output ग्रन्थि से कुछ भी जुड़ा नहीं है',
    'Select at least one mesh object first':
        'पहले कम से कम एक जाल वस्तु चुनें',
    "{count} object(s) skipped - slot {slot} doesn't exist.":
        '{count} वस्तु(एँ) छोड़ी गईं - स्लॉट {slot} मौजूद नहीं है।',
    "Use 'Create Vertex Color Layer(s)' to add missing slots first.":
        'गायब स्लॉट पहले जोड़ने के लिए "शिरोबिन्दु रंग परत(ें) बनाएँ" का उपयोग करें।',
    'Data type: {type} / Domain: {domain}':
        'सामग्री प्रकार: {type} / प्रक्षेत्र: {domain}',
    '{count} object(s) already matched the chosen combination.':
        '{count} वस्तु(एँ) पहले से चुने गए संयोजन से मेल खाती थीं।',
    "No custom template has been set yet. Use the 'Set Active Material as Template' button, or pick a material in the Custom Template field":
        'अभी तक कोई कस्टम टेम्पलेट सेट नहीं किया गया है। "सक्रिय पदार्थ को टेम्पलेट बनाएँ" बटन का उपयोग करें, या "कस्टम टेम्पलेट" फ़ील्ड में एक पदार्थ चुनें',
    'The custom template material "{material}" has no nodes.':
        'कस्टम टेम्पलेट पदार्थ "{material}" में कोई ग्रन्थि नहीं है।',
    'The only selected material is the custom template itself. Select objects with other materials to apply it to':
        'एकमात्र चयनित पदार्थ खुद कस्टम टेम्पलेट है। जिन पर इसे लागू करना है, उन दूसरे पदार्थों वाली वस्तुएँ चुनें',
    'Set "{material}" as the custom template. Albedo texture slot: node "{node}".':
        '"{material}" को कस्टम टेम्पलेट बनाया गया। Albedo बनावट स्लॉट: ग्रन्थि "{node}"।',
    'Set "{material}" as the custom template. It has no Image Texture node, so no albedo textures will be kept.':
        '"{material}" को कस्टम टेम्पलेट बनाया गया। इसमें कोई छवि बनावट ग्रन्थि नहीं है, इसलिए कोई albedo बनावट नहीं रखी जाएगी।',
    'Replaced {count} duplicate material(s).':
        '{count} दोहराए गए पदार्थ(ों) को बदला गया।',
    'Selected trait has already been fully isolated in the selected object(s).':
        'चुना गया गुण चयनित वस्तुओं में पहले ही पूरी तरह अलग किया जा चुका है।',
    'There are no textures in this Blender file':
        'इस Blender फ़ाइल में कोई बनावट नहीं है',
    'Removed {count} duplicate texture(s).':
        '{count} दोहराई गई बनावट(ें) हटाई गईं।',
    '{material}  (used by: {objects})':
        '{material}  (उपयोगकर्ता: {objects})',
    'Object "{object}" has {count} empty material slot(s)':
        'वस्तु "{object}" में {count} खाली पदार्थ स्लॉट हैं',
    'Object(s) with no materials at all: {objects}':
        'बिना किसी पदार्थ वाली वस्तु(एँ): {objects}',
    'No problems found.':
        'कोई समस्या नहीं मिली।',
    'Found {count} problem(s), {materials} material(s) affected.':
        '{count} समस्या(एँ) मिलीं, {materials} पदार्थ प्रभावित।',
    'Full report: Text Editor > "{name}"':
        'पूरी रिपोर्ट: पाठ संपादक > "{name}"',
    'Nothing new to connect: the textures are already hooked up, no matching textures were found next to the albedo textures, or there is no Principled BSDF.':
        'जोड़ने के लिए कुछ नया नहीं: बनावटें पहले से जुड़ी हैं, albedo बनावटों के पास कोई मेल खाती बनावट नहीं मिली, या कोई Principled BSDF नहीं है।',
    'Collapsed {count} duplicate material slot(s) on {meshes} mesh(es).':
        '{meshes} जाल(ों) पर {count} दोहराए गए पदार्थ स्लॉट मिलाए गए।',
    '... and {count} more.':
        '... और {count} अन्य।',
    'Image Texture node "{node}" has no image':
        'छवि बनावट ग्रन्थि "{node}" में कोई छवि नहीं है',
    'Created {count} vertex color layer(s) across {objects} object(s).':
        '{objects} वस्तु(ओं) में {count} शिरोबिन्दु रंग परत(ें) बनाई गईं।',
    'Kept the albedo texture in {count} of them.':
        'उनमें से {count} में albedo बनावट रखी गई।',
    'Renamed {count} texture(s).':
        '{count} बनावट(ों) का नाम बदला गया।',
    '... and {count} more line(s).':
        '... और {count} पंक्ति(याँ)।',
    'Image "{image}" can\'t be found at: {path}':
        'छवि "{image}" यहाँ नहीं मिली: {path}',
    'UV map "{name}" (node "{node}") doesn\'t exist on: {objects}':
        'UV Map "{name}" (ग्रन्थि "{node}") इन पर मौजूद नहीं है: {objects}',
    'Applied custom template "{material}" to {count} material(s).':
        'कस्टम टेम्पलेट "{material}" को {count} पदार्थ(ों) पर लागू किया गया।',
    'Saved Node:':
        'सहेजी गई ग्रन्थि:',
    'Color attribute "{name}" (node "{node}") doesn\'t exist on: {objects}':
        'Color Attribute "{name}" (ग्रन्थि "{node}") इन पर मौजूद नहीं है: {objects}',
    'Attribute "{name}" (node "{node}") doesn\'t exist on: {objects}':
        'Attribute "{name}" (ग्रन्थि "{node}") इन पर मौजूद नहीं है: {objects}',
}
