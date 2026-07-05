print('=' * 60)
print('Welcome To The Mathematical Calculator'.center(60))
print('=' * 60)
value_1=int(input('Enter the first value: '))
print('''pick from any of these operations;
1. Addition(+).
2. Subtraction(-).
3. Division(/).
4. Floor Division(//).
5. Multiplication(*).
6. Caret(^).
7. percentage(%).
8. Clear(c).
9. Off(o). ''')
operation= input('Enter the Operation(1-8): ')
match operation:
    case '1' |'+':
        value_2=int(input(f'Enter the value to be added to {value_1}: '))
        sum= value_1 + value_2
        print(f'The sum of {value_1} and {value_2} is: {sum}')
    case '2' |'-':
        value_2=int(input(f'Enter the value to be subtracted from {value_1}: '))
        sub= value_1 - value_2
        print(f'The subtraction of {value_2} from {value_1} is: {sub}')
    case '3' |'/':
        value_2=int(input(f'Enter the value to divide {value_1}: '))
        div=float(value_1 / value_2)
        print(f'The Division of {value_1} and {value_2} is: {div}')
    case '4' |'//':
        value_2=int(input(f'Enter the value to floor divide {value_1}: '))
        f_div=float(value_1 // value_2)
        print(f'The floor Division of {value_1} and {value_2} is: {f_div}')
    case '5' |'*':
        value_2=int(input(f'Enter the value to multiply {value_1}: '))
        mul =value_1 * value_2
        print(f'The multiplication of {value_1} and {value_2} is: {mul}')
    case '6' |'^':
        value_2=int(input(f'Enter the power of {value_1}^: '))
        caret =value_1 ** value_2
        print(f'The value of {value_1} raised to power {value_2} is: {caret}')
    case '7' |'%':
        value_2=int(input(f'Enter the percentage of the value {value_1}: '))
        percentage=float((value_2 / 100) * value_1)
        print(f'The percentage of {value_2} for {value_1} is: {percentage}')
    case '8'|'c':
        print(f'You have successfully cleared the first value({value_1})')
    case '9'|'o':
        print('Calculator of turning off... ')
        print('=' * 30)
        exit()
    case _:
        print(f'Invalid input!')
        print('***     Try Again     ***')