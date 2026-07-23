import pandas as pd
import numpy as np
import re
import os

# Danh sách 12 Quận
VALID_DISTRICTS = [
    'Ba Đình', 'Hoàn Kiếm', 'Tây Hồ', 'Long Biên', 'Cầu Giấy', 'Đống Đa',
    'Hai Bà Trưng', 'Hoàng Mai', 'Thanh Xuân', 'Hà Đông', 'Bắc Từ Liêm', 'Nam Từ Liêm'
]

# Tọa độ tâm các quận
DISTRICT_COORDS = {
    'Ba Đình': [21.0341, 105.8153], 'Hoàn Kiếm': [21.0285, 105.8542],
    'Tây Hồ': [21.0633, 105.8172], 'Long Biên': [21.0381, 105.9038],
    'Cầu Giấy': [21.0336, 105.7958], 'Đống Đa': [21.0125, 105.8272],
    'Hai Bà Trưng': [21.0093, 105.8550], 'Hoàng Mai': [20.9708, 105.8576],
    'Thanh Xuân': [20.9937, 105.8080], 'Hà Đông': [20.9575, 105.7663],
    'Bắc Từ Liêm': [21.0664, 105.7690], 'Nam Từ Liêm': [21.0127, 105.7608]
}

def clean_money(x):
    if not isinstance(x, str): return np.nan
    if '-' in x or '–' in x: 
        clean_range = x.replace('–', '-').replace(',', '.')
        nums = re.findall(r'\d+(?:\.\d+)?', clean_range)
        if len(nums) >= 2: return (float(nums[0]) + float(nums[1])) / 2
    clean = re.sub(r'[^\d.]', '', str(x).replace(',', '.'))
    if not clean: return np.nan
    return float(clean)

def get_area_from_header(col_name):
    return clean_money(col_name)

def find_column(columns, keywords):
    for col in columns:
        for kw in keywords:
            if kw.lower() in str(col).lower():
                return col
    return None

# LƯU DỮ LIỆU NHẬP TỪ WEB
def save_new_data(record):
    file_csv = 'user_input.csv'
    df_new = pd.DataFrame([record])
    
    if not os.path.exists(file_csv):
        df_new.to_csv(file_csv, index=False)
    else:
        df_new.to_csv(file_csv, mode='a', header=False, index=False)

def load_and_clean_data(file_path='housing_prices.xlsx'):
    df_final = pd.DataFrame()
    
    # 1. NHÀ PHỐ, NHÀ ỐNG
    try:
        df_np = pd.read_excel(file_path, sheet_name='Nhà phố, nhà ống', header=None, skiprows=3, 
                              engine='openpyxl')
        rows_np = []
        last_quan, last_phuong = None, None
        
        for _, row in df_np.iterrows():
            if pd.notna(row.iloc[2]): last_quan = str(row.iloc[2]).replace('Quận', '').strip()
            if pd.notna(row.iloc[3]): last_phuong = str(row.iloc[3])
            
            area = clean_money(str(row.iloc[1]))
            vals = [clean_money(str(v)) for v in row.iloc[4:10] if pd.notna(v)]
            price_vnd = max(vals) if vals else np.nan
            
            if pd.notna(area) and pd.notna(price_vnd) and last_quan in VALID_DISTRICTS:
                rows_np.append({
                    'Loại nhà': 'Nhà phố',
                    'Quận': last_quan,
                    'Phường': last_phuong,
                    'Tên dự án': 'Nhà dân',
                    'Diện tích (m2)': area,
                    'Giá (Tỷ)': price_vnd / 1e9,
                })
        df_final = pd.concat([df_final, pd.DataFrame(rows_np)], ignore_index=True)
    except Exception as e:
        print(f"Lỗi Nhà phố: {e}")

    # 2. CHUNG CƯ
    try:
        df_cc = pd.read_excel(file_path, sheet_name='Chung Cư', engine='openpyxl')
        df_cc.columns = df_cc.columns.str.strip()
        rows_cc = []
        
        col_quan = find_column(df_cc.columns, ['Quận'])
        col_phuong = find_column(df_cc.columns, ['Phường'])
        col_duan = find_column(df_cc.columns, ['Dự án', 'Tên'])
        area_cols = [c for c in df_cc.columns if 'm²' in str(c) or 'm2' in str(c)]
        
        if col_quan and col_phuong:
            for _, row in df_cc.iterrows():
                quan = str(row[col_quan]).replace('Quận', '').strip()
                if quan not in VALID_DISTRICTS: continue
                
                ten_du_an = row[col_duan] if col_duan and pd.notna(row[col_duan]) else 'Chưa rõ'
                
                for col in area_cols:
                    price_val = str(row[col])
                    if pd.isna(price_val) or 'N/A' in price_val: continue
                    
                    area = get_area_from_header(col)
                    price = clean_money(price_val)
                    
                    if pd.notna(area) and pd.notna(price):
                        rows_cc.append({
                            'Loại nhà': 'Chung cư',
                            'Quận': quan,
                            'Phường': row[col_phuong],
                            'Tên dự án': ten_du_an,
                            'Diện tích (m2)': area,
                            'Giá (Tỷ)': price,
                        })
        df_final = pd.concat([df_final, pd.DataFrame(rows_cc)], ignore_index=True)
    except Exception as e:
        print(f"Lỗi Chung cư: {e}")

    # 3. BIỆT THỰ
    try:
        df_bt = pd.read_excel(file_path, sheet_name='Biệt thự liền kề', engine='openpyxl')
        df_bt.columns = df_bt.columns.str.strip()
        rows_bt = []
        col_quan = find_column(df_bt.columns, ['Quận'])
        col_phuong = find_column(df_bt.columns, ['Phường', 'Khu vực'])
        col_duan = find_column(df_bt.columns, ['Dự án', 'Tên'])
        col_gia = find_column(df_bt.columns, ['Giá', 'Tham Khảo'])
        if col_quan and col_gia:
            for _, row in df_bt.iterrows():
                quan = str(row[col_quan]).replace('Quận', '').strip()
                if quan not in VALID_DISTRICTS: continue
                phuong_val = row[col_phuong] if col_phuong else 'Chưa rõ'
                ten_du_an = row[col_duan] if col_duan and pd.notna(row[col_duan]) else 'Chưa rõ'
                price = clean_money(str(row[col_gia])) 
                if pd.notna(price):
                    rows_bt.append({
                        'Loại nhà': 'Biệt thự',
                        'Quận': quan,
                        'Phường': phuong_val,
                        'Tên dự án': ten_du_an,
                        'Diện tích (m2)': np.nan,
                        'Giá (Tỷ)': price,
                    })
        df_final = pd.concat([df_final, pd.DataFrame(rows_bt)], ignore_index=True)
    except Exception as e:
        print(f"Lỗi Biệt thự: {e}")

    #4. ĐỌC DỮ LIỆU TỪ FILE CSV (DỮ LIỆU NGƯỜI DÙNG NHẬP THÊM)
    if os.path.exists('user_input.csv'):
        try:
            df_user = pd.read_csv('user_input.csv')
            df_final = pd.concat([df_final, df_user], ignore_index=True)
            print(f"Đã nạp thêm {len(df_user)} dòng từ user_input.csv")
        except Exception as e:
            print(f"Lỗi đọc file user_input.csv: {e}")

    if df_final.empty: return None, "Không đọc được dữ liệu nào!"
    
    # Tính tọa độ cho cả dữ liệu Excel và dữ liệu mới nhập
    df_final['lat'] = df_final['Quận'].map(lambda x: DISTRICT_COORDS.get(x, [0,0])[0])
    df_final['lon'] = df_final['Quận'].map(lambda x: DISTRICT_COORDS.get(x, [0,0])[1])
    # Thêm độ lệch ngẫu nhiên để các điểm không đè lên nhau
    df_final['lat'] += np.random.normal(0, 0.004, len(df_final))
    df_final['lon'] += np.random.normal(0, 0.004, len(df_final))
    
    return df_final, "OK"