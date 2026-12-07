# inspection sketches and features - run via mcp execute_code
doc = FreeCAD.getDocument("PartDesignExample")
print("== SKETCH SUPPORT/MODE ==")
for n in ["Sketch", "Sketch001", "Sketch002", "Sketch003"]:
    s = doc.getObject(n)
    sup = [(o.Name, tuple(sub)) for o, sub in s.AttachmentSupport]
    ext = [(o.Name, tuple(sub)) for o, sub in s.ExternalGeometry] if s.ExternalGeometry else []
    print(f"{n}: support={sup} MapMode={s.MapMode} MapReversed={s.MapReversed} Offset={s.AttachmentOffset} Placement={s.Placement} GeomN={len(s.Geometry)} ConstrN={len(s.Constraints)} Fully={s.FullyConstrained} Ext={ext}")
    for g in s.Geometry:
        print(f"  G: {g}")
    for c in s.Constraints:
        print(f"  C: {c} First={c.First} Second={c.Second} Third={c.Third} Value={c.Value if hasattr(c, 'Value') else ''}")

print()
print("== FEATURES ==")
for n in ["Pad", "Pocket", "Pocket001", "Pocket002"]:
    o = doc.getObject(n)
    prof, sub = o.Profile
    print(f"{n}: Profile={prof.Name} Base={(o.BaseFeature.Name if o.BaseFeature else None)} Length={o.Length} Type={o.Type} Rev={o.Reversed} Mid={o.Midplane} AlongN={o.AlongSketchNormal} Refine={o.Refine} Vis={o.Visibility}")
