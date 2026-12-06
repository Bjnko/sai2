from dataclasses import dataclass
import numpy as np


@dataclass
class BrushConfig:
mode: str = "push"      # 可选: "push" | "twirl" | "smooth" | "reconstruct"
radius: float = 40.0    # 笔刷半径（像素）
strength: float = 0.5   # 基础力度 (0.0 ~ 1.0)
pressure: float = 1.0   # 数位板压感值 (0.0 ~ 1.0)


class WarpField:
def __init__(self, width: int, height: int):
    self.width = width
    self.height = height
    self.disp_x = np.zeros((height, width), dtype=np.float32)
    self.disp_y = np.zeros((height, width), dtype=np.float32)

def reset_all(self) -> None:
    self.disp_x.fill(0.0)
    self.disp_y.fill(0.0)

def apply_brush(
    self,
    cx: float,
    cy: float,
    dx_move: float,
    dy_move: float,
    cfg: BrushConfig,
) -> None:
    eff_strength = max(0.0, min(1.0, cfg.strength * cfg.pressure))
    if eff_strength <= 0.0 or cfg.radius <= 1.0:
        return

    if cfg.mode == "push":
        self._apply_push(cx, cy, dx_move, dy_move, cfg.radius, eff_strength)
    elif cfg.mode == "twirl":
        self._apply_twirl(cx, cy, cfg.radius, eff_strength)
    elif cfg.mode == "smooth":
        self._apply_smooth(cx, cy, cfg.radius, eff_strength)
    elif cfg.mode == "reconstruct":
        self._apply_reconstruct(cx, cy, cfg.radius, eff_strength)

def _apply_push(
    self, cx: float, cy: float, dx: float, dy: float, radius: float, strength: float
) -> None:
    pass

def _apply_twirl(self, cx: float, cy: float, radius: float, strength: float) -> None:
    pass

def _apply_smooth(self, cx: float, cy: float, radius: float, strength: float) -> None:
    pass

def _apply_reconstruct(self, cx: float, cy: float, radius: float, strength: float) -> None:
    pass

def sample_image(self, rgba_image: np.ndarray) -> np.ndarray:
    h, w, _ = rgba_image.shape
    if h != self.height or w != self.width:
        raise ValueError("图像尺寸与位移场尺寸不一致")

    yy, xx = np.meshgrid(
        np.arange(h, dtype=np.float32),
        np.arange(w, dtype=np.float32),
        indexing="ij",
    )
    src_x = np.clip(xx - self.disp_x, 0.0, w - 1.0)
    src_y = np.clip(yy - self.disp_y, 0.0, h - 1.0)

    x0 = np.floor(src_x).astype(np.int32)
    y0 = np.floor(src_y).astype(np.int32)
    x1 = np.minimum(x0 + 1, w - 1)
    y1 = np.minimum(y0 + 1, h - 1)

    wx = (src_x - x0)[..., None]
    wy = (src_y - y0)[..., None]

    img_f = rgba_image.astype(np.float32)
    top = img_f[y0, x0] * (1.0 - wx) + img_f[y0, x1] * wx
    bot = img_f[y1, x0] * (1.0 - wx) + img_f[y1, x1] * wx
    out = top * (1.0 - wy) + bot * wy

    return np.clip(out, 0, 255).astype(rgba_image.dtype)
