# Tenlog Specifications

Pinouts, specifications, and technical reference for the Tenlog/LNL3D printer ecosystem.

## Printer Comparison

| Spec | Vulcan D3 | TL-D3 Pro | TL-D5 Pro | TL-D6 Pro | TL-H2 |
|------|-----------|-----------|-----------|-----------|-------|
| **Build Volume** | 300×300×350 mm | 300×300×350 mm | 300×300×350 mm | 300×300×350 mm | 300×300×350 mm |
| **Extruders** | Dual IDEX | Dual IDEX | Dual IDEX | Dual IDEX | Dual |
| **Extruder Type** | BMG Direct Drive | BMG Direct Drive | BMG Direct Drive | BMG Direct Drive | Direct Drive (BMG upgrade available) |
| **Nozzle Diameter** | 0.4 mm (MK8) | 0.4 mm (MK8) | 0.4 mm (MK8) | 0.4 mm (MK8) | 0.4 mm (MK8) |
| **Filament Diameter** | 1.75 mm | 1.75 mm | 1.75 mm | 1.75 mm | 1.75 mm |
| **Max Nozzle Temp** | 260°C | 260°C | 260°C | 260°C | 260°C |
| **Max Bed Temp** | 100°C | 100°C | 100°C | 100°C | 100°C |
| **Firmware** | Vulcan (Marlin 2) | Tenlog / Vulcan | Tenlog / Vulcan | Tenlog / Vulcan | Tenlog / Vulcan |
| **Mainboard** | 8-bit Tenlog | 8-bit Tenlog | 8-bit Tenlog | 8-bit Tenlog | 8-bit Tenlog |
| **Display** | DWIN LCD | TJC or DWIN LCD | TJC or DWIN LCD | TJC or DWIN LCD | TJC or DWIN LCD |
| **Connectivity** | USB-B, SD Card | USB-B, SD Card | USB-B, SD Card | USB-B, SD Card | USB-B, SD Card |
| **Frame** | Aluminum extrusion | Aluminum extrusion | Aluminum extrusion | Aluminum extrusion | Aluminum extrusion |
| **Power Supply** | 350W or 600W | 350W or 600W | 350W or 600W | 350W or 600W | 350W or 600W |
| **Input Voltage** | 110V / 220V (switchable) | 110V / 220V (switchable) | 110V / 220V (switchable) | 110V / 220V (switchable) | 110V / 220V (switchable) |

## Mainboard Pinout

The 8-bit Tenlog mainboard is used across all models. Key connectors:

| Connector | Purpose | Notes |
|-----------|---------|-------|
| X1 Motor | Left extruder X-axis stepper | 4-pin JST |
| X2 Motor | Right extruder X-axis stepper | 4-pin JST |
| Y Motor | Bed Y-axis stepper | 4-pin JST |
| Z1 Motor | Left Z-axis stepper | 4-pin JST |
| Z2 Motor | Right Z-axis stepper | 4-pin JST |
| E1 Motor | Extruder 1 feeder stepper | 4-pin JST |
| E2 Motor | Extruder 2 feeder stepper | 4-pin JST |
| VGA 1 | Extruder 1 hotend (heater, thermistor, fan) | 15-pin VGA |
| VGA 2 | Extruder 2 hotend (heater, thermistor, fan) | 15-pin VGA |
| LCD | Display data + touch | Ribbon cable |
| USB-B | Firmware upload / serial | CH340 chipset |
| SD Card | G-code file storage | Standard SD |
| Bed Heater | Heated bed power | High-current connector |
| Bed Thermistor | Bed temperature sensor | 2-pin JST |
| PSU Input | Main power from PSU | Screw terminal |

## Stepper Drivers

Two driver types are used depending on the production batch:

| Driver | Chip | Heatsink Color | Operating Mode |
|--------|------|----------------|----------------|
| **TMC2209** | Trinamic TMC2209 | Blue | UART (silent) |
| **A4988** | Allegro A4988 | Silver | Step/Dir (standard) |

!!! info "How to identify your driver"
    Power off the printer, remove the bottom panel, and look at the stepper driver modules on the mainboard. TMC2209 drivers have **blue heatsinks**; A4988 drivers have **silver heatsinks**.

## LCD Display Types

| Display | UI Version Prefix | Board Color | Notes |
|---------|-------------------|-------------|-------|
| **TJC** | 1.2.x | Blue PCB | Older production runs |
| **DWIN** | 1.3.x | Green PCB | Current production, required for Vulcan firmware |

Check your display type in **Settings → About** on the printer LCD.

## Compatible Slicers

| Slicer | Compatibility | Notes |
|--------|--------------|-------|
| Ultimaker Cura | Fully supported | Recommended — set up as custom printer with dual extruders |
| PrusaSlicer | Fully supported | Configure as custom printer (300×300×350, 2 extruders) |
| OrcaSlicer | Fully supported | Fork of PrusaSlicer with additional features |
| Simplify3D | Compatible | Requires manual dual-extruder configuration |

## Recommended Print Settings (PLA)

| Setting | Value |
|---------|-------|
| Nozzle Temperature | 190–210°C |
| Bed Temperature | 55–65°C |
| Print Speed | 50–80 mm/s |
| Layer Height | 0.12–0.28 mm |
| Retraction Distance | 1.0–2.0 mm (direct drive) |
| Retraction Speed | 25–35 mm/s |
| Infill | 15–20% (standard parts) |

*[IDEX]: Independent Dual Extrusion — each extruder moves independently on its own carriage
*[BMG]: Bondtech Mini Geared — a dual-drive extruder with superior filament grip
*[DWIN]: Display Win — a type of LCD display module
*[TJC]: Taojingchi — a type of LCD display module
*[PLA]: Polylactic Acid — the most common 3D printing filament
