# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên: Nguyễn Hoàng Đức Huy  Mã sinh viên: N25DTCN093

Quyết định: **giữ** (đúng ở mọi trường hợp, giữ nguyên), **sửa** (giữ cách làm của AI, thêm hoặc thay vài dòng), **loại bỏ** (bỏ cách làm của AI, viết lại).
Bằng chứng: tên test `test_em_` em viết hoặc số đo thời gian em tự đo, kết quả với bản của AI và với bản em đã sửa.

| Hàm | Trường hợp em thử | Test hoặc số đo | Kết quả với bản AI | Quyết định | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|---|---|---|---|---|---|---|
| `note` | Nhật ký đầy, thêm dòng mới | `test_em_note_keeps_newest_on_right_and_drops_oldest` | Sai thứ tự: dùng `appendleft`, làm dòng mới nằm bên trái; deque loại dòng bên phải | Sửa | Đổi `room.log.appendleft(text)` thành `room.log.append(text)` | Đạt: giữ đúng hai dòng mới nhất theo thứ tự cũ trước, mới sau |
| `peek_next` | Hàng chờ rỗng | `test_em_peek_next_empty_queue_returns_none` | Phát sinh `IndexError` khi truy cập `[0]` | Sửa | Kiểm tra `room.waiting` trước khi truy cập; rỗng thì trả `None` | Đạt: trả `None`, không đổi hàng chờ |
| `move_all_to_backup` | Hàng chờ dài 25.000–100.000 phần tử | `do_thoi_gian_move_backup.py` | Đúng kết quả nhưng chậm do lặp `list.pop(0)`; độ phức tạp O(n²) | Sửa | Bỏ bản sao list và vòng lặp `pop(0)`; dùng `moved = list(room.waiting)` rồi `room.waiting.clear()` | Đạt: giữ nguyên thứ tự, làm rỗng deque; thời gian tăng gần tuyến tính |
| `waiting_position` | Hàng chờ rỗng và không tìm thấy mã | `test_em_waiting_position_empty_and_missing` | Đúng, trả `None` | Giữ | Không sửa; duyệt deque tuần tự là O(n), phù hợp yêu cầu tìm vị trí | Đạt |

Bảng số đo `move_all_to_backup` (máy chạy bài; trung bình 3 lần, đơn vị ms):

| n | Bản AI (ms) | Tỉ lệ | Bản đã sửa (ms) | Tỉ lệ |
|---|---:|---:|---:|---:|
| 25 000 | 40.660 | 1.00x | 0.423 | 1.00x |
| 50 000 | 139.540 | 3.43x | 1.106 | 2.61x |
| 100 000 | 608.378 | 14.97x | 2.602 | 6.15x |

Kết quả cuối cùng của `python -m pytest -q test_ai_phong_thi.py`: **8 passed**.

Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai? Vì test ban đầu chỉ kiểm tra trường hợp thông thường, chưa kiểm tra hàng chờ rỗng, thứ tự nhật ký khi deque đầy và hiệu năng với dữ liệu lớn. Do đó lỗi biên và lỗi độ phức tạp không bị phát hiện.

Nếu em dùng AI trong phần này, ghi lại câu lệnh đã gửi và chỗ em không đồng ý với câu trả lời:

- Câu lệnh: “Hãy rà soát bốn hàm note, peek_next, move_all_to_backup, waiting_position theo yêu cầu đề IT-301; tìm lỗi ở hàng chờ rỗng, nhật ký deque(maxlen), thứ tự dữ liệu và độ phức tạp khi n lớn. Đề xuất test pytest và cách sửa.”
- Chỗ không đồng ý và bằng chứng: Không thể kết luận module đúng chỉ vì 4 test có sẵn đều xanh. `note` dùng `appendleft` trái quy ước nhật ký; `peek_next` lỗi khi deque rỗng; `move_all_to_backup` dùng `pop(0)` gây O(n²). Các test `test_em_` và bảng timeit ở trên chứng minh các điểm này.
