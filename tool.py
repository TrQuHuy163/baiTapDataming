import pandas as pd 
import numpy as np
def doc_file_csv(file):
    df = pd.read_csv(file)
    print("Kích thước dữ liệu:", df.shape)
    print("Tên các cột:", list(df.columns))
    return df

def xu_ly_chuoi_rong(df):
  
    for cot in df.select_dtypes(include='object').columns:
        df[cot] = df[cot].replace(r'^\s*$', None, regex=True)
    return df

def sua_kieu_du_lieu(df):
   
    for cot in df.columns:
        df[cot] = pd.to_numeric(df[cot], errors='ignore')
    return df

def xu_ly_du_lieu_thieu(df):
    #if "SDT" in df.columns:
     #   df.dropna(subset=["SDT"], inplace=True)
    for cot in df.columns:
        if df[cot].dtype in ['int64', 'float64']:
            df[cot].replace(0, np.nan, inplace=True)

            df[cot].fillna(df[cot].mean(), inplace=True)
        else:
            df[cot].fillna(df[cot].mode()[0], inplace=True)
    return df

def chuan_hoa_du_lieu_chu(df):
    
    for cot in df.select_dtypes(include='object').columns:
        df[cot] = df[cot].str.strip().str.lower()
    return df

def xu_ly_ngoai_lai(df):
   
    for cot in df.select_dtypes(include='number').columns:
        Q1 = df[cot].quantile(0.25)
        Q3 = df[cot].quantile(0.75)
        IQR = Q3 - Q1

        can_duoi = Q1 - 1.5 * IQR
        can_tren = Q3 + 1.5 * IQR

        df[cot] = df[cot].clip(can_duoi, can_tren)
    return df

def xoa_du_lieu_trung(df):
    
    df.drop_duplicates(inplace=True)
    return df

def xuat_file_csv(df, file_KQ):
   
    df.to_csv(file_KQ, index=False)
    print("Đã lưu file:", file_KQ)


def main ():
    
    file = doc_file_csv("customer_data.csv")
    print ( file )
    xu_ly_chuoi_rong(file)
    xu_ly_du_lieu_thieu(file)
    sua_kieu_du_lieu ( file )
    xu_ly_du_lieu_thieu(file)
    chuan_hoa_du_lieu_chu ( file )
    xu_ly_ngoai_lai ( file )
    xoa_du_lieu_trung ( file )
    file["Tuoi"] = file["Tuoi"].round().astype ( "int64")
    file["SDT"] = file["SDT"].round().astype ( "int64")
    fileKq = "customerLamSach.csv"
    xuat_file_csv ( file ,fileKq)
    

if __name__ == "__main__":
    main()