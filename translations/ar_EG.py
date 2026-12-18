"""Arabic (ar_EG) translations of Material Batch Tools. Keys are the English text used in the add-on.
Text in {braces} is filled in by the add-on and must be kept as is."""

TRANSLATIONS = {
    'There are no valid materials in the selected objects':
        'لا توجد خامات صالحة في الكائنات المحددة',
    'Info':
        'معلومات',
    'Normal':
        'ناظم',
    'Roughness':
        'خشونة',
    'Metallic':
        'معدني',
    'Ambient Occlusion':
        'انحباس المحيط',
    'Copy the currently active Image Texture node and set it as a preset for baking.':
        'ينسخ عقدة نسيج الصورة الفعالة ويعيّنها كإعداد مسبق للتخزين.',
    'Copy':
        'نسخ',
    'Paste the Bake Target Node in all materials in selected objects, using the node settings previously copied with Copy button':
        'يلصق عقدة هدف التخزين في كل خامات الكائنات المحددة، باستخدام إعدادات العقدة المنسوخة سابقًا بزر «نسخ»',
    'Paste':
        'لصق',
    'Delete the Bake Target Node, if present, in all materials in selected objects':
        'يحذف عقدة هدف التخزين، إن وجدت، من كل خامات الكائنات المحددة',
    'Delete':
        'احذف',
    'Assign a UV Map node to any Image Texture that satisfies the entered Filter, in all materials in selected objects':
        'يعيّن عقدة خريطة محاور UV لكل نسيج صورة يطابق المصفي المُدخل، في كل خامات الكائنات المحددة',
    'Assign UV Map Node':
        'تعيين عقدة خريطة UV',
    "Using the specified UV Map name above, this button will overwrite the name of the UV Map in the specified UV slot, in all selected objects. If UV Map slot doesn't exist, a new UV Map will be created with that name":
        'باستخدام اسم خريطة UV المحدد أعلاه، يستبدل اسم خريطة UV في فتحة UV المختارة في كل الكائنات المحددة. إذا لم تكن فتحة UV موجودة، تُنشأ خريطة UV جديدة بهذا الاسم',
    'Overwrite UV Slot Name':
        'استبدال اسم فتحة UV',
    "Sets the currently selected UV Slot above as the 'active' slot in all selected objects. Does not modify the UV map name":
        'يجعل فتحة UV المختارة أعلاه هي الفتحة «الفعالة» في كل الكائنات المحددة. لا يغيّر اسم خريطة UV',
    'Set UV Slot as Active':
        'جعل فتحة UV فعالة',
    'Assign the Vertex Color name above to all Color Attribute nodes, in all materials in selected objects':
        'يعيّن اسم لون النقاط المحدد أعلاه لكل عقد سمة اللون، في كل خامات الكائنات المحددة',
    'Assign Name to Color Nodes':
        'تعيين الاسم لعقد اللون',
    "Rename the selected Vertex Color slot in all selected objects, using the name specified above. Objects that don't have that slot are skipped":
        'يعيد تسمية فتحة لون النقاط المختارة في كل الكائنات المحددة بالاسم المحدد أعلاه. تُتخطى الكائنات التي لا تحتوي على هذه الفتحة',
    'Rename Vertex Color Slot':
        'إعادة تسمية فتحة لون النقاط',
    'Ensures every selected object has at least as many Vertex Color slots as the slot number selected above, creating placeholder layers where needed. New layers use the Domain and Data Type chosen below':
        'يتأكد من أن لكل كائن محدد عددًا من فتحات لون النقاط لا يقل عن رقم الفتحة المختار أعلاه، وينشئ طبقات مؤقتة عند الحاجة. تستخدم الطبقات الجديدة النطاق ونوع البيانات المختارين أدناه',
    'Create Vertex Color Layer(s)':
        'إنشاء طبقات لون النقاط',
    "Converts the selected Color Attribute slot in all selected objects to the Domain and Data Type chosen above. Slots that already match are skipped, as are objects that don't have the selected slot":
        'يحوّل فتحة سمة اللون المختارة في كل الكائنات المحددة إلى النطاق ونوع البيانات المختارين أعلاه. تُتخطى الفتحات المطابقة مسبقًا، وكذلك الكائنات التي لا تحتوي على الفتحة المختارة',
    'Convert Vertex Color Slot':
        'تحويل فتحة لون النقاط',
    'Applies the currently selected Blend Mode above to all materials, in all selected objects, by setting their Render Method and alpha nodes':
        'يطبّق نمط الدمج المختار أعلاه على كل خامات الكائنات المحددة، بضبط طريقة التصيير وعقد ألفا فيها',
    'Set Blend Mode':
        'ضبط نمط الدمج',
    'Stores the currently active, selected node as a template':
        'يحفظ العقدة الفعالة المحددة كقالب',
    'Set as Template Node':
        'تعيين كعقدة قالب',
    "Searches for all nodes of the same type, in all materials on selected objects, and copies the template node's settings into those other nodes' settings. The original template node is not modified and must still exist":
        'يبحث عن كل العقد من النوع نفسه في كل خامات الكائنات المحددة، وينسخ إعدادات عقدة القالب إليها. لا تُعدَّل عقدة القالب الأصلية ويجب أن تبقى موجودة',
    'Unify Node Settings':
        'توحيد إعدادات العقد',
    'Finds all Principled BSDF or Emission shader nodes, in all materials in all selected objects, and switches them to the shader selected above':
        'يجد كل عقد Principled BSDF أو مظلل الانبعاث في كل خامات الكائنات المحددة، ويبدّلها إلى المظلل المختار أعلاه',
    'Switch Shader':
        'تبديل المظلل',
    'Applies the selected material template, to all materials in all selected objects, while attempting to retain the albedo image texture if one exists':
        'يطبّق قالب الخامة المختار على كل خامات الكائنات المحددة، مع محاولة الإبقاء على نسيج صورة الألبيدو إن وجد',
    'Apply Material Template':
        'تطبيق قالب الخامة',
    "Sets the active material as the Custom Template. Its node setup can then be applied to other materials with the 'Custom Template' option":
        'يجعل الخامة الفعالة قالبًا مخصصًا. يمكن بعدها تطبيق إعداد عقدها على خامات أخرى بخيار «قالب مخصص»',
    'Set Active Material as Template':
        'جعل الخامة الفعالة قالبًا',
    'Finds the diffuse texture assigned to the current active face, and selects it in the Image Editor':
        'يجد النسيج المنتشر المعيّن للوجه الفعال الحالي، ويحدده في محرر الصور',
    'Find Active Face Texture':
        'إيجاد نسيج الوجه الفعال',
    "Copies the diffuse texture assigned to the current active face, and stores it for pasting in another face's material":
        'ينسخ النسيج المنتشر المعيّن للوجه الفعال الحالي، ويحفظه للصقه في خامة وجه آخر',
    'Copy Active Face Texture':
        'نسخ نسيج الوجه الفعال',
    "Pastes the previously copied diffuse texture into the selected, active face's active material":
        'يلصق النسيج المنتشر المنسوخ سابقًا في الخامة الفعالة للوجه الفعال المحدد',
    'Paste Active Face Texture':
        'لصق نسيج الوجه الفعال',
    "Finds the diffuse texture of every material in the selected objects, and renames the material to the texture's name (minus the file extension). Materials that share a diffuse texture but differ in other ways are numbered (_2, _3, etc). Exact duplicates are replaced by the material that already has the name":
        'يجد النسيج المنتشر لكل خامة في الكائنات المحددة، ويعيد تسمية الخامة باسم النسيج (بدون امتداد الملف). تُرقَّم الخامات التي تشترك في النسيج المنتشر وتختلف في غيره (_2، _3، إلخ). تُستبدل النسخ المطابقة تمامًا بالخامة التي تحمل الاسم بالفعل',
    'Copy Diffuse Texture to Material Name':
        'نسخ النسيج المنتشر إلى اسم الخامة',
    'Searches any currently selected meshes for assigned materials with a specific trait, and isolates those polygons into a separate object (and optionally, a dedicated collection)':
        'يبحث في المجسمات المحددة عن خامات معيّنة ذات صفة محددة، ويعزل تلك المضلعات في كائن منفصل (واختياريًا في مجموعة خاصة)',
    'Isolate by Material Trait':
        'العزل حسب صفة الخامة',
    'Updates the backface culling settings in all materials in all selected objects, based on the settings above':
        'يحدّث إعدادات تغطية الوجه الخلفي في كل خامات الكائنات المحددة، وفقًا للإعدادات أعلاه',
    'Update Backface Culling':
        'تحديث تغطية الوجه الخلفي',
    'Rename ALL textures in this Blender file by generating a unique MD5-generated hash for each texture':
        'يعيد تسمية كل الأنسجة في ملف Blender هذا بإنشاء تجزئة MD5 فريدة لكل نسيج',
    'Rename All Textures by Hash':
        'إعادة تسمية كل الأنسجة بالتجزئة',
    "Checks all materials in all selected objects for common problems: missing images, UV map or color attribute names that don't exist on the object, no Material Output, and empty material slots. Nothing is modified. The full report is written to a text in the Text Editor":
        'يفحص كل خامات الكائنات المحددة بحثًا عن المشاكل الشائعة: صور مفقودة، وأسماء خرائط UV أو سمات لون غير موجودة على الكائن، وعدم وجود خرج خامة، وفتحات خامات فارغة. لا يُعدَّل أي شيء. يُكتب التقرير الكامل في نص داخل محرر النصوص',
    'Audit Materials':
        'فحص الخامات',
    "Finds the normal, roughness, metallic and ambient occlusion textures that belong to each material's albedo texture (by filename, e.g. brick_n, brick_r, brick_m, brick_ao) and connects them to the Principled BSDF, in all materials in all selected objects. Inputs that are already connected are left alone":
        'يجد أنسجة الناظم والخشونة والمعدني وانحباس المحيط التابعة لنسيج الألبيدو لكل خامة (حسب اسم الملف، مثل brick_n وbrick_r وbrick_m وbrick_ao)، ويوصلها بـ Principled BSDF في كل خامات الكائنات المحددة. لا تُغيَّر المدخلات الموصولة مسبقًا',
    'Hook Up Texture Sets':
        'توصيل مجموعات الأنسجة',
    "Finds materials in the selected objects that are identical in content - same settings, same nodes, same values, same connections and same texture pixels - and merges them into one. Names are ignored, so 'Brick' and 'Brick.001' are only merged if they really are the same, while identical materials with unrelated names are merged too. Every user of a duplicate in this Blender file is switched to the kept material, and material slots that end up holding the same material are collapsed into one":
        'يجد الخامات المتطابقة في المحتوى ضمن الكائنات المحددة - الإعدادات والعقد والقيم والتوصيلات وبكسلات الأنسجة نفسها - ويدمجها في خامة واحدة. تُتجاهل الأسماء، فلا تُدمج «Brick» و«Brick.001» إلا إذا كانتا متطابقتين فعلًا، بينما تُدمج الخامات المتطابقة ذات الأسماء غير المرتبطة أيضًا. يُحوَّل كل مستخدمي النسخة المكررة في ملف Blender هذا إلى الخامة المحتفظ بها، وتُجمع فتحات الخامات التي تحمل الخامة نفسها في فتحة واحدة',
    'Merge Duplicate Materials':
        'دمج الخامات المكررة',
    'Material Batch Tools':
        'Material Batch Tools',
    'Nodes':
        'عقد',
    'Transparency & Backface Culling':
        'الشفافية وتغطية الوجه الخلفي',
    'UV & Vertex Colors':
        'UV وألوان النقاط',
    'Isolate':
        'عزل',
    'Enable':
        'فعل',
    'Enable or disable the optional color decoration for the Bake Target Node':
        'يفعّل أو يعطّل تلوين الزينة الاختياري لعقدة هدف التخزين',
    'Color':
        'اللون',
    'Color to use for the Bake Target Node. This is purely cosmetic - it just makes the node easier to find':
        'اللون المستخدم لعقدة هدف التخزين. للمظهر فقط - يجعل العقدة أسهل في الإيجاد',
    'UV Map':
        'خريطة UV',
    'Name of the UV map to set in the UV Map node':
        'اسم خريطة UV المراد ضبطه في عقدة خريطة UV',
    'Filter':
        'مصفي',
    'Only the Image Texture nodes that are set to this file format will be modified':
        'تُعدَّل فقط عقد نسيج الصورة التي تستخدم صيغة الملف هذه',
    'UV Slot':
        'فتحة UV',
    'The UV Slot that will be modified by the buttons below':
        'فتحة UV التي ستعدّلها الأزرار أدناه',
    'UV Slot 1':
        'فتحة UV رقم 1',
    'The first UV slot in the object mesh(es)':
        'فتحة UV الأولى في مجسم الكائن',
    'UV Slot 2':
        'فتحة UV رقم 2',
    'The second UV slot in the object mesh(es)':
        'فتحة UV الثانية في مجسم الكائن',
    'Name':
        'الاسم',
    'Name to set in the selected Vertex Color slot':
        'الاسم المراد ضبطه في فتحة لون النقاط المختارة',
    'Slot':
        'فتحة',
    'The Vertex Color slot (color attribute layer) that will be modified by the buttons below. Slot 1 is the first layer in the mesh':
        'فتحة لون النقاط (طبقة سمة اللون) التي ستعدّلها الأزرار أدناه. الفتحة 1 هي الطبقة الأولى في المجسم',
    'Domain':
        'نطاق',
    "The domain that the 'Convert Vertex Color Slot' button will convert the selected slot to":
        'النطاق الذي سيحوّل إليه زر «تحويل فتحة لون النقاط» الفتحة المختارة',
    'Vertex':
        'نقطة',
    'One color per vertex':
        'لون واحد لكل نقطة',
    'Face Corner':
        'زاوية الوجه',
    'One color per face corner, allowing hard color splits between faces':
        'لون واحد لكل زاوية وجه، مما يسمح بفواصل لونية حادة بين الأوجه',
    'Data Type':
        'نوع البيانات',
    "The data type that the 'Convert Vertex Color Slot' button will convert the selected slot to":
        'نوع البيانات الذي سيحوّل إليه زر «تحويل فتحة لون النقاط» الفتحة المختارة',
    '32-bit floating point color per channel - recommended for baked HDR light':
        'لون بفاصلة عائمة 32 بت لكل قناة - موصى به للإضاءة HDR المخزّنة',
    'Byte Color':
        'لون بايت',
    '8-bit integer color per channel - the most common format for game engines':
        'لون صحيح 8 بت لكل قناة - الصيغة الأكثر شيوعًا في محركات الألعاب',
    'Blend Mode':
        'نمط الدمج',
    "The blend mode to set in the material(s). Alpha Blend uses the 'Blended' Render Method. Opaque and Alpha Clip use 'Dithered'":
        'نمط الدمج المراد ضبطه في الخامات. يستخدم Alpha Blend طريقة التصيير «Blended». ويستخدم معتم وAlpha Clip الطريقة «Dithered»',
    'Opaque':
        'معتم',
    "No transparency. Any Principled BSDF 'Alpha' input connection will be removed (value reset to 1.0), and any Mix Shader + Transparent BSDF setup will be collapsed into a direct shader connection":
        'بلا شفافية. يُزال أي توصيل لمدخل «Alpha» في Principled BSDF (وتُعاد القيمة إلى 1.0)، ويُختصر أي ترتيب «مظلل دمج + شفّاف» إلى توصيل مباشر للمظلل',
    'Alpha Clip':
        'Alpha Clip',
    'Pixels will be either 100 percent transparent or 100 percent opaque':
        'تكون البكسلات إما شفافة بنسبة 100 بالمئة أو معتمة بنسبة 100 بالمئة',
    'Alpha Blend':
        'Alpha Blend',
    'Pixels will be anywhere between 0 to 100 percent transparent':
        'يمكن أن تكون شفافية البكسلات أي قيمة بين 0 و100 بالمئة',
    'Only materials that satisfy this filter will be modified':
        'تُعدَّل فقط الخامات التي تحقق هذا المصفي',
    'None':
        'لا شيء',
    'No filter. All materials will be modified':
        'بلا مصفي. ستُعدَّل كل الخامات',
    'Principled BSDF Alpha':
        'ألفا Principled BSDF',
    'There must be a Principled node in the material, and its "Alpha" input is either connected to another node or is less than 1.000':
        'يجب أن تحتوي الخامة على عقدة Principled يكون مدخل «Alpha» فيها موصولًا بعقدة أخرى أو أقل من 1.000',
    'Transparent BSDF':
        'شفّاف',
    'There must be at least one Transparent BSDF in the material':
        'يجب أن تحتوي الخامة على عقدة شفّاف (Transparent BSDF) واحدة على الأقل',
    'Clip Threshold':
        'عتبة القص',
    'This setting is used only by Alpha Clip':
        'يستخدم Alpha Clip هذا الإعداد فقط',
    'Copied Node':
        'العقدة المنسوخة',
    'The name of the node from which settings were copied':
        'اسم العقدة التي نُسخت إعداداتها',
    'Copied Node Type':
        'نوع العقدة المنسوخة',
    'The type of the node from which settings were copied':
        'نوع العقدة التي نُسخت إعداداتها',
    'Copied Node Material':
        'خامة العقدة المنسوخة',
    'The name of the material containing the node from which settings were copied':
        'اسم الخامة التي تحتوي على العقدة التي نُسخت إعداداتها',
    'Label Filter':
        'مصفي الملصق',
    'If specified, the Unify button will only affect any nodes that have this custom label. Case sensitive! Leave blank if you want to alter ALL nodes of the same type as the template node':
        'إذا حُدد، فلن يؤثر زر التوحيد إلا على العقد التي تحمل هذا الملصق المخصص. حساس لحالة الأحرف! اتركه فارغًا لتعديل كل العقد من نوع عقدة القالب نفسه',
    'Shader':
        'المظلل',
    'The shader to switch in all materials in all selected objects to. For example, if you select Principled, any Emission nodes will be switched to Principled':
        'المظلل المراد التبديل إليه في كل خامات الكائنات المحددة. مثلًا، إذا اخترت Principled، تُبدَّل كل عقد الانبعاث إلى Principled',
    'Emission':
        'انبعاث',
    'Fullbright / shadeless shader - not affected by scene lighting':
        'مظلل ساطع بالكامل / بلا تظليل - لا يتأثر بإضاءة المشهد',
    'Principled BSDF':
        'Principled BSDF',
    'Standard shader in Blender, affected by scene lighting':
        'المظلل القياسي في Blender، يتأثر بإضاءة المشهد',
    'Copied Texture Name':
        'اسم النسيج المنسوخ',
    'The name of the active image texture copied from a selected face':
        'اسم نسيج الصورة الفعال المنسوخ من وجه محدد',
    'Template':
        'قالب',
    'The node graph template to apply to all materials in all selected objects':
        'قالب العقد المراد تطبيقه على كل خامات الكائنات المحددة',
    'Emissive + Color + Texture':
        'مشع + لون + نسيج',
    'Blends vertex color onto texture, if one exists':
        'يمزج لون النقاط فوق النسيج، إن وجد',
    'Emissive + Color':
        'مشع + لون',
    'Ignores image textures completely':
        'يتجاهل أنسجة الصور تمامًا',
    'Alpha Clip + Color + Texture':
        'Alpha Clip + لون + نسيج',
    'Transparency via alpha clip, and emission':
        'شفافية عبر قص ألفا، مع انبعاث',
    'Additive + Color + Texture':
        'جمعي + لون + نسيج',
    'Combines transparency and emission for an additive effect':
        'يجمع الشفافية والانبعاث لتأثير جمعي',
    'Additive + Color':
        'جمعي + لون',
    'Principled + Texture':
        'Principled + نسيج',
    'Principled shading, with texture':
        'تظليل Principled مع نسيج',
    'Principled + Color':
        'Principled + لون',
    'Principled shading, with vertex color':
        'تظليل Principled مع لون النقاط',
    'HDR Lightmap':
        'خريطة إضاءة HDR',
    "Emissive but with an HDR lightmap applied for baked lighting. Your HDR's UV map must be named 'lightmap', and your HDR's filename must contain either 'light_', '.hdr' or '.exr' to be detected automatically":
        "مشع، لكن مع خريطة إضاءة HDR مطبقة للإضاءة المخزّنة. يجب أن تُسمّى خريطة UV الخاصة بـ HDR باسم 'lightmap'، ويجب أن يحتوي اسم ملف HDR على 'light_' أو '.hdr' أو '.exr' ليُكتشف تلقائيًا",
    'HDR Lightmap with Alpha':
        'خريطة إضاءة HDR مع ألفا',
    "Same as the HDR Lightmap template, but with transparency, using the diffuse/albedo texture's alpha channel":
        'مثل قالب خريطة إضاءة HDR، لكن مع شفافية عبر قناة ألفا في النسيج المنتشر/الألبيدو',
    'Mirror UV':
        'عكس UV',
    'Mirroring / ping pong effect applied to any UV Maps, on both X and Y axis':
        'تأثير المرآة / الذهاب والإياب مطبّق على كل خرائط UV، على المحورين X وY',
    'Unmirror UV':
        'إلغاء عكس UV',
    'Removes the mirror / ping pong effect from any UV Maps, on both X and Y axis':
        'يزيل تأثير المرآة / الذهاب والإياب من كل خرائط UV، على المحورين X وY',
    'Custom Template':
        'قالب مخصص',
    "Copies the node graph of the material chosen below onto the other materials, while keeping each material's own diffuse/albedo texture":
        'ينسخ شجرة عقد الخامة المختارة أدناه إلى الخامات الأخرى، مع الإبقاء على النسيج المنتشر/الألبيدو الخاص بكل خامة',
    "The material whose node graph is used by the 'Custom Template' option. The diffuse/albedo texture slot is detected automatically, or you can mark it yourself by giving an Image Texture node the label 'Albedo'. Later changes to this material are picked up the next time the template is applied":
        "الخامة التي يستخدم خيار «قالب مخصص» شجرة عقدها. تُكتشف فتحة النسيج المنتشر/الألبيدو تلقائيًا، أو يمكنك تحديدها بنفسك بإعطاء عقدة نسيج صورة الملصق 'Albedo'. تُطبَّق التغييرات اللاحقة على هذه الخامة في المرة التالية التي يُطبَّق فيها القالب",
    'Skip Texture':
        'تخطي النسيج',
    'Any texture containing this string in its filename will NOT be assigned in any image texture when applying a material template (optional - leave blank if unneeded)':
        'أي نسيج يحتوي اسم ملفه على هذا النص لن يُعيَّن في أي نسيج صورة عند تطبيق قالب خامة (اختياري - اتركه فارغًا إن لم تحتج إليه)',
    'Camera':
        'الكاميرا',
    'Affects whether backface culling is enabled for the active camera':
        'يحدد ما إذا كانت تغطية الوجه الخلفي مفعّلة للكاميرا الفعالة',
    'Shadow':
        'ظل',
    'Affects whether backface culling is enabled for shadows':
        'يحدد ما إذا كانت تغطية الوجه الخلفي مفعّلة للظلال',
    'Light Probe Volume':
        'حجم مسبار الضوء',
    'Affects whether backface culling is enabled for light probe volume capture':
        'يحدد ما إذا كانت تغطية الوجه الخلفي مفعّلة عند التقاط أحجام مسبار الضوء',
    'Isolate to Collection':
        'العزل في مجموعة',
    'If enabled, any isolated meshes are moved to a separate collection for easier finding':
        'عند التفعيل، تُنقل المجسمات المعزولة إلى مجموعة منفصلة لسهولة إيجادها',
    'Trait':
        'صفة',
    'The trait to look for in materials, in order to isolate their assigned faces into a separate object':
        'الصفة المراد البحث عنها في الخامات، لعزل الأوجه المعيّنة لها في كائن منفصل',
    'Transparent':
        'شفّاف',
    "Material uses alpha transparency, via Transparent BSDF or Principled BSDF's alpha slot.":
        'تستخدم الخامة شفافية ألفا، عبر شفّاف (Transparent BSDF) أو مدخل ألفا في Principled BSDF.',
    'Emissive':
        'مشع',
    "Material uses Emission shader or Principled BSDF's Emission slot":
        'تستخدم الخامة مظلل انبعاث أو مدخل الانبعاث في Principled BSDF',
    'Animated':
        'محرَّك',
    'Material uses an Image Sequence node, or contains animation data from keyframes and/or drivers':
        'تستخدم الخامة عقدة تسلسل صور، أو تحتوي على بيانات تحريك من المفاتيح و/أو المحرّكات',
    '{names} and {count} more':
        '{names} و{count} أخرى',
    'Created bake target in {count} material(s).':
        'أُنشئ هدف التخزين في {count} خامة.',
    'Deleted {count} bake target node(s).':
        'حُذفت {count} عقدة هدف تخزين.',
    'Created and assigned {count} UV Map node(s).':
        'أُنشئت وعُيّنت {count} عقدة خريطة UV.',
    'Renamed the UV map layer for {count} object(s).':
        'أُعيدت تسمية طبقة خريطة UV في {count} كائن.',
    'Set the active UV slot for {count} object(s).':
        'ضُبطت فتحة UV الفعالة في {count} كائن.',
    'Assigned vertex color layer in {count} material(s).':
        'عُيّنت طبقة لون النقاط في {count} خامة.',
    'Renamed vertex color slot in {count} object(s).':
        'أُعيدت تسمية فتحة لون النقاط في {count} كائن.',
    'Converted color attribute slot in {count} object(s).':
        'حُوّلت فتحة سمة اللون في {count} كائن.',
    'Updated alpha settings for {count} material(s).':
        'حُدّثت إعدادات ألفا في {count} خامة.',
    'Applied unified node settings in {count} material(s).':
        'طُبّقت إعدادات العقد الموحدة في {count} خامة.',
    'Switched shader in {count} material(s).':
        'بُدّل المظلل في {count} خامة.',
    'Applied template to {count} material(s).':
        'طُبّق القالب على {count} خامة.',
    'Renamed {count} material(s).':
        'أُعيدت تسمية {count} خامة.',
    'Isolated {count} material(s) with the trait "{trait}" into {objects} separate object(s).':
        'عُزلت {count} خامة ذات الصفة «{trait}» في {objects} كائن منفصل.',
    'Updated backface culling settings in {count} material(s).':
        'حُدّثت إعدادات تغطية الوجه الخلفي في {count} خامة.',
    'Audited {count} material(s) on {objects} object(s).':
        'فُحصت {count} خامة على {objects} كائن.',
    'Material Audit':
        'فحص الخامات',
    'Hooked up textures in {count} of {total} material(s).':
        'وُصلت الأنسجة في {count} من {total} خامة.',
    'Merged {count} duplicate material(s) into {kept} material(s).':
        'دُمجت {count} خامة مكررة في {kept} خامة.',
    'Node Unify':
        'توحيد العقد',
    'Bake Target Node':
        'عقدة هدف التخزين',
    'Material Templates':
        'قوالب الخامات',
    'Texture Sets':
        'مجموعات الأنسجة',
    'Transparency':
        'شفافية',
    'Backface Culling':
        'تغطية الوجه الخلفي',
    'Vertex Colors':
        'ألوان النقاط',
    'Has no nodes':
        'لا تحتوي على عقد',
    'Has no Material Output node':
        'لا تحتوي على عقدة خرج خامة',
    'Select a mesh object that has a material with nodes first':
        'حدد أولًا كائن مجسم له خامة تستخدم العقد',
    'There is no active Image Texture node with an image loaded. Click on an Image Texture node to set it as active first':
        'لا توجد عقدة نسيج صورة فعالة محمّل فيها صورة. انقر أولًا على عقدة نسيج صورة لجعلها فعالة',
    'Copied "{image}" as the Bake Target.':
        'نُسخت «{image}» كهدف تخزين.',
    'There is no currently set Bake Target. Use the Copy button first to set one.':
        'لم يُعيَّن هدف تخزين. استخدم زر «نسخ» أولًا لتعيين واحد.',
    'The previously copied Bake Target image texture can no longer be found.':
        'لم يعد نسيج صورة هدف التخزين المنسوخ سابقًا موجودًا.',
    'There is no active node. Click on a node to set one as active':
        'لا توجد عقدة فعالة. انقر على عقدة لجعلها فعالة',
    'Set "{node}" as the template node.':
        'عُيّنت «{node}» كعقدة قالب.',
    "You haven't set a template yet. Use the Set as Template button to set one.":
        'لم تعيّن قالبًا بعد. استخدم زر «تعيين كعقدة قالب» لتعيين واحد.',
    "The template node's parent material no longer exists. Use the Set as Template button to set a new one":
        'لم تعد خامة عقدة القالب موجودة. استخدم زر «تعيين كعقدة قالب» لتعيين قالب جديد',
    'The template node no longer exists. Use the Set as Template button to set a new one':
        'لم تعد عقدة القالب موجودة. استخدم زر «تعيين كعقدة قالب» لتعيين عقدة جديدة',
    'The active face has no material with nodes assigned to it.':
        'لا توجد خامة تستخدم العقد معيّنة للوجه الفعال.',
    'No texture was found. Make sure the active object has at least 1 material, with at least 1 texture assigned to it. Then go into Edit mode and select a face, then try running the operation again':
        'لم يُعثر على نسيج. تأكد من أن للكائن الفعال خامة واحدة على الأقل معيّن لها نسيج واحد على الأقل. ثم انتقل إلى وضع التحرير وحدد وجهًا، وأعد تشغيل العملية',
    'Copied texture "{image}".':
        'نُسخ النسيج «{image}».',
    'No texture has been copied yet. Use Copy Active Face Texture first.':
        'لم يُنسخ أي نسيج بعد. استخدم «نسخ نسيج الوجه الفعال» أولًا.',
    'The copied texture "{image}" can no longer be found.':
        'لم يعد النسيج المنسوخ «{image}» موجودًا.',
    'No image texture node was found. Make sure the active object has at least 1 material, with at least 1 image texture node in its node tree.':
        'لم يُعثر على عقدة نسيج صورة. تأكد من أن للكائن الفعال خامة واحدة على الأقل في شجرة عقدها عقدة نسيج صورة واحدة على الأقل.',
    'No diffuse textures were found in the selected materials':
        'لم يُعثر على أنسجة منتشرة في الخامات المحددة',
    'No textures found.':
        'لم يُعثر على أنسجة.',
    'No duplicates found among {count} material(s).':
        'لم يُعثر على نسخ مكررة بين {count} خامة.',
    'Nothing is connected to the Material Output node':
        'لا شيء موصول بعقدة خرج الخامة',
    'Select at least one mesh object first':
        'حدد أولًا كائن مجسم واحدًا على الأقل',
    "{count} object(s) skipped - slot {slot} doesn't exist.":
        'تُخطي {count} كائن - الفتحة {slot} غير موجودة.',
    "Use 'Create Vertex Color Layer(s)' to add missing slots first.":
        'استخدم «إنشاء طبقات لون النقاط» لإضافة الفتحات الناقصة أولًا.',
    'Data type: {type} / Domain: {domain}':
        'نوع البيانات: {type} / النطاق: {domain}',
    '{count} object(s) already matched the chosen combination.':
        '{count} كائن كان مطابقًا بالفعل للتركيبة المختارة.',
    "No custom template has been set yet. Use the 'Set Active Material as Template' button, or pick a material in the Custom Template field":
        'لم يُعيَّن قالب مخصص بعد. استخدم زر «جعل الخامة الفعالة قالبًا»، أو اختر خامة في حقل «قالب مخصص»',
    'The custom template material "{material}" has no nodes.':
        'خامة القالب المخصص «{material}» لا تحتوي على عقد.',
    'The only selected material is the custom template itself. Select objects with other materials to apply it to':
        'الخامة المحددة الوحيدة هي القالب المخصص نفسه. حدد كائنات بخامات أخرى لتطبيقه عليها',
    'Set "{material}" as the custom template. Albedo texture slot: node "{node}".':
        'عُيّنت «{material}» كقالب مخصص. فتحة نسيج الألبيدو: العقدة «{node}».',
    'Set "{material}" as the custom template. It has no Image Texture node, so no albedo textures will be kept.':
        'عُيّنت «{material}» كقالب مخصص. لا تحتوي على عقدة نسيج صورة، لذا لن يُحتفظ بأي أنسجة ألبيدو.',
    'Replaced {count} duplicate material(s).':
        'استُبدلت {count} خامة مكررة.',
    'Selected trait has already been fully isolated in the selected object(s).':
        'عُزلت الصفة المختارة بالكامل مسبقًا في الكائنات المحددة.',
    'There are no textures in this Blender file':
        'لا توجد أنسجة في ملف Blender هذا',
    'Removed {count} duplicate texture(s).':
        'أُزيل {count} نسيج مكرر.',
    '{material}  (used by: {objects})':
        '{material}  (يستخدمها: {objects})',
    'Object "{object}" has {count} empty material slot(s)':
        'الكائن «{object}» فيه {count} فتحة خامة فارغة',
    'Object(s) with no materials at all: {objects}':
        'كائنات بلا أي خامات: {objects}',
    'No problems found.':
        'لم يُعثر على مشاكل.',
    'Found {count} problem(s), {materials} material(s) affected.':
        'وُجدت {count} مشكلة، وتأثرت {materials} خامة.',
    'Full report: Text Editor > "{name}"':
        'التقرير الكامل: محرر النصوص > «{name}»',
    'Nothing new to connect: the textures are already hooked up, no matching textures were found next to the albedo textures, or there is no Principled BSDF.':
        'لا جديد للتوصيل: الأنسجة موصولة بالفعل، أو لم يُعثر على أنسجة مطابقة بجانب أنسجة الألبيدو، أو لا يوجد Principled BSDF.',
    'Collapsed {count} duplicate material slot(s) on {meshes} mesh(es).':
        'جُمعت {count} فتحة خامة مكررة في {meshes} مجسم.',
    '... and {count} more.':
        '... و{count} أخرى.',
    'Image Texture node "{node}" has no image':
        'عقدة نسيج الصورة «{node}» لا تحتوي على صورة',
    'Created {count} vertex color layer(s) across {objects} object(s).':
        'أُنشئت {count} طبقة لون نقاط في {objects} كائن.',
    'Kept the albedo texture in {count} of them.':
        'احتُفظ بنسيج الألبيدو في {count} منها.',
    'Renamed {count} texture(s).':
        'أُعيدت تسمية {count} نسيج.',
    '... and {count} more line(s).':
        '... و{count} سطر آخر.',
    'Image "{image}" can\'t be found at: {path}':
        'تعذر العثور على الصورة «{image}» في: {path}',
    'UV map "{name}" (node "{node}") doesn\'t exist on: {objects}':
        'خريطة UV «{name}» (العقدة «{node}») غير موجودة في: {objects}',
    'Applied custom template "{material}" to {count} material(s).':
        'طُبّق القالب المخصص «{material}» على {count} خامة.',
    'Saved Node:':
        'العقدة المحفوظة:',
    'Color attribute "{name}" (node "{node}") doesn\'t exist on: {objects}':
        'سمة اللون «{name}» (العقدة «{node}») غير موجودة في: {objects}',
    'Attribute "{name}" (node "{node}") doesn\'t exist on: {objects}':
        'السمة «{name}» (العقدة «{node}») غير موجودة في: {objects}',
}
