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
import contextlib
import io
import json
import math
import re
import sys
import tempfile
from pathlib import Path

GIB = 1024**3
KHONG_HO_TRO = (
    "kv_lora_rank",
    "q_lora_rank",
)  # nén KV kiểu MLA: công thức dưới đây sai
LOP_CO_KV = {"full_attention", "sliding_attention", "attention"}
# Khóa chỉ có ở mô hình lai (Nemotron-H, Jamba, Falcon-H1, Qwen3-Next...): có lớp không giữ
# KV, hoặc lớp nào cũng giữ thêm một trạng thái kiểu khác.
DAU_LAI = re.compile(
    r"mamba|ssm|hybrid|rwkv|block_type|attn_layer_(idx|ind|offset|period|pattern)|attn_idx"
    r"|^linear_|full_attention_interval|^mb_per_layer$"
)


class BoDoc(argparse.ArgumentParser):
    """argparse thoát mã 2 khi tham số sai; ở đây 2 nghĩa là không vừa."""

    def error(self, message):
        self.print_usage(sys.stderr)
        self.exit(1, f"lỗi: {message} (số thập phân dùng dấu chấm)\n")


def so_duong(goc: dict, khoa: str) -> int:
    """Số lớp, số đầu, cỡ đầu phải là số nguyên dương; số âm sẽ cho kết luận "vừa" sai."""
    v = goc[khoa]
    if type(v) is not int or v <= 0:
        raise ValueError(f"`{khoa}` phải là số nguyên dương, config ghi {v!r}")
    return v


def doc_kien_truc(config: dict) -> dict:
    """Lấy số lớp, số đầu KV, cỡ mỗi đầu; mô hình đa phương thức thì đọc `text_config`."""
    if not isinstance(config, dict):
        raise ValueError("config phải là một đối tượng JSON")
    goc = config.get("text_config") or config
    if not isinstance(goc, dict):
        raise ValueError("`text_config` phải là một đối tượng JSON")
    for khoa in KHONG_HO_TRO:
        if goc.get(khoa):
            raise ValueError(
                f"config có `{khoa}`: KV được nén theo cách khác, script không tính được"
            )
    kieu_lop = goc.get("layer_types") or []
    if not isinstance(kieu_lop, list):
        raise ValueError("`layer_types` phải là một danh sách")
    lai = [k for k, v in goc.items() if v and DAU_LAI.search(k)]
    # MiniMax: 1 là chú ý đủ, 0 là chú ý tuyến tính (không giữ KV theo token).
    if 0 in (goc.get("attn_type_list") or []):
        lai.append("attn_type_list")
    if lai and not kieu_lop:
        raise ValueError(
            f"config có `{lai[0]}`: mô hình lai, bộ nhớ mỗi lớp không giống nhau, "
            "script không tính được; dùng hf-mem hoặc đo thật"
        )
    # Falcon đời đầu: `multi_query` nghĩa là một đầu KV, dù `num_kv_heads` ghi số khác.
    kieu_moi = goc.get("new_decoder_architecture") and goc.get("num_kv_heads")
    if goc.get("multi_query") and not goc.get("num_key_value_heads") and not kieu_moi:
        raise ValueError(
            "config dùng `multi_query` kiểu cũ: script không tính được số đầu KV"
        )
    la = sorted(set(kieu_lop) - LOP_CO_KV)
    if la:
        raise ValueError(
            f"có lớp không dùng KV thường ({', '.join(la)}): script không tính được"
        )
    thieu = [k for k in ("num_hidden_layers", "num_attention_heads") if not goc.get(k)]
    if thieu:
        raise ValueError(f"config thiếu {', '.join(thieu)}")
    so_lop, dau = (
        so_duong(goc, "num_hidden_layers"),
        so_duong(goc, "num_attention_heads"),
    )
    if goc.get("head_dim"):
        co_dau = so_duong(goc, "head_dim")
    elif goc.get("hidden_size"):
        co_dau = so_duong(goc, "hidden_size") // dau
        if not co_dau:
            raise ValueError("`hidden_size` nhỏ hơn số đầu chú ý")
    else:
        raise ValueError("config thiếu cả `head_dim` lẫn `hidden_size`")
    canh_bao = []
    # `layer_types` nói rõ từng lớp; không có thì xem cửa sổ có đang bật không (Qwen2.5 khai mà tắt).
    if kieu_lop:
        co_truot = "sliding_attention" in kieu_lop
    else:
        co_truot = goc.get("sliding_window") and goc.get("use_sliding_window", True)
    if co_truot:
        canh_bao.append("có cửa sổ trượt: KV thật có thể nhỏ hơn, đây là cận trên")
    khoa_kv = [k for k in ("num_key_value_heads", "num_kv_heads") if goc.get(k)]
    if khoa_kv:
        dau_kv = so_duong(goc, khoa_kv[0])
    else:
        dau_kv = dau
        canh_bao.append(
            "config không khai số đầu KV: tính mỗi đầu chú ý một KV, đây là cận trên"
        )
    tong_phan_tu = so_lop * dau_kv * co_dau
    if goc.get("global_head_dim"):
        # Gemma 4: lớp chú ý toàn phần có cỡ đầu riêng, đôi khi cả số đầu KV riêng.
        kv_rieng = goc.get("num_global_key_value_heads") and goc.get(
            "attention_k_eq_v", True
        )
        rieng = so_duong(goc, "global_head_dim") * (
            so_duong(goc, "num_global_key_value_heads") if kv_rieng else dau_kv
        )
        so_rieng = kieu_lop.count("full_attention") if kieu_lop else so_lop
        tong_phan_tu += so_rieng * (rieng - dau_kv * co_dau)
    if goc.get("num_kv_shared_layers"):
        canh_bao.append("có lớp dùng chung KV: số này là cận trên")
    return {
        "lop": so_lop,
        "dau_kv": dau_kv,
        "co_dau": co_dau,
        "tong_phan_tu": tong_phan_tu,
        "ngu_canh_toi_da": goc.get("max_position_embeddings"),
        "canh_bao": canh_bao,
    }


def byte_kv_moi_token(kt: dict, byte_kv: float) -> float:
    """Hai ma trận (khóa và giá trị), cộng qua mọi lớp."""
    return 2 * kt["tong_phan_tu"] * byte_kv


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
    kt = doc_kien_truc(khong_gop)
    assert byte_kv_moi_token(kt, 2) == 4 * 131072
    assert "không khai số đầu KV" in kt["canh_bao"][0]
    # Falcon 40B ghi số đầu KV ở khóa khác.
    falcon40 = {**khong_gop, "num_kv_heads": 8, "new_decoder_architecture": True}
    kt = doc_kien_truc(falcon40)
    assert kt["dau_kv"] == 8 and not kt["canh_bao"]
    assert doc_kien_truc({**falcon40, "multi_query": True})["dau_kv"] == 8
    # Cửa sổ trượt khai mà tắt thì không cảnh báo; bật, hoặc có lớp trượt, thì có.
    truot = {**llama8b, "sliding_window": 4096}
    assert doc_kien_truc(truot)["canh_bao"]
    assert not doc_kien_truc({**truot, "use_sliding_window": False})["canh_bao"]
    lop = ["full_attention", "sliding_attention"]
    assert doc_kien_truc({**llama8b, "layer_types": lop})["canh_bao"]
    assert not doc_kien_truc({**truot, "layer_types": lop[:1]})["canh_bao"]
    # `head_dim` ghi rõ phải thắng phép chia, và phải nhìn vào `text_config`.
    long_nhau = {"text_config": {**llama8b, "head_dim": 256}, "vision_config": {}}
    assert doc_kien_truc(long_nhau)["co_dau"] == 256
    # Gemma 4: 10 lớp toàn phần (4 đầu x 512), 50 lớp trượt (16 đầu x 256).
    gemma4 = {
        "num_hidden_layers": 60,
        "num_attention_heads": 32,
        "num_key_value_heads": 16,
        "head_dim": 256,
        "global_head_dim": 512,
        "num_global_key_value_heads": 4,
        "attention_k_eq_v": True,
        "layer_types": ["sliding_attention"] * 50 + ["full_attention"] * 10,
    }
    assert doc_kien_truc(gemma4)["tong_phan_tu"] == 50 * 4096 + 10 * 2048
    khong_rieng = {**gemma4, "attention_k_eq_v": False}
    assert doc_kien_truc(khong_rieng)["tong_phan_tu"] == 50 * 4096 + 10 * 8192
    # Khóa trông giống mà không phải mô hình lai thì vẫn tính (MiniMax-M2, tên lớp chuẩn hóa).
    thuong = {**llama8b, "attn_type_list": [1, 1], "attn_layer_norm": True}
    thuong["layernorm_linear_attention_beta"] = 1.0
    assert doc_kien_truc(thuong)["dau_kv"] == 8
    for hong in (
        {**llama8b, "kv_lora_rank": 512},
        {**llama8b, "full_attention_interval": 4, "linear_num_key_heads": 16},
        {**llama8b, "attn_type_list": [0, 1]},
        {**llama8b, "num_hidden_layers": -32},
        {**llama8b, "num_hidden_layers": "32"},
        {**llama8b, "num_key_value_heads": 0.5},
        {**llama8b, "hidden_size": 8},
        {**llama8b, "layer_types": 3},
        {"text_config": "x"},
        {**llama8b, "layer_types": ["full_attention", "mamba"]},
        {"hidden_size": 4096},
        {**llama8b, "hybrid_override_pattern": "M-M*"},
        {**llama8b, "attn_layer_period": 8, "mamba_d_state": 16},
        {**llama8b, "mamba_d_ssm": 768},
        {**khong_gop, "multi_query": True},
        {**khong_gop, "multi_query": True, "num_kv_heads": 32},
        [llama8b],
    ):
        try:
            doc_kien_truc(hong)
        except ValueError:
            continue
        raise AssertionError(f"phải từ chối: {hong}")
    # Chạy cả lệnh: đầu vào sai là mã 1, không lẫn với mã 2 (không vừa).
    with tempfile.TemporaryDirectory() as thu_muc:
        tep = Path(thu_muc) / "config.json"
        # Tệp lưu từ Windows hay có BOM ở đầu.
        tep.write_text(json.dumps(llama8b), encoding="utf-8-sig")
        for ma, tham_so in (
            (0, ("--trong-so-gib", "15", "--gpu-gib", "24")),
            (2, ("--trong-so-gib", "30", "--gpu-gib", "24")),
            (1, ("--trong-so-gib", "4,6", "--gpu-gib", "80")),
            (1, ("--trong-so-gib", "-15", "--gpu-gib", "8")),
            (1, ("--trong-so-gib", "0", "--gpu-gib", "8")),
            (1, ("--trong-so-gib", "nan", "--gpu-gib", "8")),
            (1, ("--tham-so-ty", "-8", "--gpu-gib", "8")),
            (1, ("--tham-so-ty", "8", "--gpu-gib", "inf")),
        ):
            ra = io.StringIO()
            with contextlib.redirect_stdout(ra), contextlib.redirect_stderr(ra):
                try:
                    that = main(["--config", str(tep), *tham_so])
                except SystemExit as thoat:
                    that = thoat.code
            assert that == ma, (tham_so, that, ra.getvalue())
    print("tự kiểm: đạt")


def main(argv=None) -> int:
    p = BoDoc(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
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
    a = p.parse_args(argv)
    if a.tu_kiem:
        tu_kiem()
        return 0
    try:
        if not a.config or not a.gpu_gib:
            raise ValueError("cần --config và --gpu-gib")
        if (a.tham_so_ty is None) == (a.trong_so_gib is None):
            raise ValueError("cần đúng một trong hai: --tham-so-ty hoặc --trong-so-gib")
        trong_so_vao = a.trong_so_gib if a.trong_so_gib is not None else a.tham_so_ty
        phai_duong = (
            a.ngu_canh,
            a.dong_thoi,
            a.byte_kv,
            a.gpu_gib,
            a.bit,
            trong_so_vao,
        )
        if (
            not all(math.isfinite(v) and v > 0 for v in phai_duong)
            or not 0 <= a.chua_lai < 1
        ):
            raise ValueError(
                "trọng số, ngữ cảnh, đồng thời, byte, bit, GPU phải dương và hữu hạn; "
                "--chua-lai trong [0, 1)"
            )
        with open(a.config, encoding="utf-8-sig") as f:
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
