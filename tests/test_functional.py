from src.manager import Manager
from src.models import Parameters

def test_data_integrity_total_due():

    manager = Manager(Parameters())
    apartment_key = "apart-polanka"
    year = 2025
    month = 1

    apartment_settlement = manager.get_settlement(apartment_key, year, month)
    assert apartment_settlement is not None

    tenant_settlements = manager.create_tenants_settlements(apartment_settlement)
    sum_tenants_due = sum(ts.total_due_pln for ts in tenant_settlements)

    assert round(sum_tenants_due, 2) == round(apartment_settlement.total_due_pln, 2)

def test_get_debtors():
    manager = Manager(Parameters())
    debtors = manager.get_debtors("apart-polanka", 2025, 1)
    
    assert isinstance(debtors, list)
    assert len(debtors) == 0

def test_get_tax():
    manager = Manager(Parameters())
    tax = manager.get_tax(2025, 1, 0.085)
    
    assert tax == 638