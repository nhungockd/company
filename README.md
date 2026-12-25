# Gracy Office

- `web/`: bản app mới nhất, đã khoá bằng mã. Web và app Android lấy từ đây.
- `trang/`: trang mở khoá, đặt ở Vercel. Chỉ cần đặt lại khi sửa thư mục này.
- `nguon/nguon.bin`: mã nguồn, cũng khoá bằng mã đó.

Ra bản mới:

1. `GRACY_MA=… python3 nguon/goi.py mo nguon/nguon.bin <thư mục>` để mở mã nguồn.
2. Sửa trong `town/`, cài gói bằng `npm ci`, rồi chạy `bash b.sh`.
3. `GRACY_MA=… python3 nguon/dong.py <town/dist/index.html> web`
4. `GRACY_MA=… python3 nguon/goi.py khoa <thư mục> nguon/nguon.bin`, rồi commit và đẩy lên `main`.

Web và app Android tự lấy bản mới trong khoảng 5 đến 10 phút. Không ghi mã mở vào kho này.
