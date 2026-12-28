import numpy as np
import pandas as pd
from database.config import get_db_connection
COLUMNS=['medicine_id','name','category','unit_price','stock_quantity']
def _rows():
    conn=get_db_connection()
    try:
        cursor=conn.cursor()
        cursor.execute('SELECT medicine_id,name,category,unit_price,stock_quantity FROM medicines ORDER BY medicine_id')
        return cursor.fetchall()
    finally: conn.close()
def prices_array(): return np.array([float(r[3]) for r in _rows()],dtype=np.float64)
def price_statistics():
    p=prices_array()
    return {'mean':round(float(p.mean()),2),'min':round(float(p.min()),2),'max':round(float(p.max()),2),'std':round(float(p.std()),2)}
def apply_tax(rate): return np.round(prices_array()*(1+rate),2)
def stock_series():
    rows=_rows()
    return pd.Series([int(r[4]) for r in rows],index=[r[1] for r in rows],name='stock_quantity',dtype='int64')
def medicines_frame():
    rows=[(int(r[0]),r[1],r[2],float(r[3]),int(r[4])) for r in _rows()]
    frame=pd.DataFrame(rows,columns=COLUMNS)
    frame['unit_price']=frame['unit_price'].astype('float64')
    return frame
