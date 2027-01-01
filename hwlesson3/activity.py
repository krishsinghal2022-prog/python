name = input("Whats your member name ")
club = input("Whats your club name ")

member_number = 8
points = 9.5
is_active = True

print("member_number: ",member_number ,type(member_number))
print("points: ",points ,type(points))
print("is_active: ",is_active ,type(is_active))

first_half = name[0:4]
second_half = club[-1]
third_half = str(member_number)

badge_code = first_half + second_half + third_half
print(badge_code)

print("====== CLUB BADGE =====")

first_line = "Member: " + name
second_line = "club: " + club
third_line = "code: " + badge_code
fourth_line = "points: " + str(points) + "| Active: " + str(is_active)

print(first_line)
print(second_line)
print(third_line)
print(fourth_line)

final_badge = first_line + "\n" + second_line + "\n" + third_line + "\n" +  fourth_line
print(final_badge)