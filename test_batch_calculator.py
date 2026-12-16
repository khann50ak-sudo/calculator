import pytest
from calculator import add, subtract, multiply, divide
from batch_calculator import process_calculation

def test_add_integers():
    status, result, error = process_calculation("add","4","6")
    assert status =="Functional"
    assert result ==pytest.approx(10)
    assert error==""

def test_subtraction():
    status, result, error = process_calculation("subtract","10","7.5")
    assert status =="Functional"
    assert result ==pytest.approx(2.5)
    assert error ==""

def test_multiply():
    status, result, error = process_calculation("multiply","6","7")
    assert status =="Functional"
    assert result ==42
    assert error ==""

def test_divide():
    status, result, error = process_calculation("divide","6","4")
    assert status =="Functional"
    assert result ==pytest.approx(2.5)
    assert error ==""

def test_negative_nums():
    status, result, error = process_calculation("multiply","-2","-6")
    assert status =="Functional"
    assert result ==12
    assert error ==""

def test_decimals():
    status, result, error = process_calculation("add","0.5","0.6")
    assert status =="Functional"
    assert result ==pytest.approx(1.1)
    assert error ==""

def test_blankspace():
    status, result, error = process_calculation(" subtract "," 11.5 "," 1 ")
    assert status =="Functional"
    assert result ==pytest.approx(10.5)
    

def test_invalid_operation():
    assert process_calculation("power","2","3")==("ERROR","","UNKNOWN_OPERATION")

def test_invalid_number():
    assert process_calculation("add","abc","1")==("ERROR","","INVALID_NUMBER")
    assert process_calculation("add","1","")==("ERROR","","INVALID_NUMBER")

def test_divide_by_zero():
    assert process_calculation("divide","7","0")==("ERROR","","DIVISION_BY_ZERO")

def test_invalid_operation_before_division_by_zero():
    assert process_calculation("power","abc","0")==("ERROR","","UNKNOWN_OPERATION")

def test_invalid_number_before_division_by_zero():
    assert process_calculation("divide","abc","0")==("ERROR","","INVALID_NUMBER")

def test_original():
    assert add(2,4)==6
    assert subtract(3,5)==-2
    assert multiply(2,2.5)==5
    assert divide(15,3)==5


