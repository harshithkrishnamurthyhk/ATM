sbi_harshith={"name":"harshith.h.k",
              "acc_no":1234567890,
              "user_pin":2004,
              "balance":10000,
              "phone_no":7975758095,
              "trans_his":[]}
print("please Insert your ATM card")
remaining_attempts=3
while remaining_attempts>0:
    pin=int(input("enter your 4 digit pin number:"))
    if len(str(pin))==4:
        pass
        if pin == sbi_harshith['user_pin']:
            print("welcome to SBI Bank")
            print("Account Holder name ",sbi_harshith['name'])
            print("Check Balance press 1 \nWithdraw Money press 2 \nDeposite Money press 3 \nChange pin press 4 \nTransaction History press 5 ")
            check=int(input("enter your choice:"))
            if check==1:
                print("Your account balance is ",sbi_harshith['balance'])
                sbi_harshith['trans_his'].append(f"Balance: {sbi_harshith['balance']}")
                break
            elif check==2:
                withdraw=int(input("enter the amount you want to withdraw : "))
                wh=3
                while wh>0:
                    if withdraw>100:
                        pass
                        if withdraw<=sbi_harshith['balance']:
                            sbi_harshith['balance']=sbi_harshith['balance']-withdraw
                            sbi_harshith['trans_his'].append(f"Withdraw: {withdraw}")
                            sbi_harshith['balance']=sbi_harshith['balance']
                            print("the amount of ",withdraw," have been debited and the balance is ", sbi_harshith['balance'])
                        else:
                            remaining_attempts -= 1
                            print("insufficient balance to withdraw amount of ",withdraw)
                    else:
                        print("enter a amount above 100")
            elif check==3:
                deposit=int(input("enter the amount you want to deposit : "))
                sbi_harshith['balance']+=deposit
                sbi_harshith.update({"balance":sbi_harshith['balance']})

                print("Your account balance is ",sbi_harshith['balance'])
                break
            elif check==4:
                change=int(input("enter your account number : "))
                ch=3
                while ch>0:
                    if sbi_harshith['acc_no']==change:
                        change_pin=int(input("enter your new 4 digit pin number : "))
                        sbi_harshith['user_pin']=change_pin
                        print("Your new 4 digit pin has been changed ")
                        break
                    else:
                        ch-=1
                        print("the entered account number is worng")
            elif check==5:
                print(f" the transaction history is {sbi_harshith['trans_his']}")
                break
    else:
        remaining_attempts-=1
        if remaining_attempts>0:
            print(f"invalid pin entered and you have {remaining_attempts} attempts")
        else:
            print("invalid pin entered and you have no attempts and your card has been temporarlly blocked ")
            break
else:
    print("wrong pin")





























