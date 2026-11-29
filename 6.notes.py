notes = [500,200,100,50,20,10]
cnt500,cnt200,cnt100,cnt50,cnt20,cnt10= 0,0,0,0,0,0,

amt = int(input("Enter amount : "))

for i in notes:
    if amt >= i:
        if i == 500:
            cnt500 = amt // i
            amt = amt - (cnt500 * i)
        elif i == 200:
            cnt200 = amt // i
            amt = amt - (cnt200 * i)
        elif i == 100:
            cnt100 = amt // i
            amt = amt - (cnt100 * i)
        elif i == 50:
            cnt50 = amt // i
            amt = amt - (cnt50 * i)
        elif i == 20:
            cnt20 = amt // i
            amt = amt - (cnt20 * i)
        elif i == 10:
            cnt10 = amt // i
            amt = amt - (cnt10 * i)
        
print("500 : ",cnt500,"\n200 : ",cnt200,"\n100 : ",cnt100,"\n50 : ",cnt50,"\n20 : ",cnt20,"\n10 : ",cnt10)