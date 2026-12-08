PHÂN TÍCH VÀ THIẾT KẾ

1. Input / Output
- digits_value(digits): vào str -> ra int; rỗng hoặc có chữ lạ -> None.
- parse_amount(text): vào str -> ra int; sai nhóm, ký tự lạ, rỗng, chỉ có "đ" -> None.
- total_amounts(texts): vào list str -> ra (tổng hợp lệ, số dòng sai); rỗng -> (0, 0).

2. Ba câu hỏi kiểm tra
- digits_value:
  + Cơ sở: rỗng -> None; 1 ký tự -> giá trị số (hoặc None).
  + Ghép: kết quả phần đầu * 10 + chữ số cuối.
  + Tiến về cơ sở: bỏ dần 1 chữ số cuối.
- total_amounts:
  + Cơ sở: list rỗng -> (0, 0).
  + Ghép: lấy kết quả texts[1:], cộng texts[0] nếu đúng hoặc tăng lỗi thêm 1.
  + Tiến về cơ sở: bỏ dần phần tử đầu texts[1:].

3. Chạy tay digits_value("305") và truyền None
- Đi xuống: "305" -> "30" -> "3" (ra 3).
- Quay lên: "30" -> 3 * 10 + 0 = 30; "305" -> 30 * 10 + 5 = 305.
- Gặp ký tự lạ ở tầng nào thì tầng đó trả None, các tầng trên thấy None cũng trả None theo.

4. Các bước của parse_amount
1. Bỏ khoảng trắng hai đầu.
2. Bỏ "đ" ở cuối và khoảng trắng trước nó.
3. Rỗng -> None.
4. Nếu có dấu chấm: nhóm đầu 1-3 số, các nhóm sau 3 số.
5. Ghép lại và gọi digits_value.
Phải bỏ khoảng trắng và "đ" trước khi kiểm tra nhóm để không sai độ dài nhóm cuối.

5. Bỏ chữ số cuối và bỏ chữ số đầu
- Bỏ cuối: chỉ cần nhân kết quả con với 10 rồi cộng chữ số cuối.
- Bỏ đầu: phải biết thêm độ dài chuỗi còn lại để nhân với 10^(len - 1).

6. Bộ dữ liệu thử
- " 20.000 đ " -> mong đợi: 20000 | chạy: 20000
- "đ" -> mong đợi: None | chạy: None
- "1.23.456" -> mong đợi: None | chạy: None
- "12a" -> mong đợi: None | chạy: None
- "0" -> mong đợi: 0 | chạy: 0
- ["120.000đ", "85.500", "abc", "1.000.000đ"] -> mong đợi: (1205500, 1) | chạy: (1205500, 1)

7. Độ phức tạp
- digits_value: O(d) (hoặc O(d^2) do cắt chuỗi) với d chữ số.
- total_amounts: O(n * d) với n dòng, mỗi dòng tối đa d chữ số.
