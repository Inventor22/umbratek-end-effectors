# ROBOTIS DYNAMIXEL Communication Bridge 902-0180-000

The enclosed gripper reserves **38 × 14 × 12 mm** (length × width × height) for the bridge with the four mounting ears removed at the V-cuts. Its centreline is X = 17 mm, with the two cable exits along ±Y. This is an inferred clearance envelope. I found no manufacturer STEP or dimensioned board drawing.

The [ROBOTIS front layout](https://docs.robotis.com/assets/images/dxl_bridge_layout_front-2c081c8ef624df2805b3c642e5fb5ad1.webp) shows three pin intervals spanning about 106 pixels on the four-pin connector. Using the [JST EH pitch of 2.5 mm](https://www.jst-mfg.com/product/pdf/eng/eEH.pdf) gives about 14 pixels/mm. The 505-pixel overall length and 174-pixel spacing between the V-cuts suggest roughly 36 × 12.5 mm after trimming. The full board spans about 24 mm across the ears. The 12 mm height allowance is a design estimate. The photo cannot confirm height, mounting-hole positions or tolerances.

The [ROBOTIS manual](https://docs.robotis.com/docs/parts/interface/dxl_bridge/) names top-entry B3B-EH-A and B4B-EH-A headers, while the photo shows pins pointing out of opposite short ends. The model follows the photo. **Before making the carrier**, measure the actual trimmed board, solder tails and plugged height. Check the exit direction of both EHR-03 and EHR-04 plugs, wire bends, lid clearance and retention on insulated board edges. The envelope excludes cables and mating plugs. Removing the ears eliminates all four mounting holes.

The two VDD pins are connected on the bridge. Keep raw wrist power off that shared rail when supplying the XL330 from regulated 5 V. The bridge converts electrical signalling between RS-485 and TTL. The controller must still provide DYNAMIXEL packets.
