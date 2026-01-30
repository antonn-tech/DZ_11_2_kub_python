# ДЗ 11.2. Заповнення списку кубами чисел
def generate_cube_numbers(end):
    num = 2
    while True:
        cube = num ** 3
        if cube > end:
            return
        yield cube
        num += 1
from inspect import isgenerator

gen = generate_cube_numbers(1)
assert isgenerator(gen) == True, 'Test0'
assert list(generate_cube_numbers(10)) == [8], '8 в кубі менше 10'
assert list(generate_cube_numbers(100)) == [8, 27, 64], '5 в кубі це 125, а воно вже більше 100'
assert list(generate_cube_numbers(1000)) == [8, 27, 64, 125, 216, 343, 512, 729, 1000], '10 в кубі це рівно 1000'

print('Ok')