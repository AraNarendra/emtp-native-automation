# Engineering verification checklist

## Model and configuration
- Record base MVA/kV and conversion conventions, source frequency and equivalents, phase sequence, transformer ratio/vector group, grounding, and neutral return paths.
- Check actual device class and pins; verify three-phase versus single-phase connections, hierarchy and signal labels. Electrical connectivity is not equivalent to graphical proximity.
- Check load model, line/cable model, resistance/inductance/capacitance units, saturation and frequency dependence as appropriate. Record where idealized models were chosen.
- Check source RMS/peak and line-line/line-neutral interpretation; confirm sign convention for each measurement.
- Check initial conditions, steady-state initialization, event timing, fault impedance, switching logic, solver settings and scope selection.
- Choose time step to resolve fastest relevant phenomenon; compare with a smaller step and record changes in peak, timing, energy or RMS. No universal step size fits every model.

## Study-specific checks
| Study | Useful checks |
|---|---|
| RLC transient | Analytic current/voltage, initial and final values, damping, time step convergence |
| Short circuit | Source/sequence impedances, fault type and grounding, asymmetrical peak versus symmetrical RMS, clearing events |
| Transformer energization | Switching angle, residual flux, saturation curve, phase current peak and decay |
| Switching surge | Breaker timing/pole spread, trapped charge, line model, peak voltage and reference |
| Lightning surge | Injection model, wavefront/time step, line propagation, grounding, arrester characteristics |
| Converter transient | Control sampling, switching frequency, initialization, DC link, energy balance |

## Output acceptance
Check expected output paths, creation/modification after start, solver logs and actual stop time, channel naming/units, finite values, time monotonicity and sufficient samples. Confirm actual result provenance (solver-generated vs synthetic). Document tolerances chosen before comparison; never tune the acceptance criteria solely to pass. Retain failing cases and diagnostics.
