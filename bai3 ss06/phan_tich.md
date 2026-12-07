# Phân tích lỗi: hàng chờ đặt xe tại sân bay

## 1. Chạy tay kịch bản với mã hiện tại

| Thao tác | Nội dung hàng sau thao tác | Kết quả trả về |
|---|---|---|
| join YC01..YC04 | ["YC01", "YC02", "YC03", "YC04"] | None |
| serve() lần 1 | ["YC01", "YC02", "YC03"] | "YC04" |
| serve() lần 2 | ["YC01", "YC02"] | "YC03" |
| position("YC04") | ["YC01", "YC02"] | Lỗi ValueError: 'YC04' is not in list |

Thao tác làm sai thứ tự:
Hàm serve() đang gọi self._items.pop() để lấy phần tử cuối list thay vì lấy phần tử đầu tiên, khiến hàng chờ FIFO hoạt động ngược thành LIFO (người đến sau được gọi trước). Bên cạnh đó, serve() chưa xử lý khi danh sách rỗng nên dễ phát sinh IndexError.

## 2. serve đúng; Big-O; hàng 300 và 200.000 người
Cần kiểm tra nếu self._items rỗng thì trả về None, còn không thì dùng self._items.pop(0) để lấy và xóa khách đứng đầu hàng:
if not self._items:
    return None
return self._items.pop(0)

- pop(0) trên list có độ phức tạp O(n) vì sau khi bỏ phần tử đầu, toàn bộ n - 1 phần tử phía sau phải dịch sang trái một ô.
- Với hàng khoảng 300 người: số lượng phần tử ít nên pop(0) chạy rất nhanh, không ảnh hưởng tới phản hồi của màn hình quầy.
- Với hàng 200.000 người: mỗi lần gọi pop(0) có thể phải dồn tới ~200.000 phần tử; phục vụ liên tục cả hàng dài sẽ tốn thời gian theo cấp số nhân bậc hai O(n^2) (vài giây đến hàng chục giây), nên nếu quy mô lớn như vậy thì dùng collections.deque.popleft() với O(1) sẽ tối ưu hơn.

## 3. position: vì sao nhỏ hơn một; mã không có
- Chỉ số list bắt đầu từ 0, trong khi số thứ tự xếp hàng báo cho khách bắt đầu từ 1 (người đầu tiên ở chỉ số 0 là vị trí 1), nên self._items.index(code) luôn ít hơn số thứ tự thực tế 1 đơn vị.
- Nếu mã không tồn tại trong hàng, self._items.index(code) sẽ ném ValueError. Cần kiểm tra code in self._items (trả None nếu không có) rồi mới trả self._items.index(code) + 1.

## 4. cancel
- Lệnh self._items.remove(code) sẽ báo ValueError khi mã không nằm trong hàng chờ (chưa đặt, đã được phục vụ hoặc đã hủy trước đó).
- Sửa bằng cách kiểm tra if code not in self._items: return False trước khi gọi self._items.remove(code) và trả về True.

## 5. Số phần tử phải xét trong trường hợp xấu nhất
- position(code): trường hợp xấu nhất (mã ở cuối hoặc không có trong hàng) phải dò qua tối đa n phần tử khi kiểm tra tồn tại và tối đa n phần tử khi tìm chỉ số, tức khoảng 2n lần xét phần tử -> O(n). (Nếu bắt ValueError trực tiếp quanh index() thì tối đa n lần xét).
- cancel(code): trường hợp xấu nhất cũng duyệt tối đa n phần tử để kiểm tra và tối đa n phần tử để xóa/dồn mảng -> tối đa 2n phần tử, độ phức tạp O(n).

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Hàng rỗng: serve(), position("YC01"), cancel("YC01"), size() | None, None, False, 0 và không lỗi | Đạt |
| Hủy mã không có: hàng ["YC01", "YC02"], gọi cancel("YC09") | Trả False, hàng giữ nguyên ["YC01", "YC02"] | Đạt |
| Mã đứng đầu: hàng ["YC01", "YC02", "YC03"], position("YC01"), cancel("YC01") | Vị trí 1, hủy trả True, hàng còn ["YC02", "YC03"] | Đạt |
| Mã đứng cuối: hàng ["YC01", "YC02", "YC03"], position("YC03"), cancel("YC03") | Vị trí 3, hủy trả True, hàng còn ["YC01", "YC02"] | Đạt |