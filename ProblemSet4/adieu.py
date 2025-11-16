
def get_adieu(names):
    count = len(names)

    if count == 0:
        return ""

    adieu = "Adieu, adieu, to"

    first_comma = "," if count > 2 else ""
    adieu += f" {names[0]}{first_comma}"

    for nm in names[1:-1]:
        adieu += f" {nm},"

    if count > 1:
        adieu += f" and {names[-1]}"

    return adieu


names_ = []
while True:
    try:
        name = input("Name: ")
        names_.append(name)
    except EOFError:
        print(get_adieu(names_))
        break
