name = input("Whats you real name agent?")
gadget = input("Whats your favrioute gadget agent?")
print("agents name: ",name,type(name))
print("agents favrioute gadget: ",gadget,type(gadget)) 

agent_number = 7
speed_rating = 8.5
mission_count = 3
height = 6
active_status = True

print("agent number: ",agent_number ,type(agent_number))
print("speed_rating: ",speed_rating ,type(speed_rating))
print("mission count: ",mission_count ,type(mission_count))
print("height: ",height,"ft ",type(height))
print("active_status: ",active_status ,type(active_status))

print("agent number: ",str(agent_number),type(agent_number))
print("agent_rating: ",str(speed_rating),type(speed_rating))
print("mission_count: ",str(mission_count),type(mission_count))
print("height: ",str(height),"ft ",type(height))
print("active_status: ",str(active_status),type(active_status))

first_half = name[0:3]
second_half = name[-1:]
codename = first_half + second_half

print("codename: ",codename)

reversed_gadget = gadget[::-1]
print("reversed gadget: ",reversed_gadget)

line_1 = "AGENT " + codename.upper()
line_2 = "ID: " + str(agent_number) + " | MISSIONS: " + str(mission_count)
line_3 = "SPEED: " + str(speed_rating) + " | ACTIVE: " + str(active_status)
line_4 = "SECRET GADGET CODE: " + reversed_gadget.upper()

print("")
print("====== SECRET AGENT BADGE =====")
print(line_1)
print(line_2)
print(line_3)
print(line_4)
print("=====================")


