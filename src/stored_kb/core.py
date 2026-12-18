"""Truy vấn kho áp dụng: lọc, tìm, so sánh và lập danh sách kiểm. Chỉ dùng thư viện chuẩn, không mạng, không ghi file."""

from __future__ import annotations

import json
import unicodedata
from dataclasses import dataclass
from importlib import resources
from typing import Iterable, Optional, Sequence, Union

EVIDENCE_LABEL = {0: "chỉ đọc tài liệu", 3: "đã đọc mã", 4: "đã chạy kiểm"}
RIGHTS_LABEL = {
    0: "không có quyền tái dùng rõ",
    1: "copyleft hoặc license một phần",
    2: "license dễ dãi",
}
REUSE_MIN = {"permissive": 2, "open": 1, "any": 0}
STR_OR_LIST = Union[str, Sequence[str], None]


def fold(text: str) -> str:
    """Hạ chữ thường, bỏ dấu tiếng Việt để tìm không phân biệt dấu."""
    text = unicodedata.normalize("NFD", (text or "").lower().replace("đ", "d"))
    return "".join(c for c in text if unicodedata.category(c) != "Mn")


def _as_set(value: STR_OR_LIST) -> Optional[set]:
    if value is None:
        return None
    return {value} if isinstance(value, str) else set(value)


@dataclass(frozen=True)
class Item:
    """Một hồ sơ đã chấm điểm. `raw` giữ nguyên dict từ adoption.json."""

    raw: dict

    def __getattr__(self, name):
        try:
            return self.raw[name]
        except KeyError:
            raise AttributeError(name) from None

    @property
    def rights(self) -> int:
        return self.raw["breakdown"]["rights"]

    @property
    def evidence(self) -> int:
        return self.raw["breakdown"]["evidence"]

    def haystack(self) -> dict:
        r = self.raw
        return {
            "name": fold(r["name"] + " " + (r.get("repo") or "")),
            "id": fold(r["id"]),
            "tags": fold(r["category"] + " " + r["use_for"] + " " + r["group"]),
            "summary": fold(r["summary"]),
        }


class Library:
    def __init__(self, data: dict, exemplars: Optional[dict] = None):
        self.meta: dict = data["meta"]
        self.items: list[Item] = [Item(i) for i in data["items"]]
        self._by_id = {i.raw["id"]: i for i in self.items}
        self._hay = {i.raw["id"]: i.haystack() for i in self.items}
        ex = exemplars or {"meta": {}, "items": []}
        self.exemplar_meta: dict = ex["meta"]
        self._exemplars: list[dict] = ex["items"]

    def exemplars(
        self,
        query: str = "",
        *,
        type: STR_OR_LIST = None,
        industry: STR_OR_LIST = None,
        min_score: Optional[int] = None,
        reuse: str = "any",
        limit: Optional[int] = 20,
    ) -> list[dict]:
        """Mẫu hay, đẹp, nổi tiếng để bắt chước (khác `search`: đó là công cụ nên dùng).

        type: 'ui' | 'prompt' | 'code' | 'motion' | 'docs' | 'api' | 'ops' | 'test' | 'data' | 'security' | 'a11y' | 'cli' | 'db' | 'mobile' | 'game' | 'obs' | 'edu' | 'site' (hoặc danh sách). industry: ngành của mẫu type 'site' (vd 'fnb', 'saas', 'fashion'; hoặc danh sách). reuse như ở `search`, tính theo điểm quyền dùng của mẫu.
        Mỗi mẫu là dict có why_good, learn, apply, avoid, license, verified_ref, sources, score.
        """
        if reuse not in REUSE_MIN:
            raise ValueError(f"reuse phải là một trong {sorted(REUSE_MIN)}")
        types = _as_set(type)
        industries = _as_set(industry)
        tokens = fold(query).split()
        scored = []
        meta = self.exemplar_meta
        for e in self._exemplars:
            if min_score is not None:
                floor = min_score
            elif e["type"] == "site" and e["score_parts"]["rights"] == 0:
                floor = meta.get(
                    "threshold_ref", meta["threshold"]
                )  # chỉ tham khảo bố cục
            else:
                floor = meta["threshold"]
            if e["score"] < floor or e["score_parts"]["rights"] < REUSE_MIN[reuse]:
                continue
            if types and e["type"] not in types:
                continue
            if industries and e.get("industry") not in industries:
                continue
            rel = 0
            if tokens:
                name = fold(e["name"] + " " + (e.get("repo") or "") + " " + e["id"])
                body = fold(
                    " ".join(
                        [e["exemplar_of"], e["apply"], *e["why_good"], *e["learn"]]
                    )
                )
                hits = 0
                for t in tokens:
                    w = 5 * (t in name) + (t in body)
                    hits += bool(w)
                    rel += w
                if hits < len(tokens):
                    continue
            scored.append((rel, e["score"], e["stars"], e))
        scored.sort(key=lambda x: (-x[0], -x[1], -x[2], x[3]["name"].lower()))
        out = [x[3] for x in scored]
        return out if limit is None else out[:limit]

    def get(self, item_id: str) -> Item:
        try:
            return self._by_id[item_id]
        except KeyError:
            raise KeyError(
                f"không có id '{item_id}' trong kho áp dụng (chỉ giữ hồ sơ từ {self.meta['threshold']} điểm)"
            ) from None

    def groups(self) -> dict:
        out: dict = {}
        for i in self.items:
            out[i.group] = out.get(i.group, 0) + 1
        return dict(sorted(out.items(), key=lambda x: -x[1]))

    def categories(self, group: Optional[str] = None) -> dict:
        out: dict = {}
        for i in self.items:
            if group is None or i.group == group:
                out[i.category] = out.get(i.category, 0) + 1
        return dict(sorted(out.items(), key=lambda x: -x[1]))

    def search(
        self,
        query: str = "",
        *,
        group: STR_OR_LIST = None,
        category: STR_OR_LIST = None,
        min_score: int = 6,
        reuse: str = "any",
        min_evidence: int = 0,
        exclude_flagged: bool = False,
        limit: Optional[int] = 20,
    ) -> list[Item]:
        """Tìm hồ sơ. `query` rỗng = chỉ lọc, xếp theo điểm. Có `query`: xếp theo độ khớp rồi theo điểm.

        reuse: 'permissive' (license dễ dãi) | 'open' (kể cả copyleft/một phần) | 'any'.
        min_evidence: 3 = chỉ hồ sơ đã đọc mã; 4 = đã chạy kiểm.
        """
        if reuse not in REUSE_MIN:
            raise ValueError(f"reuse phải là một trong {sorted(REUSE_MIN)}")
        groups, cats = _as_set(group), _as_set(category)
        tokens = fold(query).split()
        scored = []
        for it in self.items:
            r = it.raw
            if (
                r["score"] < min_score
                or it.rights < REUSE_MIN[reuse]
                or it.evidence < min_evidence
            ):
                continue
            if (
                groups
                and r["group"] not in groups
                or cats
                and r["category"] not in cats
            ):
                continue
            if exclude_flagged and r["flags"]:
                continue
            rel = 0
            if tokens:
                h = self._hay[r["id"]]
                hits = 0
                for t in tokens:
                    w = (
                        5 * (t in h["name"])
                        + 4 * (t in h["id"])
                        + 3 * (t in h["tags"])
                        + (t in h["summary"])
                    )
                    hits += bool(w)
                    rel += w
                if hits < len(tokens):  # mọi từ khóa phải xuất hiện đâu đó
                    continue
            scored.append((rel, r["score"], it))
        scored.sort(key=lambda x: (-x[0], -x[1], x[2].raw["name"].lower()))
        out = [x[2] for x in scored]
        return out if limit is None else out[:limit]

    def compare(self, ids: Iterable[str]) -> list[dict]:
        """Bảng so sánh các hồ sơ theo cùng một bộ cột."""
        rows = []
        for i in ids:
            it = self.get(i)
            r = it.raw
            rows.append(
                {
                    "id": r["id"],
                    "name": r["name"],
                    "score": r["score"],
                    "category": r["category"],
                    "license": r["license"],
                    "rights": RIGHTS_LABEL[it.rights],
                    "evidence": EVIDENCE_LABEL.get(it.evidence, str(it.evidence)),
                    "verified": f"{r.get('last_verified_at') or '?'} @ {(r.get('verified_ref') or '')[:8] or '?'}",
                    "flags": r["flags"],
                    "profile_url": r["profile_url"],
                }
            )
        return rows

    def checklist(self, item_id: str) -> list[str]:
        """Danh sách việc cần làm trước khi áp dụng, thêm theo điểm yếu cụ thể của hồ sơ."""
        it = self.get(item_id)
        r = it.raw
        ref = (r.get("verified_ref") or "")[:12]
        out = [
            f"Đọc hồ sơ gốc: {r['profile_url']}",
            f"Ghim phiên bản; mã đã đọc ở {ref or 'không rõ commit'} ({r.get('last_verified_at') or 'không rõ ngày'}), xem phần đã đổi kể từ đó.",
            "Đọc LICENSE thật của repo (code, model, dữ liệu, font có thể khác nhau).",
            "Ghi lại dữ liệu rời máy (telemetry, API bên thứ ba) và quyền tool/hook mà nó đòi.",
            "Thử ở phạm vi dự án/nhánh riêng hoặc sandbox, có phép đo trước/sau và đường gỡ.",
        ]
        if it.evidence == 0:
            out.append(
                "Hồ sơ mới đọc tài liệu: coi tuyên bố hiệu năng/tính năng là chưa kiểm, tự đọc mã trước khi phụ thuộc."
            )
        if it.rights == 1:
            out.append(
                "License copyleft hoặc có phần riêng: xác định nghĩa vụ chia sẻ/ghi công trước khi nhúng vào mã đóng."
            )
        if it.rights == 0:
            out.append(
                "Không có quyền tái dùng rõ: không sao chép mã/nội dung; chỉ học ý tưởng hoặc xin phép tác giả."
            )
        for flag in r["flags"]:
            out.append(f"Cờ rủi ro của hồ sơ: {flag}.")
        return out


def load() -> Library:
    """Nạp dữ liệu đóng gói kèm thư viện."""
    text = (
        resources.files("stored_kb")
        .joinpath("data/adoption.json")
        .read_text(encoding="utf-8")
    )
    ex = resources.files("stored_kb").joinpath("data/exemplars.json")
    exemplars = json.loads(ex.read_text(encoding="utf-8")) if ex.is_file() else None
    return Library(json.loads(text), exemplars)
