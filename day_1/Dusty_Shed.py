

def get_data(filename: str):

    data =  []

    with open(filename) as f:
        for x in f:
            data.append(int(x))

    return data

def data_to_dict(data: list):
    data_dict = {}
    
    for x in data:
        if x in data_dict:
            data_dict[x] += 1
        else:
            data_dict[x] = 1

    return data_dict

def sort_dict_ascending(data: dict):
    return dict(sorted(data.items(), key=lambda item: item[1]))


def main():

    data = get_data("example.txt")
    data_dict = data_to_dict(data)

    data_list = list(sort_dict_ascending(data_dict))

    print("top 3")
    print(data_list[-1]*data_list[-2]*data_list[-3])

    print()

    print("bottom 3")
    print(data_list[0]*data_list[1]*data_list[2])
    


if __name__ == '__main__':
    main()