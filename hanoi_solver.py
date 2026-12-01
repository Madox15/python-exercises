def hanoi_solver(disks):
    first_tower = list(range(disks, 0, -1))
    second_tower = []
    third_tower = []
    states = [f"{first_tower} {second_tower} {third_tower}"]

    def make_move(n, source, target, helper):
        if n == 0:
            return
        make_move(n - 1, source, helper, target)
        target.append(source.pop())
        states.append(f"{first_tower} {second_tower} {third_tower}")
        make_move(n - 1, helper, target, source)

    make_move(disks, first_tower, third_tower, second_tower)
    return "\n".join(states)
