import cadquery as cq
from cadquery import exporters

length = 10.0
width = 1.0
height = 5.0
hole_diameter = 0.5

solid = cq.Workplane("XY").box(length, width, height)

solid = (
    solid.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .pushPoints([(length/4 - length/2, 0)])
    .hole(hole_diameter)
)

solid = (
    solid.faces(">X")
    .workplane(centerOption="CenterOfMass")
    .pushPoints([(0, 0)])
    .hole(hole_diameter)
)

show_object(solid)
exporters.export(solid, "../stl/03_box_with_holes.stl")


