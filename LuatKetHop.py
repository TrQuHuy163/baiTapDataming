mang = []
def luatKetHop ( tongGiaoDich , a , b):
    dem_a = 0 
    dem_b = 0 
    dem_ab = 0
    for i in mang :
        if a.issubset(i):
            dem_a += 1
        if b.issubset(i):
            dem_b += 1
        if a.union(b).issubset(i):
            dem_ab += 1
    #do sp 
    sp = dem_ab / tongGiaoDich
    #cf 
    cf = dem_ab / dem_a
    #lift 
    lift = cf / (dem_b / tongGiaoDich)
    return sp , cf , lift



def main () :
    tongGiaoDich = int ( input ( "\nNhap so luong giao dich "))

    for i in range(tongGiaoDich):
        temp = input(f"Nhap san pham trong giao dich {i+1} : ")
        mang.append(set(x.strip() for x in temp.split(",")))
    
    print ( "\nNhap luat can tinh A -> B ")
    a = input ( "\nNhap ve A ")
    b = input ( "\nNhap ve B ")
    a = set(x.strip() for x in a.split(","))
    b = set(x.strip() for x in b.split(","))

    sp , cf , lift = luatKetHop ( tongGiaoDich , a , b )

    print ( f"support {a}->{b} : {sp * 100} % \nconfidence {a}->{b} : {cf * 100} %\nLift {a}->{b} : {lift}" )
if __name__ == "__main__":
    main()