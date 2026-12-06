from dataclasses import dataclass


@dataclass
class PointerSample:
    x: float
    y: float
    pressure: float = 1.0   # 0.0 ~ 1.0，后续接 Wintab / WM_POINTER 替换
    is_down: bool = False


class TabletInputProvider:
    """数位板/鼠标输入抽象层（先用默认值占位，保证接口统一）。"""

    def poll_pointer(self) -> PointerSample:
        return PointerSample(x=0.0, y=0.0, pressure=1.0, is_down=False)
