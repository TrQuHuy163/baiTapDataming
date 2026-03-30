import numpy as np
from sklearn.neighbors import KNeighborsClassifier as kc
from sklearn.preprocessing import MinMaxScaler


x = np.array([[7, 7], [7, 4], [3, 4], [1, 4]])
y = np.array(["Ngon", "Do", "Do", "Do"])

knn = kc(n_neighbors=3, metric='euclidean')
knn.fit(x, y)

quaMoi = np.array([[6, 5]])
kqQuaMoi = knn.predict(quaMoi)
print(f"\nBai 01 \nQua moi la : {kqQuaMoi[0]}\n")


# bài Phaan loai ho so tin dung 
x2 = np.array([
    [8, 8, 7], [4, 3, 5], [5, 6, 4], [9, 5, 8], [2, 2, 3]
]) 
y2 = np.array(["Duyet nhanh", "Xet duyet ky", "Xet duyet ky", "Duyet nhanh", "Xet duyet ky"]) 

knn2 = kc(n_neighbors=3, metric='euclidean') 
knn2.fit(x2, y2)

hoSoMoi = np.array([[6, 7, 6]]) 
kqHoSoMoi = knn2.predict(hoSoMoi)
print(f"Bai 02 \nHo so moi thuoc nhom : {kqHoSoMoi[0]}\n")

# bài 03 
x3 = np.array([
    [10, 100], [40, 20], [35, 30], [15, 80]
]) 
y3 = np.array(["Rui ro cao", "Rui ro thap", "Rui ro thap", "Rui ro cao"]) 

scaler = MinMaxScaler()

x3_scaled = scaler.fit_transform(x3)

knn3 = kc(n_neighbors=3, metric='euclidean') 
knn3.fit(x3_scaled, y3)

khachHangMoi = np.array([[38, 90]]) 
khachHangMoi_scaled = scaler.transform(khachHangMoi) 

kqKhachHangMoi = knn3.predict(khachHangMoi_scaled)
print(f"Bai 03 \nKhach hang moi thuoc nhom : {kqKhachHangMoi[0]}\n")
