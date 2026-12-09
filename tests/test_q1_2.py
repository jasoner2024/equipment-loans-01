from datetime import date

import pytest

from loanbook import loans

def test_returned_on_time():
    loan = loans("001", "001", "Loan_tester", "2026-11-01", "2026-12-01", "2026-12-01")
    assert loan.fee_cents == 0

def test_returned_1_weekday_late():
    loan = loans("001", "001", "Loan_tester", "2026-11-01", "2026-12-01", "2026-12-02")
    assert loan.fee_cents == 50

def test_returned_over_weekend_1_day_late():
    loan = loans("001", "001", "Loan_tester", "2026-11-01", "2026-12-04", "2026-12-07")
    assert loan.fee_cents == 50

def test_returned_after_limit():
    loan = loans("001", "001", "Loan_tester", "2026-01-01", "2026-02-01", "2026-12-01")
    assert loan.fee_cents == 1000