GIA_TRANG = 1600
TRANG_TOI_DA = 20
giay_con = 30

hang_doi = []


def gui_lenh_in(ma_sv, so_trang):
    if not ma_sv:
        return False

    if type(so_trang) is not int:
        return False

    if so_trang < 1 or so_trang > TRANG_TOI_DA:
        return False

    for lenh in hang_doi:
        if lenh["ma_sv"] == ma_sv:
            return False

    hang_doi.append({
        "ma_sv": ma_sv,
        "so_trang": so_trang
    })
    return True


def xem_hang_doi():
    if not hang_doi:
        print("Hang doi in rong.")
        return 0

    tong_so_trang = 0

    for i, lenh in enumerate(hang_doi, start=1):
        print(f"{i}. Ma SV: {lenh['ma_sv']}, "
              f"So trang: {lenh['so_trang']}")
        tong_so_trang += lenh["so_trang"]

    return tong_so_trang
def in_tiep():
    global giay_con

    if not hang_doi:
        return -1

    lenh = hang_doi[0]

    if giay_con < lenh["so_trang"]:
        return -1

    hang_doi.pop(0)
    giay_con -= lenh["so_trang"]

    return lenh["so_trang"] * GIA_TRANG
