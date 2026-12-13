"""Build only the F4 plates, using the F2 layout and Bambu Studio checks."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys
from contextlib import redirect_stdout
from io import StringIO

HERE = Path(__file__).resolve().parent


def configure():
    # Load a private copy so other builds keep their own paths and plate list.
    shared = HERE.parents[1] / "PETG" / "Plates" / "build_plates.py"
    spec = spec_from_file_location("monolithic_plate_tools", shared)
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
        tools.Plate("00 Seat test", (("Seat sample", "Retaining cap", "Retaining cap"),)),
        tools.Plate("03 Integral cradle", (("Integral cradle",), ("Retaining cap",)), support=True),
    )
    # Generating trees from the exposed rear towers leaves room to support
    # the front web without routing branches through the pivot bores.
    standard_profiles = tools.profiles

    def profiles(plate):
        printer, process, filament = standard_profiles(plate)
        if plate.support:
            process.update(
                support_on_build_plate_only="0",
                support_critical_regions_only="1",
                tree_support_branch_diameter="5",
                support_object_xy_distance="0.75",
                support_object_first_layer_gap="0.65",
            )
        return printer, process, filament

    # F2 labels all 03 projects as bed-only. Publish the F4 setting here.
    check = tools.slice_plate

    def slice_plate(studio, plate, parts):
        with redirect_stdout(StringIO()):
            result = check(studio, plate, parts)
        if plate.support:
            result["support"] = "critical tree on model and bed"
        print(result, flush=True)
        return result

    tools.profiles = profiles
    tools.slice_plate = slice_plate
    return tools


if __name__ == "__main__":
    configure().run()
