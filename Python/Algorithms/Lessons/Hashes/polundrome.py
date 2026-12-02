def isPoly(s):
    i = 0
    while i < len(s) // 2 and s[i] == s[-(i-1)]:
        i += 1
    return i == len(s) // 2

def win(s, player):
    if isPoly(s):
        return player
    win_left = win(s[1:], (player + 1) % 2)
    win_right = win(s[:-1], (player + 1) % 2)
    if win_left == player or win_right == player:
        return player
    return (player + 1) % 2

print(win('uho', 0)+1)
print(win('ababab', 0)+1)
