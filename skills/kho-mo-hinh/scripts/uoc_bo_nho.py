#!/usr/bin/env python3
"""Ước lượng bộ nhớ để PHỤC VỤ một mô hình ngôn ngữ: trọng số + bộ nhớ đệm khóa-giá trị (KV).

Đọc `config.json` đã tải về máy, không gọi mạng. Kết quả là phép ước để loại
phương án chắc chắn không vừa; con số cuối vẫn là số đo trên máy thật.

Dùng:
  python3 -I uoc_bo_nho.py --config config.json --tham-so-ty 8.03 --bit 16 \\
      --ngu-canh 8192 --dong-thoi 16 --gpu-gib 24
  python3 -I uoc_bo_nho.py --config config.json --trong-so-gib 4.6 --ngu-canh 8192 --gpu-gib 12
  python3 -I uoc_bo_nho.py --tu-kiem

`--trong-so-gib` (tổng cỡ tệp trọng số thật) chính xác hơn `--tham-so-ty` nhân `--bit`.
Mã thoát: 0 vừa, 2 không vừa, 1 đầu vào sai hoặc kiến trúc không tính được.
"""

import argparse
import json
import math
import sys

GIB = 1024**3
KHONG_HO_TRO = (
    "kv_lora_rank",
    "q_lora_rank",
)  # nén KV kiểu MLA: công thức dưới đây sai
LOP_CO_KV = {"full_attention", "sliding_attention", "attention"}


def doc_kien_truc(config: dict) -> dict:
    """Lấy số lớp, số đầu KV, cỡ mỗi đầu; mô hình đa phương thức thì đọc `text_config`."""
    goc = config.get("text_config") or config
    for khoa in KHONG_HO_TRO:
        if goc.get(khoa):
            raise ValueError(
                f"config có `{khoa}`: KV được nén theo cách khác, script không tính được"
            )
    kieu_lop = goc.get("layer_types") or []
    la = sorted(set(kieu_lop) - LOP_CO_KV)
    if la:
        raise ValueError(
            f"có lớp không dùng KV thường ({', '.join(la)}): script không tính được"
        )
    thieu = [k for k in ("num_hidden_layers", "num_attention_heads") if not goc.get(k)]
    if thieu:
        raise ValueError(f"config thiếu {', '.join(thieu)}")
    dau = goc["num_attention_heads"]
    co_dau = goc.get("head_dim")
    if not co_dau:
        if not goc.get("hidden_size"):
            raise ValueError("config thiếu cả `head_dim` lẫn `hidden_size`")
        co_dau = goc["hidden_size"] // dau
    canh_bao = []
    if goc.get("sliding_window") or "sliding_attention" in kieu_lop:
        canh_bao.append("có cửa sổ trượt: KV thật có thể nhỏ hơn, đây là cận trên")
    return {
        "lop": goc["num_hidden_layers"],
        "dau_kv": goc.get("num_key_value_heads") or dau,
        "co_dau": co_dau,
        "ngu_canh_toi_da": goc.get("max_position_embeddings"),
        "canh_bao": canh_bao,
    }


def byte_kv_moi_token(kt: dict, byte_kv: float) -> float:
    """Hai ma trận (khóa và giá trị) cho mỗi lớp."""
    return 2 * kt["lop"] * kt["dau_kv"] * kt["co_dau"] * byte_kv


def uoc(kt, trong_so_gib, ngu_canh, dong_thoi, byte_kv, gpu_gib, chua_lai):
    moi_token = byte_kv_moi_token(kt, byte_kv)
    kv_gib = moi_token * ngu_canh * dong_thoi / GIB
    dung_duoc = gpu_gib * (1 - chua_lai)
    con_cho_kv = dung_duoc - trong_so_gib
    tong_token = max(0, math.floor(con_cho_kv * GIB / moi_token))
    return {
        "kv_byte_moi_token": moi_token,
        "trong_so_gib": trong_so_gib,
        "kv_gib": kv_gib,
        "tong_gib": trong_so_gib + kv_gib,
        "dung_duoc_gib": dung_duoc,
        "vua": trong_so_gib + kv_gib <= dung_duoc,
        "tong_token_kv": tong_token,
        "ngu_canh_toi_da": tong_token // dong_thoi,
        "dong_thoi_toi_da": tong_token // ngu_canh,
    }


def tu_kiem() -> None:
    llama8b = {
        "num_hidden_layers": 32,
        "num_attention_heads": 32,
        "num_key_value_heads": 8,
        "hidden_size": 4096,
    }
    kt = doc_kien_truc(llama8b)
    assert byte_kv_moi_token(kt, 2) == 131072  # 1 GiB cho mỗi 8.192 token
    kq = uoc(kt, 15.0, 8192, 1, 2, 24, 0)
    assert abs(kq["kv_gib"] - 1.0) < 1e-12 and kq["vua"]
    # Đúng bằng sức chứa thì vừa, thêm một luồng thì không.
    assert uoc(kt, 15.0, 8192, 9, 2, 24, 0)["vua"]
    assert not uoc(kt, 15.0, 8192, 10, 2, 24, 0)["vua"]
    assert kq["dong_thoi_toi_da"] == 9
    # Trọng số đã to hơn máy thì không được ra số âm.
    qua = uoc(kt, 30.0, 8192, 1, 2, 24, 0)
    assert qua["ngu_canh_toi_da"] == 0 and not qua["vua"]
    # Không khai số đầu KV thì mỗi đầu chú ý một KV (gấp 4 lần ở đây).
    khong_gop = dict(llama8b)
    del khong_gop["num_key_value_heads"]
    assert byte_kv_moi_token(doc_kien_truc(khong_gop), 2) == 4 * 131072
    # `head_dim` ghi rõ phải thắng phép chia, và phải nhìn vào `text_config`.
    long_nhau = {"text_config": {**llama8b, "head_dim": 256}, "vision_config": {}}
    assert doc_kien_truc(long_nhau)["co_dau"] == 256
    for hong in (
        {**llama8b, "kv_lora_rank": 512},
        {**llama8b, "layer_types": ["full_attention", "mamba"]},
        {"hidden_size": 4096},
    ):
        try:
            doc_kien_truc(hong)
        except ValueError:
            continue
        raise AssertionError(f"phải từ chối: {hong}")
    print("tự kiểm: đạt")


def main() -> int:
    p = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    p.add_argument("--config", help="đường dẫn config.json trên máy")
    p.add_argument("--tham-so-ty", type=float, help="số tham số, tính bằng tỷ")
    p.add_argument(
        "--bit", type=float, default=16, help="số bit mỗi tham số (mặc định 16)"
    )
    p.add_argument(
        "--trong-so-gib",
        type=float,
        help="tổng cỡ tệp trọng số, GiB; thay cho --tham-so-ty",
    )
    p.add_argument(
        "--ngu-canh", type=int, default=8192, help="token vào cộng ra của MỘT yêu cầu"
    )
    p.add_argument("--dong-thoi", type=int, default=1, help="số yêu cầu cùng lúc")
    p.add_argument(
        "--byte-kv", type=float, default=2, help="byte mỗi phần tử KV (16 bit = 2)"
    )
    p.add_argument("--gpu-gib", type=float, help="bộ nhớ máy, GiB")
    p.add_argument(
        "--chua-lai",
        type=float,
        default=0.1,
        help="phần chừa cho việc khác (đề xuất 0,1)",
    )
    p.add_argument("--tu-kiem", action="store_true")
    a = p.parse_args()
    if a.tu_kiem:
        tu_kiem()
        return 0
    try:
        if not a.config or not a.gpu_gib:
            raise ValueError("cần --config và --gpu-gib")
        if (a.tham_so_ty is None) == (a.trong_so_gib is None):
            raise ValueError("cần đúng một trong hai: --tham-so-ty hoặc --trong-so-gib")
        if (
            min(a.ngu_canh, a.dong_thoi, a.byte_kv, a.gpu_gib, a.bit) <= 0
            or not 0 <= a.chua_lai < 1
        ):
            raise ValueError(
                "ngữ cảnh, đồng thời, byte, bit, GPU phải dương; --chua-lai trong [0, 1)"
            )
        with open(a.config, encoding="utf-8") as f:
            kt = doc_kien_truc(json.load(f))
    except (OSError, ValueError) as loi:
        print(f"lỗi: {loi}", file=sys.stderr)
        return 1
    trong_so = (
        a.trong_so_gib
        if a.trong_so_gib is not None
        else a.tham_so_ty * 1e9 * a.bit / 8 / GIB
    )
    kq = uoc(kt, trong_so, a.ngu_canh, a.dong_thoi, a.byte_kv, a.gpu_gib, a.chua_lai)
    print(f"trọng số        {kq['trong_so_gib']:8.2f} GiB")
    print(
        f"KV              {kq['kv_gib']:8.2f} GiB  ({a.dong_thoi} luồng x {a.ngu_canh} token)"
    )
    print(f"tổng / dùng được{kq['tong_gib']:8.2f} / {kq['dung_duoc_gib']:.2f} GiB")
    print("kết luận:", "vừa (còn phải đo thật)" if kq["vua"] else "KHÔNG vừa")
    print(
        f"với máy này: tối đa {kq['ngu_canh_toi_da']} token mỗi luồng, hoặc {kq['dong_thoi_toi_da']} luồng"
    )
    if kt["ngu_canh_toi_da"] and a.ngu_canh > kt["ngu_canh_toi_da"]:
        print(
            f"cảnh báo: mô hình chỉ khai {kt['ngu_canh_toi_da']} vị trí",
            file=sys.stderr,
        )
    for dong in kt["canh_bao"]:
        print(f"cảnh báo: {dong}", file=sys.stderr)
    return 0 if kq["vua"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
