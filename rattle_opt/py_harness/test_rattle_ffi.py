#!/usr/bin/env python3
"""Direct Python ctypes + Neovim parity & benchmark harness for vim-vertex."""

import ctypes
import json
import os
import statistics
import subprocess
import time

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SO_PATH = os.path.join(REPO_ROOT, "rattle_opt", "build", "libvertex_rattle.so")


def load_lib():
    lib = ctypes.CDLL(SO_PATH)
    u32_p = ctypes.POINTER(ctypes.c_uint32)
    lib.vertex_rattle_merge_ordered_base.argtypes = [
        u32_p, ctypes.c_size_t, u32_p, ctypes.c_size_t, u32_p, ctypes.c_size_t
    ]
    lib.vertex_rattle_merge_ordered_base.restype = ctypes.c_size_t

    lib.vertex_rattle_find_markers_base.argtypes = [
        u32_p, ctypes.c_size_t, u32_p, ctypes.c_size_t,
        u32_p, ctypes.c_size_t, u32_p, ctypes.c_size_t,
    ]
    lib.vertex_rattle_find_markers_base.restype = ctypes.c_size_t

    lib.vertex_rattle_find_markers_opt.argtypes = [
        u32_p, ctypes.c_size_t, u32_p, ctypes.c_size_t
    ]
    lib.vertex_rattle_find_markers_opt.restype = ctypes.c_size_t
    return lib


def check_parity(lib):
    # Numeric merge check including lines 2 vs 10 and > 99999
    a = (ctypes.c_uint32 * 3)(2, 20, 100000)
    b = (ctypes.c_uint32 * 2)(10, 100005)
    out = (ctypes.c_uint32 * 5)()
    n = lib.vertex_rattle_merge_ordered_base(a, 3, b, 2, out, 5)
    assert n == 5 and list(out) == [2, 10, 20, 100000, 100005]

    for tags in [
        [0, 1, 0, 2, 0],
        [0, 1, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1, 2],
        [1, 2, 1, 2, 0, 0, 1, 0, 2],
        [0] * 30,
    ]:
        t = (ctypes.c_uint32 * len(tags))(*tags)
        sl = (ctypes.c_uint32 * len(tags))()
        sr = (ctypes.c_uint32 * len(tags))()
        ob = (ctypes.c_uint32 * len(tags))()
        oo = (ctypes.c_uint32 * len(tags))()
        nb = lib.vertex_rattle_find_markers_base(t, len(tags), sl, len(tags), sr, len(tags), ob, len(tags))
        no = lib.vertex_rattle_find_markers_opt(t, len(tags), oo, len(tags))
        expected = [i + 1 for i, v in enumerate(tags) if v in (1, 2)]
        assert nb == no == len(expected)
        assert list(ob)[:nb] == list(oo)[:no] == expected

    print("FFI_PARITY: PASS (merge_ordered & find_markers base == opt == reference)")


def bench_ffi(lib, rounds=25):
    n = 1000
    tags = [1 if i % 40 == 5 else (2 if i % 40 == 35 else 0) for i in range(n)]
    t = (ctypes.c_uint32 * n)(*tags)
    sl = (ctypes.c_uint32 * n)()
    sr = (ctypes.c_uint32 * n)()
    ob = (ctypes.c_uint32 * n)()
    oo = (ctypes.c_uint32 * n)()

    for _ in range(50):
        lib.vertex_rattle_find_markers_base(t, n, sl, n, sr, n, ob, n)
        lib.vertex_rattle_find_markers_opt(t, n, oo, n)

    iters = 2000
    tb, to = [], []
    for _ in range(rounds):
        t0 = time.perf_counter_ns()
        for _ in range(iters):
            lib.vertex_rattle_find_markers_base(t, n, sl, n, sr, n, ob, n)
        tb.append((time.perf_counter_ns() - t0) / iters)
        t0 = time.perf_counter_ns()
        for _ in range(iters):
            lib.vertex_rattle_find_markers_opt(t, n, oo, n)
        to.append((time.perf_counter_ns() - t0) / iters)
    mb, mo = statistics.median(tb), statistics.median(to)
    print(f"RATTLE_FFI find_markers (1000 lines, 50 markers): base={mb:.1f} ns, opt={mo:.1f} ns, speedup={mb/mo:.2f}x")


if __name__ == "__main__":
    lib = load_lib()
    check_parity(lib)
    bench_ffi(lib)
