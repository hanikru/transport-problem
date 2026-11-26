# определение системы уравнений u + v = cast
def equation(mat, cast):
    result = []
    for i in range(len(mat)):
        for j in range(len(mat[0])):
            if (mat[i][j] > 0):
                result.append([i, j, cast[i][j]])
            
    return result

# решение системы уравнений
def solving_equation(equ, cast):
    # подставляем нулевые значения на все места пока не найдём решение
    for k in range(len(cast) + len(cast[0])):
        result_u = [0] * len(cast)
        result_v = [0] * len(cast[0])

        if k < len(cast):
            result_u[k] = 0
        else:
            result_v[k - len(cast)] = 0

        check_sol = [0] * (len(cast) + len(cast[0]))
        check_sol[k] = 1

        step = 0

        # решение уравнений
        while 0 in check_sol:
            step += 1 
            for equl in equ:
                if not (check_sol[equl[0]] and check_sol[len(cast) + equl[1]]):
                                  
                    if check_sol[equl[0]]:
                        result_v[equl[1]] = equl[2] - result_u[equl[0]]
                        check_sol[len(cast) + equl[1]] = 1
                        step = 0

                    elif check_sol[len(cast) + equl[1]]:
                        result_u[equl[0]] = equl[2] - result_v[equl[1]]
                        check_sol[equl[0]] = 1
                        step = 0

            if step > 3:
                break

        if 0 not in check_sol:
            return[result_u, result_v]

    return 0

def delta_cast(sol_equ):
    result = [[0 for _ in range(len(sol_equ[1]))] for _ in range(len(sol_equ[0]))]

    for i in range(len(sol_equ[0])):
        for j in range(len(sol_equ[1])):
            result[i][j] = sol_equ[0][i] + sol_equ[1][j]

    return result

def delta(del_cast, cast):
    result = [[0 for _ in range(len(del_cast[0]))] for _ in range(len(del_cast))]

    for i in range(len(del_cast)):
        for j in range(len(del_cast[0])):
            result[i][j] = cast[i][j] - del_cast[i][j]

    return result

def new_cast():
    return 1

if __name__ == '__main__':
    inp = [15, 17, 18]
    out = [5, 21, 13, 11]
    cast = [[2, 1, 3, 0],
            [5, 2, 1, 0],
            [1, 4, 6, 0]]

    mat = [[0, 15, 0, 0],
           [0, 4, 13, 0],
           [5, 2, 0, 11]]

    equ = equation(mat, cast)
    sol_equ = solving_equation(equ, cast)
    del_cast = delta_cast(sol_equ)
    print(delta(del_cast, cast))