import datetime
from database.config import get_db_connection
class Medicine:
    def __init__(self,medicine_id,name,unit_price,stock_quantity):
        self.medicine_id=medicine_id; self.name=name; self.unit_price=float(unit_price); self.__stock=int(stock_quantity)
    @property
    def stock(self): return self.__stock
    def restock(self,units):
        if units<=0: raise ValueError('units must be positive')
        self.__stock+=units
    def is_available(self): return self.__stock>0
    def __str__(self): return f'{self.name} - ${self.unit_price:.2f} ({self.__stock} available)'
class Patient:
    def __init__(self,patient_id,name,reward_points):
        self.patient_id=patient_id; self.name=name; self.reward_points=reward_points
    def discount(self,amount): return 0.0
    def __str__(self): return f'{self.name} ({self.reward_points} points)'
class PremiumPatient(Patient):
    def __init__(self,patient_id,name,reward_points,member_since):
        super().__init__(patient_id,name,reward_points); self.member_since=member_since
    def discount(self,amount): return round(amount*0.10,2)
def total_discount(patients,amount): return round(sum(p.discount(amount) for p in patients),2)
class PharmacyManager:
    def __init__(self):
        self.medicines=[]; self.patients=[]
        conn=get_db_connection()
        try:
            cursor=conn.cursor()
            cursor.execute('SELECT medicine_id,name,unit_price,stock_quantity FROM medicines ORDER BY medicine_id')
            self.medicines=[Medicine(*r) for r in cursor.fetchall()]
            cursor.execute('SELECT patient_id,name,reward_points,registered_date FROM patients ORDER BY patient_id')
            for pid,name,points,registered in cursor.fetchall():
                if points>=200:
                    if isinstance(registered,datetime.datetime): registered=registered.date()
                    self.patients.append(PremiumPatient(pid,name,points,registered))
                else: self.patients.append(Patient(pid,name,points))
            cursor.close()
        finally: conn.close()
    def get_available_medicines(self): return [m for m in self.medicines if m.is_available()]
    def get_top_patients(self,limit): return sorted(self.patients,key=lambda p:(-p.reward_points,p.patient_id))[:max(0,limit)]
    def display_summary(self):
        print('Pharmacy Summary')
        print(f'Total Medicines: {len(self.medicines)}')
        print(f'Total Patients: {len(self.patients)}')
        print(f'Available Medicines: {len(self.get_available_medicines())}')
