import fraction as f

def main():
    Fraction = f.Fraction

    # Example usage
    frac1 = Fraction(1, 2)
    print(frac1) # output: 1/2

    frac2 = Fraction(3, 4)
    print(frac2) # output: 3/4
    print('-' *20)

    frac3 = frac1 + frac2
    print(f'{frac1} + {frac2}:', frac3) # output: 10/8
    print('-' *20)

    frac4 = frac1 - frac2
    print(f'{frac1} - {frac2}:', frac4) # output: -2/8
    print('-' *20)

    frac5 = frac1 == frac2
    print(f'{frac1} == {frac2}:', frac5) # output: False
    print('-' *20)

    frac6 = frac1 != frac2
    print(f'{frac1} != {frac2}:', frac6) # output: True
    print('-' *20)

    frac7 = frac1 < frac2
    print(f'{frac1} < {frac2}:', frac7) # output: True
    print('-' *20)

    frac8 = frac1 <= frac2
    print(f'{frac1} <= {frac2}:', frac8) # output: True
    print('-' *20)

    frac9 = frac1 > frac2
    print(f'{frac1} > {frac2}:', frac9) # output: False
    print('-' *20)

    frac10 = frac1 >= frac2
    print(f'{frac1} >= {frac2}:', frac10) # output: False
    print('-' *20)

    frac11 = float(frac1)
    print(f'{frac1} as float:', frac11) # output: 0.5
    print('-' *20)

if __name__ == "__main__":
    main()