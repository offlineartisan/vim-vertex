# Flow Ledger — `tjdevries/vim-vertex`

## License & Policy Gate
- Root license: MIT; target files (`autoload/vertex.vim`, `autoload/vertex/util.vim`): MIT, zero copyleft headers.
- AI policy: none declared; open PRs touching target files: none.

## Proved Rattle Crates (x86-64 Linux)
- `//base:vertex_base` (`vertex_base_test`): `#![total]`, `proved = True`, **0 axioms**, **0 `unproved`**, PASSED.
- `//opt:vertex_opt` (`vertex_opt_test`): `#![total]`, `proved = True`, **0 axioms**, **0 `unproved`**, PASSED.
- `//:vertex_bridge` + `//:libvertex_rattle.so`: built (`-O3`, whole-program), 3 exported C ABI symbols.
- Planted-bug check on Rattle `vertex_opt`: changing `if t == 1 || t == 2` to `if t == 1` rejected by proof checker (`find_markers_opt-loop-i-preserved`); restored to GREEN.

## Direct Python `ctypes` FFI Parity & Timing (Pinned CPU-0, AMD Ryzen 9 7900X3D, Python 3.14.10, 25 rounds)
- `FFI_PARITY`: PASS (`merge_ordered & find_markers base == opt == reference`).
- `find_markers` (1000 lines, 50 markers): `rattle-base` 1417.2 ns vs `rattle-opt` 851.2 ns (`1.66x`).

## Correctness Fix Branch (`fix/numeric-merge-and-empty-commentstring`)
- Recorded RED on unmodified `upstream/master`:
  - `test/vim/FindMarkers.vader` case 2: `Vim(let):E688: More targets than List items` on empty `&commentstring`.
  - `vertex#util#combine_ordered_lists([{'2': ...}], [{'10': ...}])`: returned `[{'10': ...}, {'2': ...}]` (lexicographic string comparison instead of numeric order).
- Fixed and verified GREEN (22/22 Vader cases across all 5 suites).

## Optimization Branch (`opt/single-pass-find-markers`)
Pinned CPU-0 (`flock /tmp/rattlecage-bench-cpu0.lock taskset -c 0`, AMD Ryzen 9 7900X3D, Neovim v0.12.6, 25 interleaved rounds after 5 warm-up calls):

| Workload | Upstream | Native Backport | Speedup |
|---|---:|---:|---:|
| `vertex#find_markers()` (500 lines, 50 markers) | 2278.27 us | 1048.88 us | 2.17x |
