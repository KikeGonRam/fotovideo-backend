from pathlib import Path
import shutil


def ensure_dir(p: Path):
    p.mkdir(parents=True, exist_ok=True)


def move_images_from_videos(media_root: Path) -> int:
    vids = media_root / "videos"
    imgs = media_root / "images"
    ensure_dir(imgs)
    moved = 0
    image_exts = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif"}

    for p in vids.iterdir():
        if not p.is_file():
            continue
        if p.suffix.lower() in image_exts:
            dest = imgs / p.name
            # avoid overwrite
            if dest.exists():
                base = dest.stem
                ext = dest.suffix
                i = 1
                while True:
                    candidate = imgs / f"{base}_{i}{ext}"
                    if not candidate.exists():
                        dest = candidate
                        break
                    i += 1
            shutil.move(str(p), str(dest))
            moved += 1

    return moved


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1] / "media"
    if not root.exists():
        print("media directory not found:", root)
        raise SystemExit(1)
    moved = move_images_from_videos(root)
    print(f"Moved {moved} image files from media/videos to media/images")
