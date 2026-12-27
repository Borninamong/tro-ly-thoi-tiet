def nhap_nhiet_do():
    """Hỏi người dùng nhiệt độ hiện tại.

    Args:
        Không có.

    Returns:
        int: Nhiệt độ, đơn vị độ C.
    """
    return int(input("Nhiệt độ (độ C): "))


def hoi_troi_mua():
    """Hỏi người dùng trời có mưa không.

    Args:
        Không có.

    Returns:
        bool: True nếu người dùng nhập "c", ngược lại False.
    """
    return input("Trời có mưa không? (c/k): ") == "c"


def goi_y_trang_phuc(nhiet_do, troi_mua):
    """Gợi ý trang phục theo thời tiết.

    Args:
        nhiet_do (int): Nhiệt độ, đơn vị độ C.
        troi_mua (bool): True nếu trời mưa.

    Returns:
        str: "Áo ấm" nếu dưới 20 độ, ngược lại "Áo thun".
             Thêm ", mang áo mưa" nếu trời mưa.
    """
    if nhiet_do < 20:
        goi_y = "Áo ấm"
    else:
        goi_y = "Áo thun"
    if troi_mua:
        goi_y = goi_y + ", mang áo mưa"
    return goi_y


def hien_thi_ket_qua(goi_y):
    """In gợi ý trang phục ra màn hình.

    Args:
        goi_y (str): Nội dung gợi ý.

    Returns:
        None
    """
    print("Gợi ý:", goi_y)


nhiet_do = nhap_nhiet_do()
troi_mua = hoi_troi_mua()
hien_thi_ket_qua(goi_y_trang_phuc(nhiet_do, troi_mua))