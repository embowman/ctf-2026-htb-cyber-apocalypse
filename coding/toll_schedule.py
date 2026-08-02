_ = input()
convoys = list(int(i) for i in input().split())
convoys.sort()
checkpoints = list(int(i) for i in input().split())
checkpoints.sort()
total_time = 0

p = 0
for convoy in convoys:
    while checkpoints[p] < convoy:
        p += 1

    total_time += checkpoints[p] - convoy
    p += 1

print(total_time)
