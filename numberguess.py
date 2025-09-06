
# 4.1
secret = 7  

guess = 5  

if guess < secret:
    print("too low")
elif guess > secret:
    print("too high")
else:
    print("just right")

# too low

# 4.2 
small = True
green = False

if small and not green:
    print("cherry")
elif small and green:
    print("pea")
elif not small and green:
    print("watermelon")
else: 
    print("pumpkin")

# cherry

# 6.1
numbers = [3, 2, 1, 0]

for num in numbers:
    print(num)

# 6.2
guess_me = 7
number = 1

while True:
    if number < guess_me:
        print("too low")
    elif number == guess_me:
        print("found it!")
        break
    else: 
        print("oops")
        break
    
    number += 1

    # 6.3
guess_me = 5

for number in range(10):
    if number < guess_me:
        print("too low")
    elif number == guess_me:
        print("found it!")
        break
    else:  
        print("oops")
        break

