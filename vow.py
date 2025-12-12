fp=open("newfile","w")
name=input("Enter the name:")
print(name)
fp.write(name)
fp.close()
fp=open("newfile","r")
vow="aeiouAEIOU"
count=0
for i in name:
    if i in vow:
        count=count+1
print("\nTotal count=",count)
fp.close()
fp=open("newfile","a")
fp.write(f"\ntotal count = {count}")
fp.close()
fp=open("newfile","r")
fp.close()
