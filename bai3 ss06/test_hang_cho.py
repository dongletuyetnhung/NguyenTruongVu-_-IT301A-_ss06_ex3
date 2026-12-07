from hang_cho import RideQueue


def test_hang_cho_rong():
    queue = RideQueue()
    assert queue.size() == 0
    assert queue.serve() is None
    assert queue.position("YC01") is None
    assert queue.cancel("YC01") is False


def test_thu_tu_va_vi_tri():
    queue = RideQueue()
    queue.join("YC01")
    queue.join("YC02")
    queue.join("YC03")

    assert queue.position("YC01") == 1
    assert queue.position("YC03") == 3
    assert queue.position("YC10") is None

    served = queue.serve()
    assert served == "YC01"
    assert queue.size() == 2
    assert queue.position("YC02") == 1


def test_huy_dau_cuoi_va_khong_co():
    queue = RideQueue()
    for item in ("YC01", "YC02", "YC03", "YC04"):
        queue.join(item)

    assert queue.cancel("YC01") is True
    assert queue.position("YC02") == 1
    assert queue.cancel("YC04") is True
    assert queue.size() == 2
    assert queue.cancel("YC04") is False
    assert queue.cancel("YC99") is False


def test_kich_ban_san_bay():
    queue = RideQueue()
    for code in ("YC01", "YC02", "YC03", "YC04"):
        queue.join(code)

    assert queue.serve() == "YC01"
    assert queue.serve() == "YC02"
    assert queue.position("YC04") == 2
    assert queue.position("YC09") is None
    assert queue.cancel("YC03") is True
    assert queue.cancel("YC09") is False
    assert queue.serve() == "YC04"
    assert queue.serve() is None
    assert queue.size() == 0