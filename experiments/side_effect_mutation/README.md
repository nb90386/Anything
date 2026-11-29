# Side-effect mutation test of tau2-bench

Question, method, success condition and result are in `../../EVIDENCE.md` (Phase 3).

Reproduce:
1. `git clone https://github.com/sierra-research/tau2-bench && git -C tau2-bench checkout 768f3d8fe8528b4f32a5096f9ed008ae50f48ead`
2. Python 3.12+ virtualenv with: pydantic, pandas, loguru, addict, deepdiff, docstring-parser, fastapi, httpx, tenacity, rich, tabulate, psutil, toml, pyyaml.
3. `PYTHONPATH=tau2-bench/src:./stubs python run.py > results.json`

`stubs/` replaces the LLM client and a removed audio module so nothing can call a model. `results.json` is the output of the run on 2026-11-29.
