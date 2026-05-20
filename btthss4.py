tong_doanh_thu = 0
doanh_thu_trung_binh = 0
so_ngay_dat_muc_tieu = 0

for ngay in range(1, 8):
    doanh_thu_ngay = int(input(f'Nhập doanh thu Ngày {ngay}: '))
    tong_doanh_thu += doanh_thu_ngay
    
    if doanh_thu_ngay >= 5_000_000:
        so_ngay_dat_muc_tieu += 1

print('--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---')
print(f'Tổng doanh thu cả tuần: {tong_doanh_thu}')
print(f'Doanh thu trung bình mỗi ngày: {tong_doanh_thu / 7}')
print(f'Số ngày đạt doanh thu mục tiêu: {so_ngay_dat_muc_tieu}')