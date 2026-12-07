# replicate Body -> Body001, parametric flow - run via mcp execute_code
# strategy: new instances + remapped references + sequential addObject + Tip reset
doc = FreeCAD.getDocument("PartDesignExample")
body = doc.getObject("Body")
body001 = doc.getObject("Body001")
SUFFIX = "_B001"

# 1. cleanup previous run (idempotent rerun support)
for o in list(doc.Objects):
    if o.Name.endswith(SUFFIX):
        try:
            # ensure detached from Body001 first
            if o in body001.Group:
                body001.removeObject(o)
        except Exception:
            pass
        try:
            doc.removeObject(o.Name)
        except Exception as e:
            print(f"cleanup {o.Name} failed: {e}")
body001.Tip = None
doc.recompute()
print(f"cleanup done, Body001.Group={body001.Group}")

# 2. maps, Role-based plane mapping (Name-based, Role stable)
plane_map = {
    "XY_Plane": "XY_Plane001",
    "XZ_Plane": "XZ_Plane001",
    "YZ_Plane": "YZ_Plane001",
    "X_Axis": "X_Axis001",
    "Y_Axis": "Y_Axis001",
    "Z_Axis": "Z_Axis001",
}
order = [o.Name for o in body.Group]
print(f"order={order}")
name_map = {}

def mapped_support(src_support):
    out = []
    for obj, subs in src_support:
        new_name = plane_map.get(obj.Name, None)
        if new_name is None:
            # sketch-to-sketch external or already-mapped feature
            new_name = name_map.get(obj.Name, obj.Name)
        out.append((doc.getObject(new_name), tuple(subs)))
    return out

# 3. create in Group order (topologically safe for this model)
for old_name in order:
    src = doc.getObject(old_name)
    new_name = old_name + SUFFIX
    print(f"-- {old_name} ({src.TypeId}) -> {new_name}")
    if src.TypeId == "Sketcher::SketchObject":
        dst = doc.addObject(src.TypeId, new_name)
        # attachment first so placement solver has context
        dst.AttachmentSupport = mapped_support(src.AttachmentSupport)
        dst.MapMode = src.MapMode
        dst.MapReversed = src.MapReversed
        dst.AttachmentOffset = src.AttachmentOffset
        # geometry, then external via addExternal (ExternalGeometry is read-only), then constraints
        dst.Geometry = list(src.Geometry)
        if src.ExternalGeometry:
            for obj, subs in src.ExternalGeometry:
                # Sketch003 -> Sketch, must point to Sketch_B001
                target = name_map.get(obj.Name, obj.Name)
                for sub in tuple(subs):
                    dst.addExternal(target, sub)
        dst.Constraints = list(src.Constraints)
        dst.Placement = src.Placement
        body001.addObject(dst)
        name_map[old_name] = new_name
    elif src.TypeId in ("PartDesign::Pad", "PartDesign::Pocket"):
        dst = doc.addObject(src.TypeId, new_name)
        prof_obj, prof_sub = src.Profile
        new_prof = doc.getObject(name_map.get(prof_obj.Name))
        dst.Profile = (new_prof, list(prof_sub))
        # reference axis follows new sketch
        try:
            ra_obj, ra_sub = src.ReferenceAxis
            new_ra = doc.getObject(name_map.get(ra_obj.Name, ra_obj.Name))
            if new_ra:
                dst.ReferenceAxis = (new_ra, list(ra_sub))
        except Exception as e:
            print(f"  refaxis skip: {e}")
        dst.Length = src.Length
        dst.Type = src.Type
        dst.Reversed = src.Reversed
        dst.Midplane = src.Midplane
        dst.AlongSketchNormal = src.AlongSketchNormal
        try:
            dst.Refine = src.Refine
        except Exception:
            pass
        try:
            dst.AllowMultiFace = src.AllowMultiFace
        except Exception:
            pass
        # base must point to already-created upstream copy
        if src.BaseFeature is not None:
            dst.BaseFeature = doc.getObject(name_map.get(src.BaseFeature.Name))
        body001.addObject(dst)
        name_map[old_name] = new_name
    else:
        print(f"  skip unknown type {src.TypeId}")
    doc.recompute()
    print(f"  added, Body001.Group={[o.Name for o in body001.Group]}")

# 4. Tip + final recompute + verification
tail_new = name_map.get(body.Tip.Name)
body001.Tip = doc.getObject(tail_new)
doc.recompute()
print(f"Tip set to {tail_new}")
old_tip = body.Tip
new_tip = body001.Tip
print(f"OLD Tip {old_tip.Name}: Vol={old_tip.Shape.Volume:.3f} Area={old_tip.Shape.Area:.3f} F={len(old_tip.Shape.Faces)} E={len(old_tip.Shape.Edges)} V={len(old_tip.Shape.Vertexes)}")
print(f"NEW Tip {new_tip.Name}: Vol={new_tip.Shape.Volume:.3f} Area={new_tip.Shape.Area:.3f} F={len(new_tip.Shape.Faces)} E={len(new_tip.Shape.Edges)} V={len(new_tip.Shape.Vertexes)}")
print(f"Body001.Group={[o.Name for o in body001.Group]}")
print("DONE")
