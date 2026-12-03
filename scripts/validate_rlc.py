"""Compare CSV current against the zero-initial-condition series RLC DC-step solution."""
import argparse
import csv
import json
import math
from pathlib import Path


def current(t, r, l, c, v):
    if t < 0:
        return 0.0
    alpha = r / (2*l)
    w0 = 1 / math.sqrt(l*c)
    d = alpha*alpha - w0*w0
    if abs(d) <= 1e-12 * max(alpha*alpha, w0*w0):
        return v/l * t * math.exp(-alpha*t)
    if d < 0:
        w = math.sqrt(-d)
        return v/(l*w) * math.exp(-alpha*t) * math.sin(w*t)
    q = math.sqrt(d)
    # Stable for large alpha*t; both exponents are nonpositive.
    return v/(2*l*q) * (math.exp((-alpha+q)*t) - math.exp((-alpha-q)*t))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('csv_file', type=Path)
    p.add_argument('--r', type=float, default=10)
    p.add_argument('--l', type=float, default=.1)
    p.add_argument('--c', type=float, default=100e-6)
    p.add_argument('--v', type=float, default=100)
    p.add_argument('--step-time', type=float, default=0)
    p.add_argument('--time-column', default='time_s')
    p.add_argument('--current-column', default='current_a')
    p.add_argument('--nrmse-limit', type=float, default=.02)
    p.add_argument('--peak-error-limit', type=float, default=.03)
    p.add_argument('--min-end-time', type=float, default=.1, help='Minimum duration after step, in seconds')
    p.add_argument('--max-dt', type=float, default=.0001, help='Maximum allowed time increment, seconds')
    args = p.parse_args()
    nums = (args.r,args.l,args.c,args.v,args.step_time,args.nrmse_limit,args.peak_error_limit,args.min_end_time,args.max_dt)
    if not all(map(math.isfinite, nums)) or min(args.l,args.c,args.min_end_time,args.max_dt) <= 0 or min(args.r,args.nrmse_limit,args.peak_error_limit) < 0 or args.v == 0:
        p.error('invalid parameters or tolerances')
    with args.csv_file.open(newline='',encoding='utf-8-sig') as f:
        rows = [(float(row[args.time_column]), float(row[args.current_column])) for row in csv.DictReader(f)]
    if len(rows) < 3 or not all(math.isfinite(t) and math.isfinite(i) for t,i in rows):
        p.error('need at least 3 finite samples')
    gaps = [b[0]-a[0] for a,b in zip(rows,rows[1:])]
    if min(gaps) <= 0:
        p.error('time must strictly increase')
    if rows[0][0] > args.step_time or rows[-1][0] - args.step_time < args.min_end_time-1e-12 or max(gaps) > args.max_dt*(1+1e-9):
        p.error('insufficient time coverage or time resolution')
    post = [(t,i) for t,i in rows if t >= args.step_time]
    ref = [current(t-args.step_time,args.r,args.l,args.c,args.v) for t,i in post]
    actual = [i for t,i in post]
    peak_ref = max(map(abs,ref))
    if peak_ref <= 0:
        p.error('reference peak is zero; inspect sampling and inputs')
    errors = [a-b for a,b in zip(actual,ref)]
    nrmse = math.sqrt(sum(e*e for e in errors)/len(errors))/peak_ref
    peak_error = abs(max(map(abs,actual))-peak_ref)/peak_ref
    passed = nrmse <= args.nrmse_limit and peak_error <= args.peak_error_limit
    print(json.dumps({'passed':passed,'samples':len(post),'max_dt_s':max(gaps),'reference_sampled_peak_a':peak_ref,'csv_sampled_peak_a':max(map(abs,actual)),'nrmse_by_reference_peak':nrmse,'relative_peak_error':peak_error,'limits':{'nrmse':args.nrmse_limit,'peak_error':args.peak_error_limit},'note':'Agreement with analytical model at sampled times only; does not establish EMTP provenance.'},indent=2))
    raise SystemExit(0 if passed else 1)

if __name__ == '__main__':
    main()
