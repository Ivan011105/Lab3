# TODO Напишите функцию find_common_participants
def find_common_participants(group1, group2, delimiter=','):
    participants_group1 = set(group1.split(delimiter))
    participants_group2 = set(group2.split(delimiter))
    common_participants = participants_group1.intersection(participants_group2)
    return sorted(common_participants)
participants_first_group = "Иванов|Петров|Сидоров"
participants_second_group = "Петров|Сидоров|Смирнов"
# Проверка работы функции с разделителем '|'
common_participants = find_common_participants(participants_first_group, participants_second_group, delimiter='|')
print("Общие участники:", common_participants)
participants_first_group_comma = "Иванов,Петров,Сидоров"
participants_second_group_comma = "Петров,Сидоров,Смирнов"
common_participants_comma = find_common_participants(participants_first_group_comma, participants_second_group_comma)
print("Общие участники (запятая):", common_participants_comma)

