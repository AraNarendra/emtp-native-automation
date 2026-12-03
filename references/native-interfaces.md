# Native interface reference

## Python API
The vendor release history identifies a Python API beta in EMTP 4.4.0 (January 2024), with capabilities described as comparable to JavaScript. Later release notes mention Python examples and documentation. This establishes existence, not a universal package name, import syntax, attachment mechanism, or external interpreter support. Inspect the installed release's help and examples for those details. Check whether scripts run inside EMTP or from an external Python process, how an application/design is selected, and how errors are returned. Use the vendor-supported runtime; do not install packages based on guessed names.

## JavaScript API
EMTPWorks exposes DesignWorks classes to its scripting host. The official class reference and FAQ document `currentCircuit()`, `DWCircuit.devices('Name', name)`, `DWCircuit.signals('Name', name)`, and device, circuit, signal and pin objects. `DWDevice.subCircuit()` accesses a subcircuit. The pin class documents `connectTo(pin)`; inspect exact pin and phase semantics before connecting anything. This is host-specific JavaScript, not browser or Node.js automation. Device-specific parameters and scripts must be identified in local documentation, not guessed from electrical symbols.

The vendor describes executing small scripts in the Script tab, or selecting a `.dwj` through the Design tab's Run a script action. An optional design button can invoke a script via a device attribute; do not modify a real design just to launch a script. The bundled probe is intentionally read-only and uses documented host methods. If no supported programmatic launch is found, tell the user to use the native Run a script action. No MCP is needed for this fallback.

## Engine CLI
The vendor forum shows an engine-mode workflow using `emtpopt.exe` for an existing network `.net` file. A 2022 example for 4.2.1 uses a semicolon-separated argument sequence involving `emtpstate.ini`, netlist path and flags; it also requires a project output directory. The historical syntax is not a universal contract. Find the actual executable, configuration, expected project directory naming, argument quoting, output status, and license behavior in the installed release. Use the vendor sample exactly on a disposable case first. Do not assume a successful process launch means simulation finished. Do not change the state INI or license. The engine does not automatically produce a graphical schematic from an arbitrary netlist.

## MATLAB
The vendor also offers a MATLAB API module. Use only if installed, licensed and appropriate, and inspect its own examples for supported operations. It is optional, not required by this skill.

## Sources (official; consulted 2026-12-03)
- Release history: https://emtp.com/products/versions-history
- Scripting FAQ: https://www.emtp.com/support/faq/Scripting
- Script launch: https://www.emtp.com/support/faq/Scripting/How-to-trigger-a-script-in-EMTP-26
- Device lookup: https://www.emtp.com/support/faq/Scripting/How-to-get-devices-in-circuit-using-EMTP-JavaScript-28
- Wiring: https://emtp.com/support/faq/scripting/how-to-connect-signals-and-pins-using-emtp-javascript-30
- Class reference: https://emtp.com/javascript-class-structure/
- Pin reference: https://www.emtp.com/javascript-class-structure/dwpin.html
- Engine mode historical discussion: https://www.emtp.com/comment/181
- MATLAB module: https://www.emtp.com/products/modules/MATLAB-API

No vendor binaries, manuals, license files, or full vendor examples are redistributed here.
