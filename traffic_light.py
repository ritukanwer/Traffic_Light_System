
traffic_light_colour = input("enter taffic light colour :- ")
traffic = input("enter traffic road:- ")


if traffic_light_colour == 'red' and traffic  == 'heavy':
    print(f"its time to {traffic_light_colour} light. its {traffic} traffic road so you need to stop here 60-90 seconds") 

elif traffic_light_colour == 'red' and traffic  == 'less':
    print(f"its time to {traffic_light_colour} light. its {traffic} traffic road so you need to stop here 30-90seconds") 

elif traffic_light_colour == 'green' and traffic  == 'heavy':
    print(f"its time to {traffic_light_colour} light. its {traffic} traffic road so you need to go from here you have 60-120 seconds")

elif traffic_light_colour == 'green' and traffic  == 'less':
    print(f"its time to {traffic_light_colour} light. its {traffic} traffic road so you need to go from here you have 30-60 seconds")
elif traffic_light_colour == 'yellow':
    print(f"it time to {traffic_light_colour} light . you have 3-5 second ,you need to slow down and prepare to stop")
else: 
    print(f"it wrong light we have only 3 traffic lights red ,green , yellow")
