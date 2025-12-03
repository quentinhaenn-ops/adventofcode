def rotate(instruct:str, pointernum:int, password:int = 0):
    dir, steps = instruct[0], int(instruct[1:])
    # si je tourne de au moins 100, je peux déjà ajouter steps//100
    # a password.
    password += abs(steps) // 100
    # et je retourne le reste
    steps = steps % 100

    if dir == 'R':
        new = (pointernum + steps)

    else:
        # Si je tourne à gauche, si pointer - steps < 0 => password +1
        new = (pointernum - steps)
    if new > 100:
        password += 1
    elif new < 0 and pointernum != 0:
        password += 1
    new = new % 100
    if new == 0:
        password += 1
    return new, password

def main():
    pointernum = 50
    password = 0
    with open('input.txt') as f:
        lines = f.readlines()

    for line in lines:
        pointernum, password = rotate(line, pointernum, password)
    print(password)

if __name__ == "__main__":
    main()