"""Tiny FigCraft command-script builder for the portfolio UI options.

Every layer is created with FigCraft's own commands, so the generated
.figcraft file is fully editable. Coordinates are page units (1 = 1 px).
"""

from __future__ import annotations

import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
PICS = REPO / "src" / "lib" / "pics"
STATIC = REPO / "static"


class Ref(str):
    """A `$ref` name of a created layer."""


class B:
    def __init__(self) -> None:
        self.cmds: list[dict] = []
        self.n = 0
        self.first_page = True

    # -- plumbing -----------------------------------------------------------
    def add(self, command: str, as_: str | None = None, **params) -> None:
        cmd: dict = {"command": command}
        if as_:
            cmd["as"] = as_
        if params:
            cmd["params"] = params
        self.cmds.append(cmd)

    def _ref(self, name: str) -> Ref:
        self.n += 1
        return Ref(f"{re.sub(r'[^a-zA-Z0-9]+', '-', name).strip('-')[:32]}-{self.n}")

    @staticmethod
    def _p(parent):
        return None if parent is None else {"$ref": parent, "field": "id"}

    def _create(self, command: str, name: str, parent, params: dict) -> Ref:
        ref = self._ref(name)
        p = self._p(parent)
        if p is not None:
            params["parent"] = p
        self.add(command, as_=ref, **params)
        return ref

    def load_font(self, path: Path) -> None:
        self.add("text.loadFont", path=str(path))

    # -- pages --------------------------------------------------------------
    def page(self, name: str, bg: str) -> None:
        if self.first_page:
            self.add("page.rename", name=name)
            self.first_page = False
        else:
            ref = self._ref("page")
            self.add("page.add", as_=ref, name=name)
            self.add("page.select", id={"$ref": ref, "field": "id"})
        self.add("page.setBackground", color=bg)

    # -- layers -------------------------------------------------------------
    def frame(self, parent, name, x, y, w, h, **props) -> Ref:
        props = {k: v for k, v in props.items() if v is not None}
        props.setdefault("fill", "none")
        return self._create(
            "frame.create", name, parent,
            {"x": x, "y": y, "width": w, "height": h, "name": name, "props": props},
        )

    def rect(self, parent, name, x, y, w, h, **props) -> Ref:
        props = {k: v for k, v in props.items() if v is not None}
        return self._create(
            "shape.rectangle", name, parent,
            {"x": x, "y": y, "width": w, "height": h, "name": name, "props": props},
        )

    def ellipse(self, parent, name, x, y, w, h, **props) -> Ref:
        props = {k: v for k, v in props.items() if v is not None}
        return self._create(
            "node.create", name, parent,
            {"type": "ellipse", "x": x, "y": y, "width": w, "height": h, "name": name, "props": props},
        )

    def text(self, parent, value, x, y, *, size=16, color="#000000", family="Inter",
             weight=None, style=None, w=None, align=None, line=None, tracking=None,
             upper=False, underline=False, name=None, opacity=None) -> Ref:
        props: dict = {"fontFamily": family, "fontSize": size, "fill": color}
        if weight:
            props["fontWeight"] = weight
        if style:
            props["fontStyle"] = style
        if line is not None:
            props["lineHeight"] = line
        if tracking is not None:
            props["letterSpacing"] = tracking
        if upper:
            props["textCase"] = "upper"
        if underline:
            props["textDecoration"] = "underline"
            props["textDecorationOffset"] = "18%"
        if opacity is not None:
            props["opacity"] = opacity
        params: dict = {"x": x, "y": y, "text": value, "props": props}
        if w is not None:
            params["width"] = w
            props["textAutoResize"] = "height"
            if align:
                props["textAlign"] = align
        params["name"] = name or value.split("\n")[0][:40]
        return self._create("text.create", params["name"], parent, params)

    def style(self, ref: Ref, start: int, end: int, **kw) -> None:
        self.add("text.style", id={"$ref": ref, "field": "id"}, start=start, end=end, **kw)

    def emphasize(self, ref: Ref, full: str, part: str, **kw) -> None:
        i = full.index(part)
        self.style(ref, i, i + len(part), **kw)

    def image(self, parent, path: Path, x, y, w, h, *, radius=0, stroke=None, sw=1,
              name="image", effects=None, preset=None, filters=None, tone=None,
              tone_blend="color", tone_opacity=None, rotation=None) -> Ref:
        """Image cropped to fill a (rounded) clip frame, optionally adjusted and toned."""
        clip = self.frame(parent, name, x, y, w, h, clip=True,
                          cornerRadius=radius or None,
                          stroke=stroke, strokeWeight=sw if stroke else None,
                          strokeAlign="inside" if stroke else None, effects=effects,
                          rotation=rotation)
        img = self._ref(f"{name} fill")
        self.add("image.place", as_=img, path=str(path), x=0, y=0, width=w, height=h,
                 mode="fill", parent=self._p(clip), name=f"{name} fill")
        if preset or filters:
            adj = {"ids": [{"$ref": img, "field": "id"}]}
            if preset:
                adj["preset"] = preset
            if filters:
                adj["filters"] = filters
            self.add("image.adjust", **adj)
        if tone:
            self.rect(clip, f"{name} tone", 0, 0, w, h, fill=tone, blend=tone_blend,
                      opacity=tone_opacity)
        if stroke:
            # keep the stroke above the image
            self.rect(clip, f"{name} border", 0, 0, w, h, fill="none", stroke=stroke,
                      strokeWeight=sw, strokeAlign="inside", cornerRadius=radius or None)
        return clip

    def glow(self, parent, x, y, w, h, color, *, opacity=0.6, blur=140) -> Ref:
        """Soft blurred colour field (aurora / ambient light)."""
        r = self.ellipse(parent, "glow", x, y, w, h, fill=color, opacity=opacity)
        self.add("effect.add", ids=[{"$ref": r, "field": "id"}], type="layerBlur",
                 effect={"type": "layerBlur", "radius": blur})
        return r

    def stack(self, parent, name, x, y, *, w=None, gap=8, wrap=False,
              vertical=False, align=None, cross=None, h=None) -> Ref:
        """Auto-layout row/column that hugs its children."""
        props: dict = {
            "layout": "vertical" if vertical else "horizontal",
            "gap": gap,
            "fill": "none",
            "sizingV": "hug" if h is None else "fixed",
            "sizingH": "hug" if w is None else "fixed",
        }
        if wrap:
            props["wrap"] = True
            props["crossGap"] = gap
        if align:
            props["mainAlign"] = align
        if cross:
            props["crossAlign"] = cross
        return self.frame(parent, name, x, y, w or 10, h or 10, **props)

    def pill(self, parent, label, *, fill="none", color="#000000", family="Inter",
             size=14, weight=None, pad=(8, 14), radius=999, stroke=None, sw=1,
             effects=None, w=None, h=None, center=True, style=None) -> Ref:
        """A hugging label box (button, chip, tag). Fixed w/h if given."""
        props: dict = {
            "layout": "horizontal",
            "padding": [pad[0], pad[1], pad[0], pad[1]],
            "sizingH": "fixed" if w else "hug",
            "sizingV": "fixed" if h else "hug",
            "fill": fill,
            "cornerRadius": radius,
            "crossAlign": "center",
        }
        if center:
            props["mainAlign"] = "center"
        if stroke:
            props.update(stroke=stroke, strokeWeight=sw, strokeAlign="inside")
        if effects:
            props["effects"] = effects
        box = self.frame(parent, f"pill {label}", 0, 0, w or 10, h or 10, **props)
        self.text(box, label, 0, 0, size=size, color=color, family=family,
                  weight=weight, style=style)
        return box

    # -- output -------------------------------------------------------------
    def dump(self, path: Path) -> None:
        path.write_text(json.dumps(self.cmds, indent=1))


def shadow(color: str, x: float, y: float, blur: float = 0, spread: float = 0) -> list[dict]:
    return [{"type": "dropShadow", "color": color, "offset": [x, y], "radius": blur, "spread": spread}]
