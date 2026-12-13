# Outboard support for the drive sector

The fourth support sits coaxially with the XL330 horn. A steel journal turns with the gear. A ball bearing carries radial reaction into the front yoke. The horn screws still transmit torque. The printed stop and retaining ring limit migration. They are not thrust bearings.

## Purchased parts

One of each. Confirm dimensions against the items in hand, especially the flange.

| Part | Geometry in CAD | Fit to check |
|---|---|---|
| [NSK MF105ZZ](https://www.nsk.com/engineering/products/bearings/ball-bearings/deep-groove-ball-bearings/extra-small-ball-bearings-and-miniature-ball-bearings-metric-series-with-flamge/mf105zz-esm-md-wf.html) | Shielded, 5 × 10 × 4 mm. Flange Ø11.6 × 0.8 mm. | The flange faces the gear. Finish the housing seat to the measured OD. Keep the corner radius under the flange within NSK’s 0.15 mm limit. |
| [TR Fastenings TR00033981-000](https://www.trfastenings.com/Products/Catalogue/pins-and-keys/Pins/Parallel-Dowel/ISO2338-h8-Tolerance/TR00033981-000) | Steel parallel pin, ISO 2338 h8, Ø5 × 12 mm. End chamfers are representative. | Select a measured pin that slides into the inner ring without force or perceptible shake. Check its actual length. Keep it fixed in the printed drive sector. |
| [American Ring DIN472-013](https://www.americanring.com/products/snap-ring.aspx?item=DIN472-013&units=metric) | 13 mm internal circlip, 1 mm thick. The CAD shows a simplified installed shape with a Ø6.4 mm clearance envelope. | Confirm the full circumference has seated. The manufacturer's metal groove strength calculation does not apply to printed PETG. |

## Fit and assembly

The [source](../f3_bearing.py) uses the local palm frame. The centre line is X −18, Z 57.5 mm. Positive Y points out through the front yoke. All dimensions below are in mm.

1. **Print and inspect.** The yoke starts at Y 8 with the ring recess on the bed. Check the shallow Ø13.60 × 1.10 groove at Y 8.90–10.00 and the roof around the Ø3.2 hole. The final cap overhangs the bore by 3.4 mm per side. Check the sliced paths and allow for support removal through the gear side if needed. The ring groove is only 0.30 deep radially. A burr, string, first-layer expansion or undersized groove can prevent engagement. Gauge and finish the feature if necessary. Reject an incomplete seat. The bearing and journal fits are nominal CAD dimensions. Printed polymer alone cannot be assumed to hold precision fits.
2. **Prepare the drive off the servo.** Keep the 45° stop inside the Ø5 pilot. The small central opening is intentional. Finish only the straight part of the bore. Press the selected pin into the supported gear with a light retaining fit, leaving 6.75 projecting from the front face and 5.25 embedded. Verify the fit on scrap first. The pin should stay put when the yoke slides off. If it rocks or turns in the plastic, correct the bore. Avoid driving the pin against the thin stop or transferring installation force to the servo.
3. **Assemble the yoke separately.** Insert the bearing from the inner face, cylindrical end first, using force on the outer ring only. Seat the flange against the shelf at Y 10.95. Fit the circlip with internal pliers. The bearing extends from Y 10.15 to 14.15. The nearest nominal gap to the installed ring is 0.15 at the groove limit. Verify the ring clears the rotating inner race.
4. **Assemble the linkage unpowered.** Bolt the sector to the horn and install the other links first. Slide the prepared yoke straight toward the servo along −Y. Match the journal and bearing by hand before tightening the anchors. The bearing can side-load the XL330 if the axes are offset. Never use the fasteners to pull a misaligned bearing into place. Compare hand motion with the yoke loose and fully seated. Check runout, drag and any shift at the horn or the printed stops through the full stroke. Withdraw the yoke along +Y for service.
5. **Check end float and retention.** Nominal pin ends are Y 2.25 and 14.25. The gear stop at 1.90 and yoke cap at 14.60 leave 0.35 at each end. Neither stop should rub. The Ø3.2 service holes allow a small drift to reach the journal if needed. On a separate fixture check the printed stop, the groove lip, journal migration, bearing slop, heat and creep over repeated cycles before loading. No assembly strength or service life has been established.

The horn is the [ROBOTIS STEP reference](../Compact/Vendor/README.md). Its central screw reaches about Y 0.465 within the Ø5 pilot. The inward taper begins at Y 0.80, leaving about 0.335 relief. Run `uv run f3_bearing.py` from the parent gripper directory to check the STEP readback, pin entry, capture, case, horn and four horn screws. The single bearing solid represents the installed envelope only. Clearance checks do not predict the load split between the servo and the yoke.
