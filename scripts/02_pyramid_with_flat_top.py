import cadquery as cq
from cadquery import exporters
base_x = 10.0   # длина по X
base_y = 20.0   # длина по Y (удлинённая!)
top_x = 4.0
top_y = 8.0
height = 8.0
wp = cq.Workplane("XY")
wp = wp.rect(base_x, base_y)
wp = wp.workplane(offset=height).rect(top_x, top_y)
solid = wp.loft(combine=True)
show_object(solid)
exporters.export(solid, "../stl/02_pyramid_with_flat_top.stl")


