# 2026 AI Video Upscaling Cost & VHS 4K Restoration Benchmark (CLI + Dual-Date CSV)

Open reference dataset, FFmpeg BWDIF/Rec.709 CFR preflight CLI, and dual-date cost comparison covering **1080p / 4K AI video restoration** across local RTX 4090 workstations, desktop licenses (Topaz Video AI), metered cloud GPU pods, and browser-based [SeedVR2](https://seedvr2.net/).

- **Verification Date**: `2026-12-12` (every row separates `Source_Published_Date` from `Verified_Date`)
- **Interactive Cost Calculator**: [SeedVR2 AI Video Upscaling Cost Calculator](https://seedvr2.net/video-upscaling-cost-calculator)
- **Interactive VHS Preflight Planner**: [VHS Video 4K Restoration Online & FFmpeg Planner](https://seedvr2.net/use-cases/vhs-home-video-4k-restoration)
- **Zero-GPU Browser Utilities (31 Tools)**: [SeedVR2 Free Browser Video Tools Hub](https://seedvr2.net/free-tools)
- **License**: CC BY 4.0 (datasets) / MIT (CLI script)

## 1. Dual-Date AI Video Upscaling Cost & Hardware Break-Even Table

| Metric | Verified Specification | Primary Source | Source Published | Verified Date |
| --- | --- | --- | --- | --- |
| SeedVR2 One-Step Diffusion (3B & 7B) | Single-step DiT with 4n+1 temporal batches; local 4K decode typically needs 16–24 GB VRAM to avoid CUDA OOM | [arXiv:2506.05301](https://arxiv.org/abs/2506.05301) | 2025-06-09 | 2026-12-12 |
| SeedVR2 Cloud Credit Ladder | Permanent one-time packs ($19 / 800 cr, $49 / 3,300 cr, $149 / 10,400 cr) & monthly plans ($19–$399/mo); 5s min billing, auto-refund | [SeedVR2 Pricing](https://seedvr2.net/pricing) | 2026-12-04 | 2026-12-12 |
| Desktop AI License Baseline | Topaz Video AI perpetual seat (~$299 upfront + optional annual upgrades); throughput bound by local GPU | [Topaz Video AI](https://www.topazlabs.com/topaz-video-ai) | 2025-11-01 | 2026-12-12 |
| Local RTX 4090 24GB CapEx & TDP | 450W board power, $1,599+ GPU MSRP ($2,000+ complete workstation) + CUDA/ComfyUI maintenance | [NVIDIA RTX 4090](https://www.nvidia.com/en-us/geforce/graphics-cards/40-series/rtx-4090/) | 2022-10-12 | 2026-12-12 |
| UHD 4K Mezzanine Envelope | 3840×2160 is 4.0× 1080p and 20.25× 480p VHS pixel area; 35–68 Mbps H.265/H.264 preserves temporal detail | [ITU-R BT.2020-2](https://www.itu.int/rec/R-REC-BT.2020/) | 2015-10-01 | 2026-12-12 |

## 2. VHS 480i/576i Deinterlacing & Rec.709 Preflight CLI

Interlaced 480i NTSC (`29.97i`) and 576i PAL (`25i`) VHS captures show severe horizontal combing if fed directly into spatial or diffusion upscalers. Use the included zero-dependency Python CLI to generate a clean progressive Rec.709 (1-1-1) CFR mezzanine command:

```bash
python3 scripts/vhs_4k_preflight.py --input wedding_1994.mp4 --standard ntsc --target 4k --seconds 90
```

Or use the browser-local interactive planner at [seedvr2.net/use-cases/vhs-home-video-4k-restoration](https://seedvr2.net/use-cases/vhs-home-video-4k-restoration) and compare full [4K Video Upscaler Online](https://seedvr2.net/4k-video-upscaler) vs. [Topaz Video AI Pricing Comparison](https://seedvr2.net/compare/topaz-video-ai-pricing).

## 3. Repository Contents

- `data/video-upscaling-cost-benchmark-2026.csv` — Dual-date hardware vs. cloud 4K upscaling cost ledger
- `data/vhs-4k-restoration-specs-2026.csv` — ITU-R BT.601 / FFmpeg BWDIF / BT.709 VHS restoration specs
- `scripts/vhs_4k_preflight.py` — Zero-dependency FFmpeg BWDIF + Rec.709 CFR preflight & bitrate estimator

## Citation & Provenance

Prepared as an open technical reference for video archivists, post-production editors, and AI video upscaling researchers. For browser-local frame extraction, bitrate inspection, and cloud SeedVR2 4K restoration, visit [https://seedvr2.net/](https://seedvr2.net/).
