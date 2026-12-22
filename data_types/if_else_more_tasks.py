# Завдання 2
# Напиши три функції. Третя лише викликає перші дві і збирає результат у словник.
#
# validate_username(username)
# Перевір, чи ім’я підходить для анкети. Поверни лише True або False.
#
# Якщо username не є рядком (isinstance(username, str) дає False) — поверни False.
# Прибери пробіли по краях: username.strip().
# Якщо після цього рядок порожній — поверни False.
# Перший символ має бути літерою (username[0].isalpha()).
# Увесь рядок має складатися лише з літер і цифр (username.isalnum()).
# Обидві перевірки пройшли — поверни True. Інакше — False.
#
# extract_skills(raw_skills)
# Зроби зі вхідних даних список навичок.
#
# Якщо raw_skills — рядок, розбий його через кому (.split(",")) і в кожного шматка прибери пробіли (.strip()).
# Поверни цей новий список.
# Якщо raw_skills — список, поверни його копію (.copy()). Копія має інший id(), ніж оригінал.
# В усіх інших випадках поверни [].
#
# extract_skills("python, git, sql")    ->   ["python", "git", "sql"]
#
#
# build_profile(username, raw_skills)
# Виклич validate_username(username).
# Якщо вона повернула False, поверни словник помилки. Тип бери з того значення, яке прийшло:
# {"status": "error", "type": type(username).__name__}
#
# Якщо ім’я правильне, виклич extract_skills(raw_skills) і поверни:
#
# {
#     "username": username,
#     "skills": skills,
#     "skills_count": len(skills),
# }
#
#
# Завдання 3. Зміна колекції на місці
# Напиши дві функції. Перша або змінює колекцію, або відмовляється це робити. Друга по id() каже,
# чи це той самий об’єкт у пам’яті.
#
# append_if_mutable(container, item)
# Подивись на тип container і зроби одне з цього. У кінці завжди поверни container.
#
# Список — додай елемент: container.append(item).
# Множина — додай елемент: container.add(item).
# Словник — додай пару, тільки якщо item є кортежем рівно з двох елементів (isinstance(item, tuple) і
# len(item) == 2). Тоді виклич container.update([item]). Якщо item інший — словник не чіпай.
# Кортеж або рядок — нічого не змінюй. Виведи: Неможливо змінити на місці.
# Будь-який інший тип — нічого не змінюй і нічого не виводь.
#
#
# append_if_mutable(["python"], "git")
# список стає ["python", "git"]
# append_if_mutable({"python"}, "git")
# множина стає {"python", "git"}
# append_if_mutable({}, ("city", "Kyiv"))
# словник стає {"city": "Kyiv"}
# append_if_mutable({}, "city")
# словник лишається {}
# append_if_mutable(("python",), "git")
# кортеж той самий, на екран виходить повідомлення
# append_if_mutable("py", "git")
# рядок той самий, на екран виходить повідомлення
#
# check_mutation(before_id, container)
# Порівняй збережений id з поточним id(container).
#
# id збігається — поверни "Об'єкт змінено на місці (in-place)".
# id інший — поверни "Створено новий об'єкт / змін не відбулося".
#
#
# Як перевірити список:
#
# skills = ["python"]
# before = id(skills)
# append_if_mutable(skills, "git")
# print(check_mutation(before, skills))
# # Об'єкт змінено на місці (in-place)