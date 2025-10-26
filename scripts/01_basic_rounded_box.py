import cadquery as cq
from cadquery import exporters

solid = cq.Workplane("XY").box(10, 15, 10).edges().fillet(1)

show_object(solid)
exporters.export(solid, "../stl/01_basic_rounded_box.stl")


