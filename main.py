with open("input.txt", 'r') as f:
    N = int(f.readline())
    stari = [x.strip() for x in f.readline().split()]
    M = int(f.readline())
    L_temp = [f.readline().strip().split() for i in range(M)]
    tranzitii = dict()
    for x in L_temp:
        if (x[0], x[2]) not in tranzitii:
            tranzitii[(x[0], x[2])] = set([x[1]])
        else:
            tranzitii[(x[0], x[2])].add(x[1])
    alfabet = set(x[1] for x, _ in tranzitii.items())
    s0 = f.readline().strip()
    nrF = int(f.readline())
    stariF = [f.readline().strip() for i in range(nrF)]
    nrCuv = int(f.readline())
    cuv = [f.readline().strip() for i in range(nrCuv)]
    #print(list[alfabet])

def afis():
    print(stari)
    print(tranzitii)
    print(alfabet)
    print(s0)
    print(stariF)
    print(cuv)

def DFA():
    for cuvant in cuv:
        st = s0
        rez = f"{s0}"
        for l in cuvant:
            if (st, l) not in tranzitii:
                print("Nu")
                break
            st = list(tranzitii[(st, l)])[0]
            rez += f" {l}-> {st}"
        else:
            if st in stariF:
                print(f"Da: {rez}")
            else:
                print("Nu")

def NFA():
    for cuvant in cuv:
        st = {s0:f'{s0}'}
        for l in cuvant:
            L_nou = {}
            for (stare, rez) in st.items():
                #print(stare, l, tranzitii[(stare, l)])
                if (stare, l) in tranzitii:
                    temp = tranzitii[(stare, l)]
                    for x in temp:
                        L_nou[x] = f"{rez} {l}-> {x}"   
            st = L_nou
        for (s, r) in st.items():
            if s in stariF:
                print(f"Da: {r}")
                break
        else:
            print("Nu")

def l_NFA():
    def Lambda_completion(st):
        L_nou = st
        for (stare, rez) in st.items():
            if (stare, "lambda") in tranzitii:
                temp = tranzitii[(stare, l)]
                for x in temp:
                    L_nou[x] = f"{rez} -> {x}"
        return L_nou
    for cuvant in cuv:
        st = Lambda_completion({s0:f'{s0}'})
        for l in cuvant:
            L_nou = {}
            for (stare, rez) in st.items():
                #print(stare, l, tranzitii[(stare, l)])
                if (stare, l) in tranzitii:
                    temp = tranzitii[(stare, l)]
                    for x in temp:
                        L_nou[x] = f"{rez} {l}-> {x}"   
            st = Lambda_completion(L_nou)
        for (s, r) in st.items():
            if s in stariF:
                print(f"Da: {r}")
                break
        else:
            print("Nu")



DFA()