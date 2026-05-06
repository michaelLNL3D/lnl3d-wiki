---
hide:
  - toc
---

{{ guide_header(
    "Nozzle Replacement Guide",
    models="Vulcan D3 / TL-D3 Pro / TL-D5 / TL-D6",
    time="10–15 minutes",
    difficulty="moderate"
) }}

{{ guide_requirements(
    tools=[
        "7mm wrench or socket",
        "6mm wrench (to hold heater block)",
        "Heat-resistant gloves",
        "Brass wire brush (optional)",
    ],
    parts=[
        'Replacement MK8 nozzle (0.4mm standard) — <a href="https://www.lnl3d.com">$2.00 from LNL3D Store</a>',
    ],
) }}

{{ step(1, "Heat the Nozzle",
    images=["assets/hardware/mechanical.png", "assets/hardware/optical.png"],
    bullets=[
        "Navigate to the LCD menu: <strong>Settings</strong> → <strong>Temperature</strong>",
        "Set the nozzle temperature to <strong>240°C</strong> — this softens filament residue in the threads",
        "Wait for the printer to reach target temperature",
    ],
    warning="<strong>Hot surface!</strong> The nozzle, heater block, and surrounding components will be extremely hot. Always wear heat-resistant gloves when working near the hotend.",
) }}

{{ step(2, "Stabilize the Heater Block",
    images=["assets/hardware/2209.png", "assets/hardware/4988.png"],
    bullets=[
        "With the <strong>6mm wrench</strong>, gently grip the heater block to prevent it from rotating",
        "Hold firmly but do not over-tighten — the heater block is aluminum and can deform",
    ],
    info="If you have an IDEX printer with dual hotends, make sure you're working on the correct nozzle (T0 = left, T1 = right).",
) }}

{{ step(3, "Remove the Old Nozzle",
    images=["assets/hardware/DWN.png", "assets/hardware/TJC.png"],
    bullets=[
        "Using the <strong>7mm wrench</strong>, turn the nozzle <strong>counter-clockwise</strong> to loosen",
        ("red", "If the nozzle won't budge, do NOT force it — ensure the hotend is fully at temperature (240°C)"),
        ("orange", "Unscrew completely and set aside on a heat-resistant surface"),
        ("yellow", "Inspect the removed nozzle — if the opening is visibly wider than 0.4mm or deformed, it was worn and due for replacement"),
    ],
    danger="<strong>Do not remove the nozzle while cold!</strong> Hardened filament acts as threadlocker. Removing cold risks stripping the threads in the heater block.",
) }}

{{ step(4, "Install the New Nozzle",
    images=["assets/hardware/TJC.png", "assets/hardware/mechanical.png"],
    bullets=[
        "Thread the new nozzle in <strong>by hand</strong> first (clockwise) to avoid cross-threading",
        "Once finger-tight, use the <strong>7mm wrench</strong> to tighten approximately <strong>1/4 turn past finger-tight</strong>",
        "Continue holding the heater block with the 6mm wrench while tightening",
    ],
    info="<strong>Don't over-tighten.</strong> The nozzle seats against the PTFE tube (or heatbreak in all-metal hotends). About 1–1.5 N·m of torque is sufficient. Over-tightening can crack the heater block.",
) }}

{{ step(5, "Verify the Installation",
    images=["assets/hardware/xloader.png"],
    bullets=[
        "From the LCD menu, extrude <strong>50mm of filament</strong> manually to verify flow",
        ("green", "<strong>Good:</strong> Filament flows smoothly straight down from the nozzle"),
        ("red", "<strong>Bad:</strong> Filament curls, oozes from the threads, or doesn't extrude at all"),
        "If filament leaks from the threads, tighten slightly more (while hot)",
        "Allow the printer to cool down before printing",
    ],
) }}

{{ guide_footer(
    links=[
        ("Your First Print", "/getting-started/first-print/"),
        ("Vulcan Firmware Guide", "/firmware/"),
    ],
    message="Nozzle Replacement Complete",
) }}
