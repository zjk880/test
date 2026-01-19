#!/usr/bin/env python3
"""
计算1到10的和
"""

def sum_one_to_ten():
    """计算1到10的和"""
    total = 0
    for i in range(1, 11):
        total += i
    return total

def sum_one_to_ten_formula():
    """使用数学公式计算1到10的和: n*(n+1)/2"""
    n = 10
    return n * (n + 1) // 2

if __name__ == "__main__":
    result1 = sum_one_to_ten()
    result2 = sum_one_to_ten_formula()
    
    print(f"使用循环计算1到10的和: {result1}")
    print(f"使用公式计算1到10的和: {result2}")
    
    # 验证两种方法结果一致
    assert result1 == result2
    print("两种方法的结果一致，验证通过！")