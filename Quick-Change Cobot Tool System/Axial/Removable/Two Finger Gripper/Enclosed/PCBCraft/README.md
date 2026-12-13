# Parallel 60 · PCBCraft review

Open a project in PCBCraft and select **Layout** to inspect the copper. Each file includes its schematic and footprint definitions.

| Project | What to inspect | Electrical pads | Tracks | Vias |
|---|---|---:|---:|---:|
| [GripPower.pc](GripPower.pc) | Ø78 mm board, Ø12 mm cable passage and four bridge tie slots | 28 | 50 | 3 |
| [Wrist.pc](Wrist.pc) | Ø46 mm adapter, two Mill-Max headers facing the wrist and six tool probes | 52 | 40 | 6 |
| [Tool.pc](Tool.pc) | Removable contact targets and four lead pads | 20 | 16 | 6 |

These editable copies came from the [E1 KiCad projects](../README.md#kicad-projects) using PCBCraft 0.2.0 with both the board and schematic supplied. Edits stay in the application where they were made. Keep KiCad as the fabrication reference. Reimport into new filenames to preserve any PCBCraft changes.

## Import checks

- All 100 pin assignments, 106 track segments, 15 vias and six mounting holes matched the source. PCBCraft approximates circular edges with chords within 0.01 mm. The physical dielectric stack was unspecified.
- PCBCraft omitted some drawing and footprint artwork. The two front silk polarity bars for D1 and C2 were restored on GripPower using the original KiCad coordinates. Check polarity against the [power assembly notes](../Electronics/Power/README.md) and verify component markings before assembly.
- The native board design check and schematic no-connect check returned zero findings on all three saved files. A trial export included four vertical 2 × 4 mm non-plated slots and the centre cutout on GripPower. The Tool contact pads had no paste. Only the six fitted probe pads and the 16 header pads had paste on Wrist.
- These are digital checks. No boards have been built or powered. Keep J6 disconnected, all [wrist jumper positions](../Electronics/Wrist/LinkWorksheet.csv) open and GripPower R1 unpopulated pending verification.

The desktop [MCP connection](https://github.com/tangency-labs/pcbcraft/blob/v0.2.0/docs/mcp.md#live-mcp-in-the-desktop-editor) is local to the open editor session. No credentials are stored in these projects.
