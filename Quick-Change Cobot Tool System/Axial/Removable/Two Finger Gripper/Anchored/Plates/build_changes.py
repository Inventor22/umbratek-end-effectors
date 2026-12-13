"""Build only the F3 plates, using the F2 layout and Bambu Studio checks."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent


def configure():
    # Load a private copy so other builds keep their own paths and plate list.
    shared = HERE.parents[1] / "PETG" / "Plates" / "build_plates.py"
    spec = spec_from_file_location("anchored_plate_tools", shared)
    tools = module_from_spec(spec)
    sys.modules[spec.name] = tools
    original = sys.dont_write_bytecode
    try:
        sys.dont_write_bytecode = True
        spec.loader.exec_module(tools)
    finally:
        sys.dont_write_bytecode = original
    tools.HERE = HERE
    tools.STLS = HERE.parent / "STLs"
    tools.PLATES = (
        tools.Plate("00 Anchor test", (("Yoke sample", "Deck sample"),)),
        tools.Plate("03 Anchored palm", (("Anchored palm",),), support=True),
        tools.Plate("04 Gears and links",
                    (("Left drive", "Outer link", "Outer link", "Right driven"),),
                    height="0.16", infill=55),
        tools.Plate("05 Front yoke", (("Front yoke",),)),
        tools.Plate("05B Jaw pair", (("../../PETG/STLs/Left jaw",
                                      "../../PETG/STLs/Right jaw"),)),
    )

    # Shared F2 jaws retain their original files and orientation. Keep the
    # folder prefixes out of the slicer's object tree.
    original_layout = tools.layout

    def layout(plate):
        return [(Path(name).name, mesh) for name, mesh in original_layout(plate)]

    tools.layout = layout
    return tools


if __name__ == "__main__":
    configure().run()
