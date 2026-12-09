from datetime import date

import pytest

from loanbook.loans import LoanConflict, LoanError, LoanStore, parse_date, late_fee

def test_returned_on_time():
    loan = LoanStore().borrow("CAM-01", "alice", date(2026, 12, 1), date(2026, 12, 1))
    assert loan.loan_id == "L-1001"
    assert loan.due == date(2026, 12, 8)