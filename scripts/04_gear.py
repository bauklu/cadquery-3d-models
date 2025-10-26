import cadquery as cq
from cadquery import exporters

import math

outer_diameter = 20.0
thickness = 5.0
center_hole_d = 5.0
small_hole_d = 1.0 
holes_count = 8
hole_circle_r = 6.0

solid = cq.Workplane("XY").circle(outer_diameter / 2).extrude(thickness)
solid = solid.faces(">Z").workplane(centerOption="CenterOfMass").hole(center_hole_d)


points = [
    (math.cos(2 * math.pi * i / holes_count) * hole_circle_r,
     math.sin(2 * math.pi * i / holes_count) * hole_circle_r)
    for i in range(holes_count)
]
solid = (
    solid.faces(">Z")
         .workplane(centerOption="CenterOfMass")
         .pushPoints(points)
         .hole(small_hole_d)
)

show_object(solid)
exporters.export(solid, "../stl/04_gear.stl")


