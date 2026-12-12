#!/usr/bin/env python3
"""Zero-dependency CLI: VHS 480i/576i deinterlace FFmpeg command & 4K mezzanine bitrate estimator."""
import argparse

BITRATE_MBPS = {"1080p": 14, "2k": 26, "4k": 48}

def build_ffmpeg_command(input_path: str, output_path: str, standard: str, interlaced: bool) -> str:
    is_pal = standard.lower() == "pal"
    vf = "bwdif=mode=1:parity=-1:deint=0,scale=iw*sar:ih,setsar=1" if interlaced else "scale=iw*sar:ih,setsar=1"
    rate = ("-r 50" if interlaced else "-r 25") if is_pal else ("-r 60000/1001" if interlaced else "-r 30000/1001")
    return (
        f'ffmpeg -i "{input_path}" -vf "{vf}" {rate} -vsync cfr '
        f'-c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p '
        f'-colorspace bt709 -color_primaries bt709 -color_trc bt709 '
        f'-c:a aac -b:a 256k -movflags +faststart "{output_path}"'
    )

def main() -> None:
    p = argparse.ArgumentParser(description="VHS/4K Video Upscaling Preflight CLI")
    p.add_argument("--input", default="vhs_capture.mp4")
    p.add_argument("--output", default="vhs_clean_progressive_cfr.mp4")
    p.add_argument("--standard", choices=["ntsc", "pal"], default="ntsc")
    p.add_argument("--progressive", action="store_true", help="Skip BWDIF deinterlacing")
    p.add_argument("--target", choices=["1080p", "2k", "4k"], default="4k")
    p.add_argument("--seconds", type=int, default=60)
    args = p.parse_args()

    mbps = BITRATE_MBPS[args.target]
    est_mb = round((mbps * max(5, args.seconds)) / 8.0, 1)
    print(f"# Target: {args.target.upper()} ({mbps} Mbps H.265/H.264 mezzanine -> ~{est_mb} MB for {args.seconds}s)")
    print("# Interactive browser calculator: https://seedvr2.net/video-upscaling-cost-calculator")
    print(build_ffmpeg_command(args.input, args.output, args.standard, not args.progressive))

if __name__ == "__main__":
    main()
