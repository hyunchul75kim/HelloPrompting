"""
사칙연산 계산기
덧셈, 뺄셈, 곱셈, 나눗셈을 수행하는 간단한 계산기 프로그램
"""

def add(a, b):
    """덧셈"""
    return a + b

def subtract(a, b):
    """뺄셈"""
    return a - b

def multiply(a, b):
    """곱셈"""
    return a * b

def divide(a, b):
    """나눗셈"""
    if b == 0:
        raise ValueError("0으로 나눌 수 없습니다!")
    return a / b

def calculator():
    """계산기 메인 함수"""
    print("=" * 40)
    print("사칙연산 계산기")
    print("=" * 40)
    print("연산 종류: + (덧셈), - (뺄셈), * (곱셈), / (나눗셈)")
    print("종료하려면 'q'를 입력하세요.")
    print("=" * 40)
    
    while True:
        try:
            # 첫 번째 숫자 입력
            num1_input = input("\n첫 번째 숫자를 입력하세요: ").strip()
            if num1_input.lower() == 'q':
                print("계산기를 종료합니다.")
                break
            
            num1 = float(num1_input)
            
            # 연산자 입력
            operator = input("연산자를 입력하세요 (+, -, *, /): ").strip()
            if operator.lower() == 'q':
                print("계산기를 종료합니다.")
                break
            
            if operator not in ['+', '-', '*', '/']:
                print("잘못된 연산자입니다. +, -, *, / 중 하나를 입력하세요.")
                continue
            
            # 두 번째 숫자 입력
            num2_input = input("두 번째 숫자를 입력하세요: ").strip()
            if num2_input.lower() == 'q':
                print("계산기를 종료합니다.")
                break
            
            num2 = float(num2_input)
            
            # 계산 수행
            if operator == '+':
                result = add(num1, num2)
            elif operator == '-':
                result = subtract(num1, num2)
            elif operator == '*':
                result = multiply(num1, num2)
            elif operator == '/':
                result = divide(num1, num2)
            
            # 결과 출력
            print(f"\n결과: {num1} {operator} {num2} = {result}")
            print("-" * 40)
            
        except ValueError as e:
            if "0으로 나눌 수 없습니다" in str(e):
                print(f"\n오류: {e}")
            else:
                print("\n오류: 올바른 숫자를 입력하세요.")
        except KeyboardInterrupt:
            print("\n\n계산기를 종료합니다.")
            break
        except Exception as e:
            print(f"\n오류가 발생했습니다: {e}")

if __name__ == "__main__":
    calculator()

