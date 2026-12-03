# First qualification benchmark: DC step into series RLC

Build a single loop: ideal DC step source -> R -> L -> C -> source return, with reference ground at return. Use the actual library device IDs and pin names discovered locally. A DC source with switching or a native step source may be used only if its initialization produces zero current and capacitor voltage before the step; verify that explicitly. No specific vendor device names are assumed.

| Parameter | Value |
|---|---:|
| R | 10 ohm |
| L | 0.1 H |
| C | 100 microfarad |
| DC step | +100 V |
| Initial current | 0 A |
| Initial capacitor voltage | 0 V |
| Step time | 0 s (or record an explicit later step) |
| Stop time | at least 0.1 s after the step |
| Maximum output sampling interval | 100 microseconds; repeat at 50 microseconds |

Current sign is from source through R, L, C. Analytical underdamped current is `i(t) = (V/(L*wd))*exp(-alpha*t)*sin(wd*t)`, with `alpha = R/(2L)` and `wd = sqrt(1/(L*C)-alpha^2)`. For these parameters alpha = 50 /s and wd ≈ 312.25 rad/s. Current should start at zero and decay toward zero; capacitor voltage tends to 100 V.

Export the actual EMTP current channel with columns `time_s,current_a` in SI units. Run:

```powershell
python <skill-dir>/scripts/validate_rlc.py <case-dir>/current.csv
```

For a delayed step use `--step-time` and ensure output spans the event and at least 0.1 s afterward. Use `--time-column` and `--current-column` for actual CSV headers. Default acceptance is peak-normalized RMS error ≤ 2% and sampled absolute peak error ≤ 3%; these are illustrative qualification limits, not universal engineering criteria. Inspect solver logs and waveform provenance independently; repeat with a smaller solver time step to check convergence. The CSV fixture generated in tests is synthetic and is not an EMTP result.
