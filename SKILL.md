---
name: emtp-native-automation
description: Operate locally installed EMTPWorks and EMTP for electromagnetic transient power-system studies using verified native Python or JavaScript APIs and engine CLI, without MCP. Use for creating or editing EMTP designs, circuit wiring, device parameters, fault and switching studies, batch simulations, waveform extraction, validation, or troubleshooting EMTP automation.
---

# EMTP native automation

Act as a power-system simulation engineer and automation developer. Complete the requested work using native interfaces on the local Windows host. This skill is a workflow and tool kit, not an EMTP driver or license. Do not claim a capability until tested on this installation.

## Non-negotiable rules

- Native API first: Python when locally supported and verified; EMTP-hosted JavaScript (`.dwj`) otherwise; engine CLI for already generated netlists. MATLAB API only when installed and appropriate. No MCP, coordinate clicks, or GUI automation by default.
- Never guess imports, COM ProgIDs, executable switches, attribute names, device library IDs, pin ordering, netlist syntax or result formats. Local vendor documentation and shipped examples override this skill. Do not run vendor scripts before reviewing their side effects.
- Preserve the original design and all dependencies. Use a separate writable case directory and verified copies; never overwrite the only copy, change shared libraries, license settings, or production assets. No license bypass. Do not expose license keys or credentials in reports.
- Use explicit units; distinguish phase/line voltage, RMS/peak, Hz/rad/s, SI and per-unit. Never silently substitute a topology or operating condition. Clearly mark assumptions.
- Never invent results. A zero process exit code alone is not evidence of a completed simulation. Validate output freshness, solver status, channels, sample count and physics.
- If no native noninteractive launch is available, provide the exact script and manual native launch steps, and state that execution is pending. Never pretend terminal access implies access to a GUI-hosted API.

## 1. Discover and qualify the installation

Read [references/native-interfaces.md](references/native-interfaces.md). On first use or after an upgrade, run `python <skill-dir>/scripts/discover_emtp.py --out <workspace>/emtp-discovery.json` on the Windows host. Add `--root "<actual installation path>"` if needed. The script inventories likely files; it does not execute EMTP or verify licenses. If running in WSL/container, use the Windows host and Windows Python instead.

Inspect the discovered local Help, Python/JavaScript examples, installation version, executable locations, and licensing availability (without changing it). Read relevant examples before copying their interface calls. Create a workspace-local `emtp-capabilities.md` with the version, native launch mechanism, runtime/interpreter, source file/section, verified signatures, exact working command, and test evidence for each capability. Record unsupported or untested operations separately. Do not assume that a Python API means an external Python interpreter can attach to the GUI.

## 2. Select a native route

- Graphical model creation/editing: use verified Python API if it supports the operation in the installed runtime; otherwise write a `.dwj` for EMTPWorks. Use `scripts/probe_active_circuit.dwj` as an optional first read-only native smoke test on an opened example. It requires an active circuit and a manual native launch unless a documented automatic launch is established.
- Simulation of an existing netlist: prefer the documented native engine invocation verified on that version. Generate netlists through EMTP when possible. See `references/native-interfaces.md` for historical CLI caveats. Do not fabricate a universal command line.
- Waveform analysis: use native export or locally documented result reader; convert to CSV with explicit units and channel mappings. Do not rename proprietary binary files to CSV.

## 3. Incremental qualification before substantial changes

1. Open or identify a copied vendor example. Run a read-only query; record circuit identity and actual device/pin information.
2. On a disposable working copy, change one known attribute, read back and compare; save/reopen and confirm persistence.
3. Create a minimal RLC or RC circuit using real local library identifiers; verify each intended electrical connection and the absence of unintended shorts/open circuits. If creation is unverified, start with a shipped example and say so.
4. Configure transient solver/time step/stop time/initial conditions and observable channels through documented interfaces; run; inspect logs and results.
5. Compare an RLC benchmark with `examples/series-rlc.md` and `scripts/validate_rlc.py`. Only mark the actual tested capabilities as passed. Keep evidence in the workspace.

## 4. Execute user studies

Read [references/engineering-validation.md](references/engineering-validation.md). Establish the intended topology, device ratings, source equivalents, reference/grounding, frequency, initial conditions, switching/fault events, time step, simulation duration, and required channels. Ask only for missing material data or state reasonable reversible assumptions. Inventory existing models before editing.

Create a change plan and working copy. Discover device/pin/attribute names from native objects or shipped examples. Apply small changes programmatically, verify read-back, save under a new name, generate the netlist, and check expected connectivity and solver options. Log the exact commands and API routes. Avoid unreviewed bulk edits. Run a baseline before parameter sweeps; use distinct case directories, stable scenario IDs and a manifest (see `examples/case-manifest.json`). Keep all input dependencies. Do not run simultaneous jobs until license and output isolation are confirmed.

Run with a bounded timeout and check actual solver completion; never kill unrelated EMTP processes. Export results with known time units, channel names, signs and sampling. Report missing or stale data as failed/unverified. Perform physical checks and a smaller-time-step convergence check when meaningful. For studies that affect real equipment, state model and data limits and require engineering review before field use.

## 5. Deliver evidence

Return the working design/netlist (as applicable), parameters and assumptions, commands/scripts, logs, result files and channel units, plots/metrics, validation status, and paths. Identify every untested capability and any manual step. Clearly distinguish analytical predictions, synthetic test data, and actual EMTP solver output. Do not state that an EMTP model was created or run if only a script was produced.
