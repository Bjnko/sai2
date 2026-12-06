from pathlib import Path
import numpy as np
from PIL import Image

from core.warp_field import BrushConfig, WarpField


def main() -> None:
    w, h = 256, 256
    test_img = np.zeros((h, w, 4), dtype=np.uint8)
    test_img[64:192, 64:192, 0] = 220
    test_img[64:192, 64:192, 1] = 120
    test_img[96:160, 96:160, 3] = 255

    warp = WarpField(w, h)
    cfg = BrushConfig(mode="push", radius=36.0, strength=0.6, pressure=0.8)
    warp.apply_brush(cx=128.0, cy=128.0, dx_move=12.0, dy_move=-6.0, cfg=cfg)

    result = warp.sample_image(test_img)
    out_dir = Path("temp_test")
    out_dir.mkdir(exist_ok=True)
    Image.fromarray(result, mode="RGBA").save(out_dir / "demo_out.png")
    print("测试完成，输出已保存至 temp_test/demo_out.png")


if __name__ == "__main__":
    main()
