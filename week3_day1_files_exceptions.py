import math
import os
import datetime
import json
import mysql.connector
from database.config import get_db_connection

def safe_connect():
    try: return get_db_connection()
    except Exception: return None

def run_query(query,params=None):
    conn=None; cursor=None
    try:
        conn=get_db_connection(); cursor=conn.cursor(dictionary=True)
        cursor.execute(query,params or ())
        if cursor.with_rows: return cursor.fetchall()
        conn.commit(); return True
    except Exception:
        if conn is not None:
            try: conn.rollback()
            except Exception: pass
        return None
    finally:
        if cursor is not None:
            try: cursor.close()
            except Exception: pass
        if conn is not None:
            try: conn.close()
            except Exception: pass

def write_stock_report(filepath):
    try:
        rows=run_query('SELECT name,stock_quantity FROM medicines ORDER BY medicine_id')
        if rows is None: return False
        with open(filepath,'w',encoding='utf-8') as f:
            f.write('name,stock_quantity\n')
            for row in rows: f.write(f"{row['name']},{row['stock_quantity']}\n")
        return True
    except Exception: return False

def append_log(filepath,message):
    try:
        stamp=datetime.datetime.now().isoformat(timespec='seconds')
        with open(filepath,'a',encoding='utf-8') as f: f.write(f'{stamp} | {message}\n')
        return len(read_log(filepath))
    except Exception: return 0

def read_log(filepath):
    try:
        with open(filepath,encoding='utf-8') as f: return f.read().splitlines()
    except Exception: return []

def dispense(patient_id,medicine_id,quantity_text):
    try: qty=int(quantity_text)
    except (ValueError,TypeError): return 'INVALID_QUANTITY'
    if qty<=0: return 'INVALID_QUANTITY'
    conn=None; cursor=None
    try:
        conn=get_db_connection(); conn.autocommit=False; cursor=conn.cursor()
        cursor.execute('SELECT unit_price,stock_quantity FROM medicines WHERE medicine_id=%s FOR UPDATE',(medicine_id,))
        row=cursor.fetchone()
        if row is None:
            conn.rollback(); return 'NOT_FOUND'
        price,stock=row
        if stock<qty:
            conn.rollback(); return 'INSUFFICIENT_STOCK'
        cursor.execute("INSERT INTO prescriptions (patient_id,total_amount,status,payment_status) VALUES (%s,%s,'Pending','Unpaid')",(patient_id,qty*price))
        rx=cursor.lastrowid
        cursor.execute('INSERT INTO prescription_items (prescription_id,medicine_id,quantity,unit_price) VALUES (%s,%s,%s,%s)',(rx,medicine_id,qty,price))
        cursor.execute('UPDATE medicines SET stock_quantity=stock_quantity-%s WHERE medicine_id=%s',(qty,medicine_id))
        conn.commit(); return 'OK'
    except Exception:
        if conn is not None:
            try: conn.rollback()
            except Exception: pass
        return 'DB_ERROR'
    finally:
        if cursor is not None:
            try: cursor.close()
            except Exception: pass
        if conn is not None:
            try: conn.close()
            except Exception: pass

def save_inventory_json(filepath):
    try:
        rows=run_query('SELECT name,unit_price,stock_quantity FROM medicines ORDER BY medicine_id')
        if rows is None: return False
        medicines=[{'name':r['name'],'unit_price':float(r['unit_price']),'stock_quantity':int(r['stock_quantity'])} for r in rows]
        data={'report_date':datetime.date.today().isoformat(),'total_medicines':len(medicines),'medicines':medicines}
        with open(filepath,'w',encoding='utf-8') as f: json.dump(data,f,indent=2)
        return True
    except Exception: return False

def file_info(filepath):
    try:
        if not os.path.exists(filepath): return {'exists':False,'size_bytes':0,'modified':None}
        return {'exists':True,'size_bytes':os.path.getsize(filepath),'modified':datetime.date.fromtimestamp(os.path.getmtime(filepath)).isoformat()}
    except Exception: return {'exists':False,'size_bytes':0,'modified':None}

def packs_needed(units,pack_size):
    return int(math.ceil(units/pack_size))
