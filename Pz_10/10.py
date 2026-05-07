girls = {"Анна", "Мария", "Елена", "Ольга", "Ирина", "Наталья", "Светлана", "Виктория"}

group1 = {"Анна", "Мария", "Елена", "Ольга"}
group2 = {"Анна", "Ирина", "Наталья", "Светлана"}
group3 = {"Мария", "Елена", "Ольга", "Виктория"}

all_groups = group1 | group2 | group3

in_all = group1 & group2 & group3

in_some = all_groups - in_all

in_none = girls - all_groups

print("Во всех группах:", in_all)
print("Только в некоторых:", in_some)
print("Ни в одной:", in_none)