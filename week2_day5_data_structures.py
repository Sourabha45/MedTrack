from database.config import get_db_connection
from decimal import Decimal

def _rows(sql,params=()):
    conn=get_db_connection()
    try:
        cursor=conn.cursor()
        cursor.execute(sql,params)
        return cursor.fetchall()
    finally:
        conn.close()

def fetch_medicine_tuples():
    return [(mid,name,float(price),int(stock)) for mid,name,price,stock in _rows('SELECT medicine_id,name,unit_price,stock_quantity FROM medicines ORDER BY medicine_id')]

def cheapest_medicines(n):
    return sorted(fetch_medicine_tuples(),key=lambda x:(x[2],x[0]))[:max(0,n)]

def catalogue_by_category():
    result={}
    for name,category in _rows('SELECT name,category FROM medicines'):
        result.setdefault(category,[]).append(name)
    return {k:sorted(v) for k,v in result.items()}

def price_lookup():
    return {name:float(price) for name,price in _rows('SELECT name,unit_price FROM medicines')}

def with_price_increase(prices,percent):
    return {name:round(price*(1+percent/100),2) for name,price in prices.items()}

def dispensed_medicine_ids():
    return {mid for (mid,) in _rows('SELECT medicine_id FROM prescription_items')}

def never_dispensed_ids():
    return {mid for (mid,) in _rows('SELECT medicine_id FROM medicines')}-dispensed_medicine_ids()

def shared_categories(ids_a,ids_b):
    mapping=dict(_rows('SELECT medicine_id,category FROM medicines'))
    return {mapping[i] for i in ids_a if i in mapping}&{mapping[i] for i in ids_b if i in mapping}

def normalize_code(raw):
    return raw.strip().upper()

def is_valid_code(code):
    return isinstance(code,str) and len(code)==5 and all('A'<=c<='Z' for c in code[:2]) and all('0'<=c<='9' for c in code[2:])

def initials(name):
    return ''.join(word[0].upper() for word in name.split())

def receipt_line(name,quantity,unit_price):
    return f'{name:<20}{quantity:>4} x ${unit_price:>8.2f}'

def build_receipt(prescription_id):
    items=_rows('SELECT m.name,pi.quantity,pi.unit_price FROM prescription_items pi JOIN medicines m ON m.medicine_id=pi.medicine_id WHERE pi.prescription_id=%s ORDER BY pi.prescription_item_id',(prescription_id,))
    lines=[f'Prescription #{prescription_id}']
    total=Decimal('0')
    for name,qty,price in items:
        lines.append(receipt_line(name,qty,price))
        total+=qty*price
    lines.append(f'TOTAL: ${total:.2f}')
    return '\n'.join(lines)
