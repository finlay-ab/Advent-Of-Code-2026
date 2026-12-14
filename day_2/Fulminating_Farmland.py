EXAMPLE_INPUT_1 = "roygbv"
EXAMPLE_INPUT_2 = "vbgyor"
EXAMPLE_INPUT_3 = "vvvvvv"
EXAMPLE_INPUT_4 = "obbvb"

EXAMPLE_INPUT_5 = "rybryb"

PUZZLE_INPUT = "ryvgrvvyoovvoyygyrvogorovroogoyoryyyrgvovrvoyovgovovorygvggooogrryvygrvggrgroyvvgvoyororooyroorroygvvrrryyyvgvvooyvvyvgrgogoorrvvgvyvooyvgrvovoygrryroovoogvrgyyogrryyyoovvoyyyyyvyovvooyvvoyggyoooryyryoyoyryygrovoovrooyrgogorovvrovgrvyoorvoyyovyoyroorrrvgvogyyoovoovgryrgoogovrgvoyvvoorvoovvrgyroogrovoyooyvrvgryorgyoogyvgrryggrggrvovovvroygovgyvororvgrgyroorvgvyrgvoorryroyoygovovygoorryyoooggoooyoygvgvrgooovoyovoryvrorrorgygyrgogyrgggyyooovvygoyogvvoogrgoorrovvovovggvroyrvgvvvooyvovrooyroorvyyyyoygoyooogyogvvoygyrvrrroyrvoooooryovvyryovoyvgvrroooyvvvgyrgoooyooogrrorvroyyvroyvogvyvyorovooyroyrogoooryryyrrogogrgorrgrovyoyovvvvygovovovvrogggvvovrogoyvvorooyyryvoyvvrgooyvvvygrvrggvrorogvvovoorvyyvoogrgoroorvoorgvyryorvgggvyyogogyooovgrvvoovyyrrryryyroovyryvryovrgrorvrvvogoovoryoyoyrvvoorgyogvvvgogyrrvgrrvoogyrgggorvoorovrvyovyroroyoygyoyroyovyyvogoyygryvorgroyyygryvryrgrygvggvggryyyoovvyovyyygyorvvyyyorvgrrvrvyrvooooryooooogogvyrgvvggyrogovorryvvoyoorrvryyyrooroooogrogryvvvgggr"

PUZZLE_MAP = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"


def main():
    input = PUZZLE_INPUT
    map = PUZZLE_MAP

    input_count = {}
    
    for instruction in input:
        if instruction in input_count:
            input_count[instruction] += 1
        else:
            input_count[instruction] = 1
    
    new_input = ""
    
    instruct = "rvbgyo"
    
    for char in instruct:
        if char in input_count:
            new_input += char*input_count[char]
    
    input = new_input

    i = 1
    steps = 1 

    for instruction in input:
        while map[i] != instruction:
            i += 1
            if len(map) == i:
                i = 0

            steps += 1
        
        i += 1
        if len(map) == i:
            i = 0

        steps += 1

    print(steps - 1) 

    print("-----")

    # want to sort in order
    
    # get count of each then place them in?

    





if __name__ == '__main__':
    main()