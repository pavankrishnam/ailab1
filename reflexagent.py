def reflex_agent(location, status):
    if status == "Dirty":
        action = "Clean"
    elif location == "A":
        action = "Move to B"
    else:
        action = "Move to A"
    return action


# Take input from the user
location = input("Enter current location (A or B): ").strip().upper()
status = input("Enter status of the location (Clean or Dirty): ").strip().capitalize()

# Get the action from the agent
action = reflex_agent(location, status)

print(f"\nLocation: {location}, Status: {status} -> Action: {action}")
