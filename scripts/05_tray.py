import cadquery as cq
from cadquery import exporters

import math

outer_x = 20.0
outer_y = 15.0
outer_z = 5.0
wall_thickness = 1.0

outer = cq.Workplane("XY").box(outer_x, outer_y, outer_z)
inner = (
    cq.Workplane("XY")
    .box(outer_x - 2 * wall_thickness, outer_y - 2 * wall_thickness, outer_z)
)

solid = outer.cut(inner)


show_object(solid)
exporters.export(solid, "../stl/05_tray.stl")


