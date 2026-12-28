from database.config import get_db_connection
PHARMACY_NAME='MedTrack Pharmacy'
TAX_RATE=0.18
REORDER_LEVEL=20
IN_STOCK_FLAG=1
PREMIUM_FLAG=2
conn=get_db_connection()
try:
    cursor=conn.cursor()
    cursor.execute('SELECT name,unit_price,stock_quantity FROM medicines WHERE medicine_id=%s',(1,))
    row=cursor.fetchone()
    cursor.close()
finally:
    conn.close()
medicine_name=str(row[0])
unit_price=float(row[1])
stock_quantity=int(row[2])
stock_text=str(stock_quantity)
stock_value=round(unit_price*stock_quantity,2)
price_with_tax=round(unit_price*(1+TAX_RATE),2)
packs_of_10=stock_quantity//10
loose_units=stock_quantity%10
needs_reorder=stock_quantity<REORDER_LEVEL
is_premium=unit_price>50 and stock_quantity>0
status_flags=(IN_STOCK_FLAG if stock_quantity>0 else 0)|(PREMIUM_FLAG if unit_price>50 else 0)
precedence_result=round(unit_price+stock_quantity*2**2,2)
print('Pharmacy:',PHARMACY_NAME)
print('Medicine:',medicine_name)
