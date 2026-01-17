def exo_rappel_list():
    my_list_1 = [i for i in range(-5,8)]
    my_list_2 = [i**2 for i in range(-5,8)]
    my_list_3 = []

#TODO : 
    
    
    
    for i in range(0,len(my_list_1)) :
        var_1 = my_list_1[i]
        var_2 = my_list_2[i]
        my_list_3.append(var_1+var_2)
    
    pretty_sentence = f"""En résumé :
    -my_list_1 : {my_list_1}
    -my_list_2 : {my_list_2}
    -my_list_3 : {my_list_3}"""
    print(pretty_sentence)

exo_rappel_list()