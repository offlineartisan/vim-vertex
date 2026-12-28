# Target Sheet — `tjdevries/vim-vertex`

## 1. Repository & Upstream Policy
- **Upstream:** `https://github.com/tjdevries/vim-vertex` (default branch: `master`)
- **Fork:** `https://github.com/offlineartisan/vim-vertex`
- **License:** MIT (`LICENSE` root file, Copyright (c) 2016 TJ DeVries; zero copyleft headers)
- **AI policy / CONTRIBUTING:** None declared
- **Open PRs:** None (`[]`)

## 2. Intended Execution Environments & Build Matrix
| Target | Hot-Path Backend | Runtime / Arch | Verification Method |
|---|---|---|---|
| Neovim / Vim (`autoload/vertex.vim`, `autoload/vertex/util.vim`) | Vimscript interpreter | Neovim v0.12.6 on x86-64 Linux (AMD Ryzen 9 7900X3D) | Native (`run`, 5 Vader suites) |
| Rattle x86-64 reference | Compiled `libvertex_rattle.so` (`-O3`, whole-program) | x86-64 Linux via `ctypes` | Native (`run`) |

## 3. Configuration Options
- `&foldmarker` (default `'{{{,}}}'`), `&commentstring` (buffer-local), `g:debug_secret_markers` (default `0`).

## 4. Shipped-Build Impact Truth Table
- `autoload/vertex/util.vim` (`vertex#util#combine_ordered_lists`, `vertex#util#get_line_num`) — merges left/right fold marker lists.
- `autoload/vertex.vim` (`vertex#find_markers`, `vertex#parse_line`) — called by `:VertexRemove` and tests.

## 5. Exactness Contract
- **Regime A (Exact discrete line-number & marker-content semantics):** Bug fixes (`fix/numeric-merge-and-empty-commentstring`) are isolated from optimizations (`opt/single-pass-find-markers`).

## 6. Role of Rattle
- `vertex_base` and `vertex_opt` (`#![total]`, `proved = True`, 0 axioms, 0 `unproved`) prove numeric sorted merge without a sentinel and single-pass marker line collection equivalence.
