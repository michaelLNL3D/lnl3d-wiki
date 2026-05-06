---
hide:
  - toc
---

{{ guide_header(
    "Unboxing & Assembly",
    models="Vulcan D3 / TL-D3 Pro / TL-D5 / TL-D6",
    time="30–45 minutes",
    difficulty="easy"
) }}

{{ guide_requirements(
    tools=[
        "4mm Allen wrench (included)",
        "2.5mm Allen wrench (included)",
        "Screwdriver (included)",
    ],
    parts=[
        "All items from the box — see Step 2 for a complete parts checklist",
    ],
) }}

{{ step(1, "Unpack the Printer",
    images=["assets/getting-started/unboxing/printer-base.jpg", "assets/getting-started/unboxing/accessory-box.jpg", "assets/getting-started/unboxing/test-filament.jpg"],
    bullets=[
        "Remove the outer box and lift out the foam packing material",
        "Carefully lift the <strong>Printer Base</strong> (Part 1) out of the box and place it on a <strong>stable, level surface</strong>",
        "Remove the <strong>ZJX Gantry Assembly</strong> (Part 2) and set it nearby",
        "Locate the <strong>Dual Extruder & Nozzle Kits</strong> (Part 3)",
        "Find the <strong>Accessory Box</strong> (Part 9) — it contains 3 plastic bags of hardware and tools",
        "Set aside the <strong>Filament Box</strong> (Part 4) with your two test filament spools",
    ],
    warning="The printer base weighs approximately <strong>14 kg (30.8 lbs)</strong>. Use both hands and lift with your legs.",
    info="Keep all packing material until you've verified everything works. You'll need it if a return or exchange is required.",
) }}

{{ step(2, "Verify All Parts",
    images=["assets/getting-started/unboxing/parts-list-diagram.jpg", "assets/getting-started/unboxing/hardware-bags.jpg", "assets/getting-started/unboxing/tools-accessories.jpg"],
    bullets=[
        'Check off each item against the list below. If anything is missing, contact <strong>support@lnl3d.com</strong> immediately.<br><br><strong style="font-size:1.1em;">What\'s in the Box</strong><table class="parts-table"><thead><tr><th>#</th><th>Part</th><th>Qty</th></tr></thead><tbody><tr><td>1</td><td>Printer Base</td><td>1</td></tr><tr><td>2</td><td>ZJX Gantry Assembly</td><td>1</td></tr><tr><td>3</td><td>Dual Extruder &amp; Nozzle Kits</td><td>1 set</td></tr><tr><td>4</td><td>Filament Box</td><td>1</td></tr><tr><td>5</td><td>Test Filament — Spool 1 (random color)</td><td>1</td></tr><tr><td>6</td><td>Test Filament — Spool 2 (random color)</td><td>1</td></tr><tr><td>7</td><td>Black Cable Ties</td><td>bundle</td></tr><tr><td>8</td><td>Decorative Trim</td><td>1</td></tr><tr><td>27</td><td>Filament Runout Sensor</td><td>2</td></tr><tr><td>30</td><td>Filament Holder</td><td>2</td></tr><tr><td>33</td><td>Power Cable</td><td>1</td></tr><tr><td>34</td><td>USB Cable (1.5m)</td><td>1</td></tr><tr><td>29</td><td>SD Card &amp; SD Card Reader</td><td>1</td></tr></tbody></table>',
        '<strong style="font-size:1.1em;">Accessory Box — Bag 1 (Fasteners)</strong><table class="parts-table"><thead><tr><th>#</th><th>Part</th><th>Qty</th></tr></thead><tbody><tr><td>10</td><td>M5×25 Screw</td><td>5</td></tr><tr><td>11</td><td>M5 Spring Washer</td><td>5</td></tr><tr><td>12</td><td>M3×15 Screw</td><td>9</td></tr><tr><td>13</td><td>M4 T-Nut</td><td>5</td></tr><tr><td>14</td><td>M4×8 Screw</td><td>5</td></tr></tbody></table>',
        '<strong style="font-size:1.1em;">Accessory Box — Bag 2 (Spare Parts)</strong><table class="parts-table"><thead><tr><th>#</th><th>Part</th><th>Qty</th></tr></thead><tbody><tr><td>16</td><td>0.4mm Nozzle (spare)</td><td>1</td></tr><tr><td>17</td><td>73mm PTFE (Teflon) Tube</td><td>1</td></tr><tr><td>18</td><td>0.4mm Nozzle Cleaning Needle</td><td>1</td></tr><tr><td>19</td><td>1.5mm Wire Needle</td><td>1</td></tr><tr><td>28</td><td>Nozzle Cleaning Kit</td><td>1</td></tr><tr><td>36</td><td>Brass Cleaning Brush</td><td>2</td></tr></tbody></table>',
        '<strong style="font-size:1.1em;">Accessory Box — Bag 3 (Tools)</strong><table class="parts-table"><thead><tr><th>#</th><th>Part</th><th>Qty</th></tr></thead><tbody><tr><td>15</td><td>Open-Ended Spanner</td><td>1</td></tr><tr><td>20</td><td>Screwdriver</td><td>2</td></tr><tr><td>21</td><td>Allen Wrench Set (1.5 / 2 / 2.5 / 3 / 4mm)</td><td>1 set</td></tr><tr><td>31</td><td>15-Pin VGA Cable</td><td>2</td></tr><tr><td>32</td><td>Diagonal Pliers</td><td>1</td></tr><tr><td>35</td><td>Blade</td><td>1</td></tr></tbody></table>',
    ],
    info="Keep all spare parts (Bag 2) in a safe place — you'll need them for future maintenance.",
) }}

{{ step(3, "Mount the Gantry Assembly",
    images=["assets/getting-started/unboxing/gantry-mounted-rear.jpg", "assets/getting-started/unboxing/gantry-mount-holes.jpg"],
    bullets=[
        "Position the <strong>ZJX Gantry Assembly</strong> (Part 2) on top of the Printer Base (Part 1)",
        ("red", "The drive motors must face toward the <strong>rear</strong> of the printer"),
        "Align the four mounting holes on each side of the gantry with the base",
        "Using the <strong>4mm Allen wrench</strong> (Part 22), insert <strong>4× M5×25 screws</strong> (Part 10) with <strong>M5 spring washers</strong> (Part 11) — two screws per side",
        "Tighten firmly but do not over-torque — the frame is aluminum extrusion",
    ],
    warning="Do not power on the printer until assembly is fully complete and all cables are connected.",
) }}

{{ step(4, "Install the Dual Extruders",
    images=["assets/getting-started/unboxing/both-extruders-front.jpg", "assets/getting-started/unboxing/e1-on-rail.jpg", "assets/getting-started/unboxing/extruder-e1.jpg", "assets/getting-started/unboxing/extruder-e2.jpg"],
    bullets=[
        "Slide each extruder onto its carriage rail on the X-axis gantry",
        "Using the <strong>2.5mm Allen wrench</strong> (Part 24), secure each extruder with <strong>M3×15 screws</strong> (Part 12) — 4 screws per extruder",
        "Gently slide each extruder left and right to confirm smooth, free movement along the rail",
        ("green", "Good: both extruders glide smoothly with no binding or wobble"),
        ("red", "Bad: grinding, stiffness, or play — loosen and re-seat before tightening"),
    ],
) }}

{{ step(5, "Install Filament Runout Sensors",
    images=["assets/getting-started/unboxing/e2-blue-led.jpg", "assets/getting-started/unboxing/fully-assembled.jpg"],
    bullets=[
        "Mount a <strong>Filament Runout Sensor</strong> (Part 27) on each filament holder bracket",
        "Plug the sensor cable into the connector on the corresponding extruder",
        ("blue", "A <strong>blue LED indicator</strong> will light up on the sensor when it's properly connected and filament is loaded"),
        "Later, you'll thread filament through the sensor before it enters the extruder",
    ],
    info="The runout sensor pauses your print if the filament runs out or breaks, giving you a chance to reload without losing the print.",
) }}

{{ step(6, "Attach the Nozzle Cleaning Brushes",
    images=["assets/getting-started/unboxing/xaxis-rail.jpg"],
    bullets=[
        "Using an Allen wrench and two screws, mount a <strong>Brass Cleaning Brush</strong> (Part 36) to each side of the extruder assembly",
        "After tightening the screws, manually slide the nozzle across the brush to verify clearance",
        ("orange", "The brush should make light contact with the nozzle tip — not so tight that it resists movement"),
    ],
    info="These brushes automatically wipe the nozzle during tool changes in IDEX mode, preventing ooze from contaminating your prints.",
) }}

{{ step(7, "Connect All Cables",
    images=["assets/getting-started/unboxing/rear-cables.jpg", "assets/getting-started/unboxing/gantry-mounted-rear.jpg"],
    bullets=[
        "Locate the <strong>yellow tags</strong> on each cable — they identify which axis or component the cable connects to",
        "Connect <strong>X1</strong> cable to the X1 stepper motor, and the second X1 cable to the X1 stop sensor",
        "Connect <strong>Z1</strong> cable to the Z1 stepper motor, and the second Z1 cable to the Z1 stop sensor",
        "Repeat for the other side (X2, Z2)",
        "Connect <strong>Extruder 1</strong> to Connector 1 on the back of the printer using a <strong>15-Pin VGA Cable</strong> (Part 31)",
        "Connect <strong>Extruder 2</strong> to Connector 2 with the second VGA cable",
        "Plug in the <strong>Power Cable</strong> (Part 33) at the rear of the machine",
    ],
    danger="<strong>Never plug or unplug cables while the printer is powered on!</strong> Hot-plugging can damage the mainboard or stepper drivers.",
    warning="Ensure all connector pins are aligned before pushing in. Forcing a misaligned connector can bend pins.",
) }}

{{ step(8, "Check the Voltage Switch",
    images=["assets/getting-started/unboxing/voltage-switch.jpg"],
    bullets=[
        "Locate the <strong>voltage selector switch</strong> on the rear of the printer near the power inlet",
        ("red", "Set to <strong>110V</strong> for North America (US, Canada, Mexico)"),
        ("blue", "Set to <strong>220V</strong> for Europe, Asia, and most other regions"),
        "Double-check this <strong>before</strong> powering on — incorrect voltage can damage the power supply",
    ],
    danger="<strong>Using the wrong voltage setting will damage the printer's power supply.</strong> Verify your local mains voltage and set the switch accordingly before the first power-on.",
) }}

{{ step(9, "Power On & Initial Check",
    images=["assets/lcd/home.jpg", "assets/lcd/tools.jpg", "assets/getting-started/unboxing/assembled-front.jpg"],
    bullets=[
        "Flip the power switch on the rear of the printer to <strong>ON</strong>",
        "The LCD display should light up and show the main menu within a few seconds",
        ("green", "Good: display shows the home screen with temperature readings and menu options"),
        ("red", "Bad: no display, flickering, or error screen — power off and recheck all cable connections"),
        "Verify that both extruder temperature readings show room temperature (~20–25°C)",
        "Verify the heated bed temperature reads room temperature",
    ],
    info="If everything looks good, you're ready to proceed to <strong>bed leveling</strong> and your <strong>first print</strong>!",
) }}

{{ step(10, "Register Your Warranty",
    images=["assets/getting-started/unboxing/assembled-front.jpg"],
    bullets=[
        'Go to <a href="https://www.lnl3d.com" target="_blank"><strong>LNL3D.com</strong></a> and create an account',
        "Navigate to the <strong>Product Warranties</strong> section in your account dashboard",
        "Add your printer using the serial number found on the label at the rear of the machine",
        "Registering ensures you receive full warranty coverage and access to firmware updates",
    ],
) }}

{{ guide_footer(
    links=[
        ("Your First Print", "/getting-started/first-print/"),
        ("Vulcan Firmware Guide", "/firmware/"),
    ],
    message="Assembly Complete — Your Vulcan is ready!",
) }}
