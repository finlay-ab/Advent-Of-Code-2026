
def get_input(filename: str):
    input =  []

    with open(filename) as f:
        for x in f:
            input.append(x)

    print("got input from: " + filename)
    return input

def foggy_forest(filename: str):
    input = get_input(filename)

    count = 0 

    for y in range(0,len(input) - 1):
        for x in range(0, len(input[y]) - 1):
            if input[y][x] == '#':
                for k in range(x+1, len(input)):
                    if input[y][k] == '#':
                        #print("hit 1")
                        if y+(k-x) < len(input):
                            if input[y+(k-x)][x] == '#' :
                                #print("hit 2")
                                if y+(k-x) < len(input):
                                    if input[y+(k-x)][k] == '#':
                                        #print("hit 3")
                                        count += 1
                                        print()
                                        for y_ in range(0,len(input)):
                                            print()
                                            for x_ in range(0,len(input[y_])):
                                    
                                                if (y_ == y and x_ == x) or (y_ == y and x_ == k) or (y_ == y+k-x and x_ == k) or (y_ == y+k-x and x_ == x):
                                                    print(f'X', end='')
                                                else:
                                                    print(f"{input[y_][x_]}", end='')
                                                    if input[y_][x_] == "#" and False:
                                                        print("y: ", y)
                                                        print("y_: ", y_)
                                                        print("x: ", x)
                                                        print("x_:", x_)
                                                        print("k: ", k)
                                        
    print()
    print("count: " + str(count))

def main():
    for i in range(1, 14):
        print("-----")
        foggy_forest("example_" + str(i) + ".txt")


if __name__ == '__main__':
    main()
