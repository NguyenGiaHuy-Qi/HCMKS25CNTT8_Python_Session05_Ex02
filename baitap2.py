for i in range(1,4):
    ds = input (f"Chi nhánh {i} doanh thu 3 lớp: ").split()
    tong = 0
    for j in range(3):
        tong += int(ds[j])  
        print(f"Chi nhánh {i}: {tong} học viên")