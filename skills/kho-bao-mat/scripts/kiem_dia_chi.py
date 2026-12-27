#!/usr/bin/env python3
"""Địa chỉ này máy chủ có được phép gọi ra không: chặn nội bộ, metadata, IPv4 bọc trong IPv6.

  python3 kiem_dia_chi.py 100.64.0.1 '[::ffff:169.254.169.254]' https://example.com/a
  python3 kiem_dia_chi.py --tu-kiem

Mã thoát: 0 mọi mục đi được, 1 có mục bị chặn. URL có tên miền thì phân giải mọi địa chỉ.
Kết quả chỉ đúng nếu lúc gọi thật kết nối tới đúng IP đã kiểm và không tự theo chuyển hướng.
"""

import argparse
import ipaddress
import socket
from urllib.parse import urlsplit

NAT64 = ipaddress.ip_network("64:ff9b::/96")
# Dải IPv6 duy nhất IANA cấp cho Internet công cộng. is_global của Python vẫn trả True
# cho fec0::/10, 5f00::/16 và ::ffff:0:a.b.c.d, nên không đủ để cho qua.
CONG_CONG_V6 = ipaddress.ip_network("2000::/3")
# Cổng chuyển tiếp 6to4 đã bỏ (RFC 7526); is_global vẫn trả True
BO_ROI = ipaddress.ip_network("192.88.99.0/24")
# Địa chỉ công cộng về hình thức nhưng là dịch vụ nội bộ của đám mây (Azure)
RIENG = {ipaddress.ip_address("168.63.129.16")}


def trai_ra(ip):
    """IP cùng mọi IPv4 nằm bên trong nó."""
    ds = [ip]
    if ip.version == 6:
        if ip.ipv4_mapped:
            ds.append(ip.ipv4_mapped)
        if ip.sixtofour:
            ds.append(ip.sixtofour)
        if ip.teredo:
            ds.extend(ip.teredo)
        if ip in NAT64 or int(ip) >> 32 == 0:
            ds.append(ipaddress.IPv4Address(int(ip) & 0xFFFFFFFF))
    return ds


def ly_do_chan(ip):
    """Lý do chặn, hoặc None nếu là địa chỉ Internet công cộng."""
    tat_ca = trai_ra(ip)
    for x in tat_ca[1:] + tat_ca[:1]:
        if x in RIENG:
            return f"{x} là dịch vụ nội bộ của đám mây"
        if x in BO_ROI:
            return f"{x} thuộc dải 6to4 đã bỏ"
        if x.is_multicast:
            return f"{x} là multicast"
        la_v6 = x.version == 6 and not x.ipv4_mapped and x not in NAT64
        if la_v6 and x not in CONG_CONG_V6:
            return f"{x} không phải địa chỉ công cộng"
        # is_global chứ không phải is_private: 100.64.0.0/10 không thuộc cả hai
        if not x.is_global and not (x.version == 6 and x.ipv4_mapped):
            return f"{x} không phải địa chỉ công cộng"
    return None


def phan_giai(ten):
    """Mọi địa chỉ A và AAAA."""
    return sorted({r[4][0].split("%")[0] for r in socket.getaddrinfo(ten, None)})


def kiem(muc, tra=phan_giai):
    """Trả về (được phép, giải thích) cho một địa chỉ hoặc URL."""
    if "://" in muc:
        try:
            u = urlsplit(muc)
            host = u.hostname
            _ = u.port
        except ValueError as e:
            return False, f"URL sai: {e}"
        if u.scheme != "https":
            return False, f"chỉ nhận https, đang là {u.scheme}"
        if u.username is not None:
            return False, "URL mang tài khoản"
    else:
        host = muc.strip("[]")
    if not host:
        return False, "không có tên máy"
    host = host.split("%")[0]
    try:
        ds = [ipaddress.ip_address(host)]
    except ValueError:
        try:
            socket.inet_aton(host)
            return False, "IPv4 viết dạng rút gọn, thập phân hoặc hex"
        except OSError:
            pass
        try:
            ds = [ipaddress.ip_address(x) for x in tra(host)]
        except (OSError, UnicodeError) as e:
            return False, f"không phân giải được: {e}"
        if not ds:
            return False, "không có địa chỉ nào"
    for ip in ds:
        ly = ly_do_chan(ip)
        if ly:
            return False, ly
    return True, "công cộng: " + ", ".join(map(str, ds))


def tu_kiem():
    """Ca biên; không dùng mạng."""
    chan = (
        "127.0.0.1 10.1.2.3 172.16.0.1 192.168.1.1 169.254.169.254 100.64.0.1 0.0.0.0 "
        "224.0.0.1 255.255.255.255 168.63.129.16 ::1 :: fe80::1%eth0 fd00:ec2::254 "
        "::ffff:169.254.169.254 ::ffff:7f00:1 64:ff9b::a9fe:a9fe 2002:7f00:1:: ::127.0.0.1 "
        "fec0::1 ::ffff:0:a9fe:a9fe 5f00::1 4000::1 192.88.99.1 "
        "2852039166 0x7f000001 0177.0.0.1 127.1 [::1] "
        "http://8.8.8.8/ https://a@8.8.8.8/ https://[::1]/ https://127.1/ https:///x"
    ).split()
    for m in chan:
        assert not kiem(m)[0], m
    for m in "8.8.8.8 1.1.1.1 2606:4700:4700::1111 ::ffff:8.8.8.8 64:ff9b::808:808 https://8.8.8.8/a".split():
        assert kiem(m)[0], (m, kiem(m))
    # một bản ghi xấu trong nhiều bản ghi tốt là chặn cả tên
    assert not kiem("https://x.test/", lambda t: ["8.8.8.8", "10.0.0.1"])[0]
    assert kiem("https://x.test/", lambda t: ["8.8.8.8", "1.1.1.1"])[0]
    assert not kiem("https://x.test/", lambda t: [])[0]
    print("tự kiểm: đạt")


def main():
    """Điểm vào dòng lệnh."""
    p = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    p.add_argument("muc", nargs="*")
    p.add_argument("--tu-kiem", action="store_true")
    a = p.parse_args()
    if a.tu_kiem:
        tu_kiem()
        return 0
    if not a.muc:
        p.error("cần ít nhất một địa chỉ hoặc URL")
    hong = 0
    for m in a.muc:
        duoc, vi = kiem(m)
        hong += not duoc
        print(f"{'ĐƯỢC' if duoc else 'CHẶN'}  {m}  {vi}")
    return 1 if hong else 0


if __name__ == "__main__":
    raise SystemExit(main())
