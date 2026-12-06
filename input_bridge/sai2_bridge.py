import numpy as np


class Sai2Bridge:
    """
    与 SAI 2 交互的桥接层占位：
    原则上通过外部浮动窗口 + 图像流转（保留 RGBA 透明通道）保持高稳定性。
    """

    def capture_active_rgba(self) -> np.ndarray | None:
        # TODO: 后续接入剪贴板/图像通道读取
        return None

    def apply_back_rgba(self, rgba_image: np.ndarray) -> bool:
        # TODO: 后续接入回填逻辑
        return False
