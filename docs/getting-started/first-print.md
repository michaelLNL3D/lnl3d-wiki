# Your First Print

This guide walks you through your very first print on an LNL3D or Tenlog dual-extruder printer. By the end, you'll have a completed test print and a basic understanding of the printing workflow.

!!! info "Before You Begin"
    - [x] Printer is fully assembled and placed on a stable, level surface
    - [x] Power cable is connected and printer is powered on
    - [x] Filament is loaded into at least one extruder (left extruder = T0)
    - [x] Build plate is clean and free of debris

---

## Step 1. Prepare the Build Plate

A clean build surface is critical for first-layer adhesion.

=== "Glass Bed"

    !!! tip inline end "Pro Tip"
        A thin layer of glue stick on glass provides excellent adhesion for PLA and prevents prints from bonding too strongly.

    1. Remove the glass plate from the printer.
    2. Clean with isopropyl alcohol (IPA) and a lint-free cloth.
    3. Place back on the heated bed, ensuring it's seated flat against the corner clips.

=== "PEI / Magnetic Plate"

    !!! tip inline end "Pro Tip"
        Avoid touching the PEI surface with bare fingers — oils from your skin reduce adhesion.

    1. Wipe the surface with isopropyl alcohol before each print.
    2. Ensure the magnetic plate is aligned and seated flat.

---

## Step 2. Level the Bed (Tramming)

Proper bed tramming ensures your first layer is consistent across the entire build surface.

!!! warning "Don't Skip This Step"
    An uneven bed is the #1 cause of failed first prints. Take your time here.

1. From the printer's LCD menu, select **Settings** → **Leveling**.
2. The printer will home all axes.
3. Using the **four corner knobs** under the bed, adjust until a piece of standard printer paper has slight resistance when pulled between the nozzle and bed at each corner.
4. Repeat the process 2-3 times — adjusting one corner affects the others.

??? note "Using Vulcan Firmware?"
    If your printer runs Vulcan firmware, you have access to **mesh bed leveling** which compensates for minor surface irregularities. See the [Vulcan Firmware Guide](../firmware/index.md#mesh-leveling) for setup instructions.

---

## Step 3. Set Up Your Slicer

The slicer converts your 3D model (.STL file) into instructions your printer can follow (G-code).

=== "Cura (Recommended)"

    1. Download and install [Ultimaker Cura](https://ultimaker.com/software/ultimaker-cura/).
    2. On first launch, select **Add a non-networked printer**.
    3. Under **Custom**, add a new printer with these settings:

        | Setting | Value |
        |---------|-------|
        | Printer Name | LNL3D Vulcan (or your model) |
        | Build Volume X | 300 mm |
        | Build Volume Y | 300 mm |
        | Build Volume Z | 350 mm |
        | Nozzle Diameter | 0.4 mm |
        | Filament Diameter | 1.75 mm |
        | Heated Bed | ✅ Yes |
        | Number of Extruders | 2 |

    4. For your first print, use these beginner-friendly settings:

        | Setting | Value |
        |---------|-------|
        | Layer Height | 0.2 mm |
        | Print Speed | 60 mm/s |
        | Infill | 20% |
        | Supports | Off (for test cube) |
        | Bed Temperature | 60°C (PLA) |
        | Nozzle Temperature | 200°C (PLA) |

=== "PrusaSlicer"

    1. Download and install [PrusaSlicer](https://www.prusa3d.com/page/prusaslicer_424/).
    2. Go to **Printer Settings** → **General** and configure:
        - Bed shape: 300 × 300 mm
        - Max build height: 350 mm
        - Extruders: 2
        - Nozzle diameter: 0.4 mm
    3. Use the **0.20mm QUALITY** preset as a starting point.

---

## Step 4. Slice and Export

For your first print, we recommend a simple **20mm calibration cube** — it prints quickly and helps you verify your settings.

1. Download a [20mm Calibration Cube](https://www.thingiverse.com/thing:1278865) (or any simple .STL file).
2. Open the file in your slicer.
3. Click **Slice** and review the preview.
    - Confirm the first layer looks solid and even in the preview.
    - Check the estimated print time (should be ~20-30 minutes for a calibration cube).
4. Click **Save to File** and export the `.gcode` file to your SD card.

---

## Step 5. Start the Print

1. Insert the SD card into the printer's SD card slot (located on the side of the LCD or motherboard, depending on your model).
2. From the LCD menu, select **Print** → navigate to your file → **Select**.
3. The printer will:
    - Home all axes (X, Y, Z)
    - Heat the bed and nozzle to the temperatures in your G-code
    - Begin printing once target temperatures are reached

!!! warning "Watch the First Layer"
    Stay with your printer for the first few minutes. The first layer is the most critical part of any print.

    **Good first layer:**

    - Lines are evenly spaced and slightly squished together
    - Filament sticks to the bed without peeling
    - No gaps between lines

    **Bad first layer — nozzle too high:**

    - Lines are round and don't stick together
    - Filament drags or curls around the nozzle

    **Bad first layer — nozzle too low:**

    - Filament is transparent/paper-thin
    - Nozzle scrapes the bed
    - Extruder motor clicks (skipping steps)

---

## Step 6. Remove Your Print

Once the print completes:

1. Allow the bed to cool to room temperature.

    !!! tip ""
        Many prints will pop off the bed on their own as it cools. Be patient — forcing a print off a hot bed can damage the build surface.

2. If the print doesn't release on its own, use the included scraper tool at a shallow angle to gently lift an edge.
3. Inspect your calibration cube:

    | What to Check | Expected Result |
    |---------------|----------------|
    | Dimensions | 20 × 20 × 20 mm (±0.2 mm) |
    | Walls | Smooth, no gaps or bulging |
    | Top surface | Flat, no pillowing or gaps |
    | Bottom surface | Smooth, consistent first layer |
    | Corners | Sharp, no warping or lifting |

---

## What's Next?

Now that you've completed your first print, explore these guides to get more out of your printer:

- **[Loading & Changing Filament](loading-filament.md)** — Swap materials or colors
- **[IDEX: Dual Color Printing](../idex/dual-color.md)** — Print with both extruders
- **[Vulcan Firmware Features](../firmware/index.md)** — Mesh leveling, PID tuning, and more
- **[Print Quality Troubleshooting](../troubleshooting/print-quality.md)** — Fix common issues

---

!!! question "Need Help?"
    If you run into issues, contact LNL3D support:

    - **Email:** support@lnl3d.com
    - **Phone:** +1 760-566-7858
    - **Repair Service:** Available at our [San Marcos, CA location](https://www.lnl3d.com)
