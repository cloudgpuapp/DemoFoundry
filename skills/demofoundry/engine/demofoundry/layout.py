"""World-coordinate layout relations. Episode dimensions/gaps remain explicit inputs.

An empty node uses the same Grid.node() rectangle as a populated one.
"""
from dataclasses import dataclass
import math


def _positive(*values):
    if not all(math.isfinite(v) and v > 0 for v in values):
        raise ValueError('Dimensions and scale must be finite and positive')


def size_by_short_side(width, height, short_side):
    _positive(width, height, short_side)
    scale = short_side / min(width, height)
    return width * scale, height * scale


@dataclass(frozen=True)
class Grid:
    node_w: float
    node_h: float
    col_gap: float
    row_gap: float
    origin: tuple = (0, 0)

    def __post_init__(self):
        _positive(self.node_w, self.node_h)
        if not all(math.isfinite(v) and v >= 0 for v in (self.col_gap, self.row_gap)):
            raise ValueError('Grid gaps must be finite and nonnegative')

    def node(self, column, row):
        return (self.origin[0] + column * (self.node_w + self.col_gap),
                self.origin[1] + row * (self.node_h + self.row_gap),
                self.node_w, self.node_h)


def panel_position(node, width, gap):
    _positive(width)
    x, y, w, h = node
    return x + w / 2 - width / 2, y + h + gap


def toolbar_position(node, width, top_offset):
    _positive(width, top_offset)
    x, y, w, _ = node
    return x + w / 2 - width / 2, y - top_offset


def group_bounds(boxes):
    """Include the actual node AND panel/tool rectangles in the framing group."""
    boxes = list(boxes)
    if not boxes:
        raise ValueError('Cannot frame an empty group')
    left = min(x for x, y, w, h in boxes)
    top = min(y for x, y, w, h in boxes)
    right = max(x + w for x, y, w, h in boxes)
    bottom = max(y + h for x, y, w, h in boxes)
    return left, top, right - left, bottom - top


def camera_target(boxes, scale):
    """Return a stage.Camera shot; no node repositioning or invented camera motion."""
    _positive(scale)
    x, y, w, h = group_bounds(boxes)
    return x + w / 2, y + h / 2, scale
