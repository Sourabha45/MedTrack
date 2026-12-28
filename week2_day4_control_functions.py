from database.config import get_db_connection
REPORTS_GENERATED=0

def _rows(query,params=()):
    conn=get_db_connection()
    try:
        cursor=conn.cursor()
        cursor.execute(query,params)
        return cursor.fetchall()
    finally:
        conn.close()

def classify_demand(units):
    if units<0: raise ValueError('negative units')
    if units>=20: return 'High Demand'
    if units>=10: return 'Medium Demand'
    return 'Low Demand'

def get_units_dispensed(medicine_id):
    return int(_rows('SELECT COALESCE(SUM(quantity),0) FROM prescription_items WHERE medicine_id=%s',(medicine_id,))[0][0])

def stock_status(stock,reorder_level=20):
    if stock==0: return 'Out of Stock'
    else:
        if stock<reorder_level//2: return 'Critical'
        else:
            if stock<reorder_level: return 'Low'
            else: return 'OK'

def demand_report():
    global REPORTS_GENERATED
    report={name:classify_demand(get_units_dispensed(mid)) for mid,name in _rows('SELECT medicine_id,name FROM medicines ORDER BY medicine_id')}
    REPORTS_GENERATED+=1
    return report

def total_inventory_value():
    total=0.0
    for price,stock in _rows('SELECT unit_price,stock_quantity FROM medicines'):
        total+=float(price)*stock
    return round(total,2)

def first_low_stock_medicine(threshold=20):
    for name,stock in _rows('SELECT name,stock_quantity FROM medicines ORDER BY medicine_id'):
        if stock<threshold: return name
    return None

def count_in_stock():
    count=0
    for (stock,) in _rows('SELECT stock_quantity FROM medicines'):
        if stock<=0: continue
        count+=1
    return count

def batches_to_reach(medicine_id,target,batch_size=10):
    if batch_size<=0: raise ValueError('batch_size must be positive')
    rows=_rows('SELECT stock_quantity FROM medicines WHERE medicine_id=%s',(medicine_id,))
    if not rows: raise ValueError('medicine not found')
    stock=rows[0][0]
    batches=0
    while stock<target:
        stock+=batch_size
        batches+=1
    return batches
