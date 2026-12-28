import os
import pandas as pd
from python.week3_day2_data_intro import medicines_frame

def export_medicines(csv_path,json_path,excel_path):
    df=medicines_frame()
    df.to_csv(csv_path,index=False)
    df.to_json(json_path,orient='records')
    df.to_excel(excel_path,sheet_name='medicines',index=False)
    return len(df)

def load_data(path):
    ext=os.path.splitext(path)[1].lower()
    if ext=='.csv': return pd.read_csv(path)
    if ext=='.json': return pd.read_json(path,orient='records')
    if ext=='.xlsx': return pd.read_excel(path)
    raise ValueError('Unsupported extension')

def clean_inventory(df):
    result=df.copy(deep=True)
    result['name']=result['name'].str.strip()
    result=result[result['name'].notna() & (result['name']!='')].copy()
    result=result.dropna(subset=['unit_price']).copy()
    result['category']=result['category'].fillna('Unknown')
    result['stock_quantity']=result['stock_quantity'].fillna(0).astype('int64')
    result=result.drop_duplicates(subset=['drug_code'],keep='first')
    return result.reset_index(drop=True)

def filter_low_stock(df,threshold=20):
    return df[df['stock_quantity']<threshold].copy().sort_values(['stock_quantity','name']).reset_index(drop=True)

def category_summary(df):
    result=df.groupby('category',as_index=False).agg(medicine_count=('category','size'),total_stock=('stock_quantity','sum'),avg_price=('unit_price','mean'))
    result['avg_price']=result['avg_price'].round(2)
    return result.sort_values('category').reset_index(drop=True)[['category','medicine_count','total_stock','avg_price']]

def save_clean_report(df,path):
    try:
        result=clean_inventory(df)
        ext=os.path.splitext(path)[1].lower()
        if ext=='.csv': result.to_csv(path,index=False)
        elif ext=='.json': result.to_json(path,orient='records')
        elif ext=='.xlsx': result.to_excel(path,sheet_name='report',index=False)
        else: return False
        return True
    except Exception: return False
