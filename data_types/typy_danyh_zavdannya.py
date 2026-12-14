# ---------------------------------------------------------------------------
# Базові
# ---------------------------------------------------------------------------

# 1. Тип і наслідування
# Для кожного значення зі списку values виведи type(x) і результат isinstance
# щодо кожного типу з type_checks.
values = [1, True, 1.0, None, "1", b"1"]
type_checks = (int, float, bool, str)

for value in values:
    print(type(value))
    for type_of in type_checks:
        print(isinstance(value, type_of))




print('2')
# 2. Правдивість
# Не запускаючи код, познач кожне значення як truthy або falsy.
# Потім перевір через bool(...) і виправ свої помилки.
truth_samples = [
    0,
    0.0,
    -1,
    "0",
    "False",
    None,
    [],
    [0],
    (),
    (0,),
    {},
    set(),
    range(0),
    range(1),
]

truth_samples = [
    0,#Falsy
    0.0,#Falsy
    -1,#Truthy
    "0",#Truthy
    "False",#Truthy
    None,#Falsy
    [],#Falsy
    [0],#Truthy
    (),#Falsy
    (0,),#Truthy
    {},#Falsy
    set(),#Falsy
    range(0),#Falsy
    range(1),#Truthy
]


for val in truth_samples:
    print(bool(val))






# 3. None і відсутній ключ
# Напиши вирази, які окремо відповідають на три питання:
# ключа missing_key немає;
# ключ none_key є і значення None;
# ключ empty_key є і значення «порожнє», але не None.
payload = {"a": None, "b": 0}
missing_key = "c"
none_key = "a"
empty_key = "b"


print(missing_key not in payload)
print(none_key in payload and payload[none_key] is None)
print(empty_key in payload and payload[empty_key] is not None)


# 4. Один елемент і розпакування
# Запиши кортеж з одного числа one_number, кортеж з одного списку one_list
# і розпакування a, *rest, b = unpack_source.
# Поруч покажи вираз, який виглядає як кортеж з одного елемента, але ним не є.
one_number = 1
one_list = [1, 2]
unpack_source = [1, 2, 3, 4]

tupl_one_number= (one_number,)
print(tupl_one_number)
tupl_one_list = tuple(one_list)
print(tupl_one_list)
a, *rest, b = unpack_source
new_tupl =rest
print(new_tupl)


# ---------------------------------------------------------------------------
# Середні
# ---------------------------------------------------------------------------

# 5. Спільний список
# Передбач вивід, потім додай 1 у repeated[0] і у separate[0].
# Поясни, який об'єкт тут один, а які різні.
repeated = [[]] * 3
separate = [[] for _ in range(3)]

''''Перший вираз з множення створить один список в памяті'''
''''Другий вираз  створить 3 окремі списки в памяті'''

repeated[0].append(1)
print(repeated)

separate[0].append(1)
print(separate)


# 6. Поверхнева копія
# Зроби копію config через dict.copy(), зміни вкладене поле port у копії
# і переконайся, що оригінал теж змінився. Потім виправ це через deepcopy.
# На flat_config покажи випадок, де глибока копія зайва.
config = {"db": {"host": "localhost", "port": 5432}}
flat_config = {"host": "localhost", "port": 5432}


copy_config_1= dict.copy(config)
copy_config_1['db']['port']=5555
print(copy_config_1)
print(config)


import copy
copy_config_2=copy.deepcopy(config)
copy_config_2['db']['port']=6666
print(copy_config_2)
print(config)



# 7. Ключі словника
# Спробуй кожен елемент key_candidates використати як ключ словника.
# Для кожного запиши: підходить чи ні і чому.
key_candidates = [
    1, # Yes
    "a",# Yes
    (1, 2),# Yes
    [1],#No unhashable type
    (1, [2]),#No unhashable type
    frozenset([1]),#No unhashable type
    {1},# Yes unhashable type
    ]

new_dict={}
for value in key_candidates:
    new_dict[value]=1

print(new_dict)




