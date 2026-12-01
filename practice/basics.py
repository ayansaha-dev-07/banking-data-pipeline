name= "Ayan"
amounts=[100.5,250,-30,400]
accounts={"id":"A101","balance":1500.75,"currency":"INR"}
for amt in amounts:
    if amt<0:
        print("Invalid:",amt)
    else:
        print("OK:",amt)

print(accounts["balance"])
print(f"Account {accounts['id']} holds {accounts['balance']} {accounts['currency']}")