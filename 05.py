with open("05-input.txt") as f:
    data = f.read().split()

buttons = []
for button in data:
    text = button[1:-1] #remove []
    if text == 'oct':
        buttons.append(('octal',[]))
    elif text == 'bksp':
        buttons.append(('backspace',[]))
    elif text.startswith('*'):
        buttons.append(('multiply', [text[1:]]))
    elif text.startswith('/'):
        buttons.append(('divide', [text[1:]]))
    elif '->' in text:
        a, b = text.split('->')
        buttons.append(('replace', [a,b]))
    else:
        buttons.append(('append',[text]))

def press(value, button):
    kind, args = button
    s = str(value)
    if kind == 'append':
        new = int(s + args[0])
    if kind == 'multiply':
        new = value * int(args[0])
    if kind == 'divide':
        new = value // int(args[0])
    if kind == 'replace':
        new = int(s.replace(args[0], args[1]))
    if kind == 'octal':
        new = int(oct(value)[2:])
    if kind == 'backspace':
        new = int(s[:-1]) if len(s) > 1 else 0

    if new > 9999:
        return value
    else:
        return new

reachable = {0}
frontier = {0}
while frontier:
    next_frontier = set()
    for value in frontier:
        for button in buttons:
            new = press(value, button)
            if new not in reachable:
                reachable.add(new)
                next_frontier.add(new)
    frontier = next_frontier

print(sum(reachable))