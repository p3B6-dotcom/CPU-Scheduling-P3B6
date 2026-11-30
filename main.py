from pathlib import Path


def read_input():
    return [(x[0], int(x[1]), int(x[2]), int(x[3]), i)
            for i, line in enumerate(Path("input.txt").read_text().splitlines())
            if (x := line.split("#")[0].split())]


def schedule(ps, sjf=False):
    left, out, t = ps[:], [], 0
    while left:
        ready = [p for p in left if p[1] <= t]
        if not ready:
            t = min(p[1] for p in left)
            ready = [p for p in left if p[1] <= t]
        p = min(ready, key=lambda x: (x[2], x[1], x[4]) if sjf else (x[1], x[4]))
        s, f = t, t + p[2]
        w = s - p[1]
        out.append((p, s, f, w, f - p[1], w))
        t = f
        left.remove(p)
    return out


def avg(r, n):
    return sum(x[n] for x in r) / len(r)


def show(r, title):
    print(f"\n=== {title} ===\nGantt:")
    for i in range(0, len(r), 3):
        print("| " + " | ".join(f"{x[0][0]} {x[1]}-{x[2]}" for x in r[i:i+3]) + " |")
    print("\n P   FT  TAT  WT  RT")
    for x in sorted(r, key=lambda x: x[0][4]):
        print(f"{x[0][0]:<3}{x[2]:>4}{x[4]:>5}{x[3]:>4}{x[5]:>4}")
    print(f"\nAverage: WT={avg(r,3):.2f}  TAT={avg(r,4):.2f}  RT={avg(r,5):.2f}")


def compare(a, b):
    print("\n=== Comparison ===")
    for name, n in [("Waiting", 3), ("Turnaround", 4), ("Response", 5)]:
        x, y = avg(a, n), avg(b, n)
        best = "SJF" if y < x else "FCFS" if x < y else "Equal"
        print(f"{name}: {best} ({x:.2f} vs {y:.2f})")


p = read_input()
a, b = schedule(p), schedule(p, True)
print("CPU SCHEDULING SIMULATOR | P3B6")
print(f"Processes: {len(p)}")
show(a, "FCFS")
show(b, "SJF (NON-PREEMPTIVE)")
compare(a, b)
