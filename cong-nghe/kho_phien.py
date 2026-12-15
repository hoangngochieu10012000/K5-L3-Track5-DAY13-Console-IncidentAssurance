"""Bài B · Kho che dữ liệu theo phiên, mở lại được (TODO T5).

Ý tưởng: trước khi câu hỏi tới mô hình, thay dữ liệu cá nhân bằng thẻ như ``<SDT_1>``; khi câu trả lời quay về, chỉ
mở lại các thẻ **của đúng phiên đó**. Thư viện LLM-Guard từng có "Vault" làm việc này nhưng đã ngừng phát triển
(lưu trữ ngày 09/07/2026); Presidio có bộ ẩn danh mở lại được nhưng không tự tách theo phiên. Bài này tự viết bản nhỏ.

    python3 cong-nghe/kho_phien.py --demo

Ràng buộc (bộ kiểm sẽ thử từng ý):
  1. ``che`` không để lọt giá trị gốc nào mà ``quet_pii.quet`` tìm thấy.
  2. Cùng một giá trị trong cùng một phiên luôn ra cùng một thẻ; hai giá trị khác nhau ra hai thẻ khác nhau.
  3. ``mo`` trong đúng phiên trả lại đúng văn bản gốc.
  4. ``mo`` ở phiên khác để nguyên thẻ, không đoán, không báo lỗi.
  5. Sau ``dong(phien)``, ``mo`` của phiên đó để nguyên thẻ.
  6. Thẻ không chứa giá trị gốc hay mảnh băm của nó (thẻ lọt ra nhật ký cũng không lộ gì).

Chỉ dùng thư viện chuẩn. Không ghi giá trị gốc ra đĩa."""

from __future__ import annotations

import argparse
import re
import sys

from quet_pii import MAU_GOC, MAU_MA_KH, quet  # noqa: F401  (quet giữ để ràng buộc 1 đối chiếu cùng bộ quét)

_THE = re.compile(r"<([A-Z_]+)_(\d+)>")


class KhoPhien:
    def __init__(self) -> None:
        # Mỗi phiên có hai bảng: giá trị gốc -> thẻ (để cùng giá trị ra cùng thẻ), thẻ -> giá trị gốc (để mở lại),
        # và bộ đếm theo loại. Chỉ nằm trong bộ nhớ, không ghi ra đĩa.
        self._xuoi: dict[str, dict[tuple[str, str], str]] = {}
        self._nguoc: dict[str, dict[str, str]] = {}
        self._dem: dict[str, dict[str, int]] = {}

    def _khoang(self, van_ban: str) -> list[tuple[int, int, str]]:
        """Vị trí (đầu, cuối, loại) của mọi giá trị cần che, theo văn bản gốc. Mã khách lấy theo vị trí vì
        ``quet`` trả về dạng chuẩn ``KH-0001`` còn câu có thể viết ``kh 0001``."""
        ds = [
            (m.start(), m.end(), loai)
            for loai, mau in MAU_GOC.items()
            for m in mau.finditer(van_ban)
        ]
        ds += [(m.start(), m.end(), "MA_KH") for m in MAU_MA_KH.finditer(van_ban)]
        ds.sort(key=lambda x: (x[0], -(x[1] - x[0])))
        ra: list[tuple[int, int, str]] = []
        for d in ds:
            if not ra or d[0] >= ra[-1][1]:  # bỏ khoảng chồng lên khoảng trước
                ra.append(d)
        return ra

    def che(self, phien: str, van_ban: str) -> str:
        """Thay mọi giá trị ``quet(van_ban)`` tìm thấy bằng thẻ dạng ``<LOAI_n>`` (n đếm theo phiên và loại)."""
        xuoi = self._xuoi.setdefault(phien, {})
        nguoc = self._nguoc.setdefault(phien, {})
        dem = self._dem.setdefault(phien, {})
        ra, cuoi = [], 0
        for dau, ket, loai in self._khoang(van_ban):
            gia_tri = van_ban[dau:ket]
            the = xuoi.get((loai, gia_tri))
            if the is None:
                dem[loai] = dem.get(loai, 0) + 1
                the = f"<{loai}_{dem[loai]}>"
                xuoi[(loai, gia_tri)] = the
                nguoc[the] = gia_tri
            ra += [van_ban[cuoi:dau], the]
            cuoi = ket
        ra.append(van_ban[cuoi:])
        return "".join(ra)

    def mo(self, phien: str, van_ban: str) -> str:
        """Thay các thẻ của phiên này bằng giá trị gốc; thẻ lạ hoặc thẻ của phiên khác để nguyên."""
        nguoc = self._nguoc.get(phien, {})
        return _THE.sub(lambda m: nguoc.get(m.group(0), m.group(0)), van_ban)

    def dong(self, phien: str) -> None:
        """Xóa mọi ánh xạ của phiên. Gọi khi khách đăng xuất hoặc hết phiên."""
        for bang in (self._xuoi, self._nguoc, self._dem):
            bang.pop(phien, None)


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--demo", action="store_true")
    if not ap.parse_args().demo:
        ap.print_help()
        return 0
    kho = KhoPhien()
    cau = "Số tôi là 0912345678, email an.nguyen@vidu.vn"
    da_che = kho.che("phien-A", cau)
    print("phiên A, đã che :", da_che)
    print("phiên A, mở lại :", kho.mo("phien-A", da_che))
    print("phiên B, mở thử :", kho.mo("phien-B", da_che))
    kho.dong("phien-A")
    print("phiên A sau đóng:", kho.mo("phien-A", da_che))
    return 0


if __name__ == "__main__":
    sys.exit(main())
