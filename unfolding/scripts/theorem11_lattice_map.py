"""Theorem 11 parameter map, branch copies and a critical-line zero scan.

Requires mpmath. The scan checks Hardy Z sign changes on a uniform grid,
with no zero heights as input. A finite sign-change scan is numerical.
"""

import argparse

import mpmath as mp


def cotangent(a):
    reduced = mp.fmod(a, 2 * mp.pi)
    if reduced == 0:
        raise ValueError("The parameter is at a cotangent pole.")
    return mp.cot(reduced / 2)


def gamma_from_parameter(a):
    c = cotangent(a)
    return c * (c + 1)


def parameters_from_height(height):
    """Return the principal and negative-cotangent roots for a height."""
    if not mp.isfinite(height) or height <= 0:
        raise ValueError("Enter a finite positive height.")
    c = height / (mp.sqrt(height + mp.mpf("0.25")) + mp.mpf("0.5"))
    principal = 2 * mp.atan2(1, c)
    excluded = 2 * mp.pi - 2 * mp.atan2(1, c + 1)
    return principal, excluded


def eta_residual(height):
    s = mp.mpc("0.5", height)
    return abs((1 - mp.power(2, 1 - s)) * mp.zeta(s))


def bisect_zero(low, high, left, right):
    if left == 0:
        return low
    if right == 0:
        return high
    tolerance = mp.power(10, 5 - mp.mp.dps)
    while high - low > tolerance:
        middle = (low + high) / 2
        value = mp.siegelz(middle)
        if value == 0 or middle == low or middle == high:
            return middle
        if mp.sign(left) == mp.sign(value):
            low, left = middle, value
        else:
            high = middle
    return (low + high) / 2


def scan_zeros(end, step):
    """Yield each detected zero and its initial bracket from height 0."""
    if not all(mp.isfinite(value) and value > 0 for value in (end, step)):
        raise ValueError("The scan end and step must be finite and positive.")
    if step > end:
        raise ValueError("The scan step must be no larger than the scan end.")
    low, left = mp.mpf(0), mp.siegelz(0)
    last = None
    tolerance = mp.power(10, 5 - mp.mp.dps)
    for index in range(1, int(mp.ceil(end / step)) + 1):
        high = min(index * step, end)
        right = mp.siegelz(high)
        if left * right <= 0:
            height = bisect_zero(low, high, left, right)
            if last is None or abs(height - last) > tolerance:
                last = height
                yield height, low, high
        low, left = high, right


def show_height(height, copies):
    principal, excluded = parameters_from_height(height)
    residual = abs(gamma_from_parameter(principal) - height)
    print(f"Height gamma: {mp.nstr(height, 22)}")
    print(f"Principal a: {mp.nstr(principal, 22)}")
    print(f"Map residual |Gamma(a) - gamma|: {mp.nstr(residual, 6)}")
    print(f"Zeta balance residual |eta|: {mp.nstr(eta_residual(height), 6)}")
    for k in range(copies + 1):
        shift = 2 * mp.pi * k
        branch = "principal" if k == 0 else "periodic copy"
        print(f"  k={k}  a_+={mp.nstr(principal + shift, 20)} ({branch})")
        print(f"       a_-={mp.nstr(excluded + shift, 20)} (excluded cotangent sign)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--digits", type=int, default=40, help="Decimal working precision (default: 40)")
    parser.add_argument("--copies", type=int, default=2, help="Number of additional 2π periods to print")
    commands = parser.add_subparsers(dest="command", required=True)
    height_parser = commands.add_parser("height", help="Invert a height and check the zeta balance")
    height_parser.add_argument("value")
    parameter_parser = commands.add_parser("parameter", help="Map a parameter to a height")
    parameter_parser.add_argument("value")
    scan_parser = commands.add_parser("scan", help="Find sign-change zeros starting at height 0")
    scan_parser.add_argument("--end", default="40")
    scan_parser.add_argument("--step", default="0.125")
    scan_parser.add_argument("--first", action="store_true", help="Stop at the first detected zero")
    args = parser.parse_args()
    if args.digits < 20 or args.copies < 0:
        parser.error("--digits must be at least 20 and --copies must be nonnegative")
    mp.mp.dps = args.digits
    try:
        if args.command == "height":
            show_height(mp.mpf(args.value), args.copies)
        elif args.command == "parameter":
            a = mp.mpf(args.value)
            if not mp.isfinite(a):
                raise ValueError("Enter a finite lattice parameter.")
            c = cotangent(a)
            if c < 0:
                branch = "excluded cotangent sign"
            elif 0 < a < mp.pi:
                branch = "principal"
            else:
                branch = "periodic copy"
            print(f"Input a: {mp.nstr(a, 22)} ({branch})")
            show_height(gamma_from_parameter(a), args.copies)
        else:
            end, step = mp.mpf(args.end), mp.mpf(args.step)
            print(f"Hardy Z scan from 0 to {mp.nstr(end, 12)} with step {mp.nstr(step, 12)}.")
            hits = 0
            for height, low, high in scan_zeros(end, step):
                hits += 1
                print(f"\nDetected zero {hits}, bracket [{mp.nstr(low, 12)}, {mp.nstr(high, 12)}]")
                show_height(height, args.copies)
                if args.first:
                    break
            print(f"\nDetected zeros: {hits}")
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
