from solid import *
from solid.utils import *


boxes = import_scad("mcad/boxes.scad")

INCH_TO_MM = 25.4

shell_scale = 6 * INCH_TO_MM
shell = color([1, 1, 0], 0.3)(boxes.roundedCube([
    shell_scale,
    shell_scale,
    0.5 * INCH_TO_MM,
], 0.001 * INCH_TO_MM, False, True))

hole_scale = 5.5 * INCH_TO_MM
hole = color([0, 1, 1], 0.3)(
    translate([ - hole_scale / 2, - hole_scale / 2, - 1 * INCH_TO_MM])(
        cube([
    hole_scale,
    hole_scale,
    2 * INCH_TO_MM,
])))

frame = shell - hole


if __name__ == "__main__":
    file_out = scad_render_to_file(frame, "out/carina-frame.scad", include_orig_code=True)
    print(f"{__file__}: SCAD file written to: \n{file_out}")
