#!/usr/bin/env python
# coding: utf-8

# In[ ]:


#1
total_weight=int(input())
people=int(input())
weights=list(map(int,input().split()))
count,sum=0,0
for i in range(people):
    sum+=weights[i]
    if sum<=total_weight:
        count+=1
    else:
        sum-=weights[i]
if count==people:
    print("ALL IN ",sum)
else:
    print(count,sum," Waiting ",people-count)


# In[ ]:


#2
lamp=input()
a=lamp.split("1")
b=lamp.count("1")
if len(lamp)==b:
    print("ALL LIT")
else:
    print(len(max(a)))
    print(a.index(max(a))+1)


# In[ ]:


#3
T=int(input())
for i in range(T):
    n=int(input())
    count=0
    if (n)==999999:
        print("000000",1)
    else:
        while True:
            b=f"{n:06d}"
            if b[:3]==b[-1:-4:-1]:
                print(b,count)
                break
            else:
                n+=1
                count+=1


# In[ ]:


#4
dm=input()
months=[31,28,31,30,31,30,31,31,30,31,30,31]
days=["Thursday","Friday","Saturday","Sunday","Monday","Tuesday","Wednesday"]
date,month=int(dm[:2]),int(dm[-2:])
if date<=months[month-1]:
    total_days=sum(months[:month-1])+(date-1)
    day=(total_days%7)
    if days[day] in ["Saturday","Sunday"]:
        print(days[day]," Day ",total_days+1," Holiday")
    else:
        print(days[day]," Day ",total_days+1," Working")
else:
    print("Invalid Date")


# In[ ]:


#5
balls = input().split()
total_score = 0
wickets = 0
over_runs = 0
legal_balls = 0
over_number = 1
for ball in balls:
    if ball == "Wd" or ball == "Nb":
        over_runs += 1
        total_score += 1
    elif ball == "W":
        wickets += 1
        legal_balls += 1
    else:
        runs = int(ball)
        over_runs += runs
        total_score += runs
        legal_balls += 1
    if legal_balls == 6:
        print("Over", str(over_number) + ":",
              over_runs, "runs, Score",
              str(total_score) + "/" + str(wickets))
        over_number += 1
        over_runs = 0
        legal_balls = 0
if legal_balls > 0:
    print("Over", str(over_number),
          "(" + str(legal_balls) + " balls):",
          over_runs, "runs, Score",
          str(total_score) + "/" + str(wickets))


# In[ ]:


#6
message = input().lower()
keys = {2: "abc",3: "def",4: "ghi",5: "jkl",6: "mno",7: "pqrs",8: "tuv",9: "wxyz"}
keypad = {}
for key, letters in keys.items():
    for i in range(len(letters)):
        keypad[letters[i]] = str(key) * (i + 1)
keypad[' '] = '0'
presses = []
total_time = 0
previous_key = None
for char in message:
    code = keypad[char]
    presses.append(code)
    total_time += len(code)
    current_key = code[0]
    if previous_key == current_key and char != ' ':
        total_time += 2
    previous_key = current_key
print(" ".join(presses))
print(total_time)


# In[ ]:


#7
p = int(input())
n = int(input())
words = input().split()
used = set()
longest = ""
previous = None
lost = False
for i, word in enumerate(words):
    w = word.lower()
    if len(w) < 3:
        reason = "TOO SHORT"
    elif previous is not None and w[0] != previous[-1]:
        reason = "WRONG START"
    elif w in used:
        reason = "REPEATED"
    else:
        used.add(w)
        previous = w
        if len(word) > len(longest):
            longest = word
        continue
    player = (i % p) + 1
    print("Player", player, "loses at turn",i + 1, ":", reason)
    lost = True
    break
if not lost:
    print("No one lost. Longest word:", longest)


# In[ ]:


#8
n = int(input())
arr = list(map(int, input().split()))
max_length = 1
current_length = 1
start = 1
current_start = 1
for i in range(1, n):
    if arr[i] > arr[i - 1]:
        current_length += 1
    else:
        current_length = 1
        current_start = i + 1
    if current_length > max_length:
        max_length = current_length
        start = current_start
print(max_length, start)


# In[ ]:


#9
n = int(input())
entries = list(map(int, input().split()))
seen = set()
proxy = 0
for roll in entries:
    if roll < 1 or roll > n:
        proxy += 1
    elif roll in seen:
        proxy += 1
    else:
        seen.add(roll)
absent = []
for i in range(1, n + 1):
    if i not in seen:
        absent.append(i)
if len(absent) == 0:
    print("Absent: none")
else:
    print("Absent:", *absent)
print("Proxy:", proxy)


# In[ ]:


#10
n = int(input())
arr = list(map(int, input().split()))
total = sum(arr)
if total % n != 0:
    print(-1)
else:
    target = total // n
    balance = 0
    moves = 0
    for passengers in arr:
        balance += passengers - target
        moves += abs(balance)
    print(moves)


# In[ ]:


#11
n, budget = map(int, input().split())
arr = list(map(int, input().split()))
prefix = 0
count = 0
longest = 0
freq = {0: 1}
first_index = {0: 0}
for i in range(1, n + 1):
    prefix += arr[i - 1]
    required = prefix - budget
    if required in freq:
        count += freq[required]
        length = i - first_index[required]
        if length > longest:
            longest = length
    if prefix not in freq:
        freq[prefix] = 0
        first_index[prefix] = i
    freq[prefix] += 1
if count == 0:
    print("NO STREAK")
else:
    print(count, longest)


# In[ ]:


#12
n = int(input())
songs = input().split()
last_seen = {}
left = 0
max_length = 0
best_start = 0
for right in range(n):
    song = songs[right].lower()
    if song in last_seen and last_seen[song] >= left:
        left = last_seen[song] + 1
    last_seen[song] = right
    length = right - left + 1
    if length > max_length:
        max_length = length
        best_start = left
result = songs[best_start:best_start + max_length]
print(max_length)
print(*result)


# In[ ]:


#13
s = input().strip()
required = len(set(s))
freq = {}
left = 0
min_length = len(s)
best_start = 0
for right in range(len(s)):
    char = s[right]
    freq[char] = freq.get(char, 0) + 1
    while len(freq) == required:
        length = right - left + 1
        if length < min_length:
            min_length = length
            best_start = left
        left_char = s[left]
        freq[left_char] -= 1
        if freq[left_char] == 0:
            del freq[left_char]
        left += 1
print(min_length, best_start + 1)
print(s[best_start:best_start + min_length])


# In[ ]:


#14
t = int(input())
for _ in range(t):
    code = input().strip()
    digits = list(code)
    i = len(digits) - 2
    while i >= 0 and digits[i] >= digits[i + 1]:
        i -= 1
    if i == -1:
        print("NO UPGRADE")
    else:
        j = len(digits) - 1
        while digits[j] <= digits[i]:
            j -= 1
        digits[i], digits[j] = digits[j], digits[i]
        digits[i + 1:] = sorted(digits[i + 1:])
        new_code = "".join(digits)
        difference = int(new_code) - int(code)
        print(new_code, difference)


# In[ ]:


#15
codes = input().upper().split()
menu = {'T': ('Tea', 10),'C': ('Coffee', 15),'S': ('Samosa', 12),'V': ('Vada', 8),'P': ('Puff', 20)}
quantity = {key: 0 for key in menu}
invalid = 0
total = 0
for code in codes:
    if code in menu:
        quantity[code] += 1
    else:
        invalid += 1
for code in menu:
    if quantity[code] > 0:
        name, price = menu[code]
        amount = quantity[code] * price
        total += amount
        print(name, "x", quantity[code], "=", amount)
print("Invalid codes:", invalid)
print("Total:", total)


# In[ ]:


#16
n = int(input())
collected = 0
for _ in range(n):
    name, taken, returned = input().split()
    taken = int(taken)
    returned = int(returned)
    if returned < taken:
        print(name + ":", "INVALID")
    else:
        days = returned - taken
        fine = 0
        if days > 14:
            fine += min(days, 21) - 14
            fine *= 2
            if days > 21:
                fine += (days - 21) * 5
        fine = min(fine, 100)
        collected += fine
        print(name + ":", days,
              "days, fine", fine)
print("Collected:", collected)


# In[ ]:


#17
n = int(input())
topper = None
highest = -1
for _ in range(n):
    data = input().split()
    name = data[0]
    marks = list(map(int, data[1:]))
    failed = 0
    grace = False
    for i in range(5):
        if marks[i] < 35:
            failed += 1
    if failed == 1:
        for i in range(5):
            if marks[i] < 35:
                if marks[i] >= 30:
                    marks[i] = 35
                    grace = True
    total = sum(marks)
    if failed == 0 or (failed == 1 and grace):
        if grace:
            print(name + ":", "Total", total,
                  "PASS (Grace)")
        else:
            print(name + ":", "Total", total, "PASS")
        if total > highest:
            highest = total
            topper = name
    else:
        print(name + ":", "Total", total, "FAIL")
if topper is None:
    print("Topper: none")
else:
    print("Topper:", topper)


# In[ ]:


#18
n = int(input())
parking = {}
collected = 0
for _ in range(n):
    action, car, time = input().split()
    hour, minute = map(int, time.split(':'))
    current_time = hour * 60 + minute
    if action == "IN":
        if car in parking:
            print(car, "ALREADY INSIDE")
        else:
            parking[car] = current_time
    elif action == "OUT":
        if car not in parking:
            print(car, "NOT FOUND")
        else:
            entry_time = parking.pop(car)
            duration = current_time - entry_time
            hours = (duration + 59) // 60
            fee = 20
            if hours > 1:
                fee += (hours - 1) * 10
            collected += fee
            print(car, "paid", fee,
                  "for", duration, "min")
print("Still inside:", len(parking))
print("Collected:", collected)


# In[ ]:


#19
balance = int(input())
n = int(input())
done = 0
blocked = 0
spent = 0
for i in range(1, n + 1):
    start, end, hour = map(int, input().split())
    stations = abs(end - start)
    fare = 10 + (2 * stations)
    if 8 <= hour <= 10 or 17 <= hour <= 19:
        fare += 5
    if balance >= fare:
        balance -= fare
        spent += fare
        done += 1
        print("Trip", str(i) + ":",
              fare, "| Balance", balance)
    else:
        blocked += 1
        print("Trip", str(i) + ": BLOCKED","(need", str(fare) + ",","have", str(balance) + ")")
print("Done", done,", Blocked", blocked,", Spent", spent, sep=" ")


# In[ ]:


#20
n = int(input())
accounts = {}
for _ in range(n):
    command = input().split()
    operation = command[0]
    if operation == "OPEN":
        name = command[1]
        amount = int(command[2])
        if name in accounts or amount < 500:
            print(name, "CANNOT OPEN")
        else:
            accounts[name] = amount
            print(name, "OPENED", amount)
    elif operation == "DEPOSIT":
        name = command[1]
        amount = int(command[2])
        if name not in accounts:
            print(name, "NO ACCOUNT")
        else:
            accounts[name] += amount
            print(name, "BALANCE", accounts[name])
    elif operation == "WITHDRAW":
        name = command[1]
        amount = int(command[2])
        if name not in accounts:
            print(name, "NO ACCOUNT")
        elif accounts[name] - amount < 500:
            print(name, "INSUFFICIENT")
        else:
            accounts[name] -= amount
            print(name, "BALANCE", accounts[name])
    elif operation == "TRANSFER":
        sender = command[1]
        receiver = command[2]
        amount = int(command[3])
        if sender not in accounts:
            print(sender, "NO ACCOUNT")
        elif receiver not in accounts:
            print(receiver, "NO ACCOUNT")
        elif accounts[sender] - amount < 500:
            print(sender, "INSUFFICIENT")
        else:
            accounts[sender] -= amount
            accounts[receiver] += amount
            print(sender, "SENT", amount, "TO", receiver)
for name in sorted(accounts):
    print(name, accounts[name])


# In[ ]:


#21
r, s = map(int, input().split())
n = int(input())
seats = [['.' for _ in range(s)] for _ in range(r)]
for _ in range(n):
    command = input().split()
    if command[0] == "BOOK":
        row = ord(command[1]) - ord('A')
        start = int(command[2]) - 1
        count = int(command[3])
        end = start + count
        if (0 <= row < r and
            start >= 0 and
            end <= s and
            all(seats[row][i] == '.'
                for i in range(start, end))):
            for i in range(start, end):
                seats[row][i] = 'X'
            print("BOOKED", command[1] + str(start + 1),
                  "to", command[1] + str(end))
        else:
            print("FAILED")
    elif command[0] == "BEST":
        count = int(command[1])
        found = False
        for row in range(r):
            for start in range(s - count + 1):
                end = start + count
                if all(seats[row][i] == '.'
                       for i in range(start, end)):
                    for i in range(start, end):
                        seats[row][i] = 'X'
                    row_name = chr(ord('A') + row)
                    print("BEST", row_name + str(start + 1),"to", row_name + str(end))
                    found = True
                    break
            if found:
                break
        if not found:
            print("HOUSEFULL")
for i in range(r):
    print(chr(ord('A') + i), "".join(seats[i]))

