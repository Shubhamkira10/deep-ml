def chance_if_switch(doors, opened, host_knows):
    remaining = doors - opened - 1

    if remaining <= 0:
        return 0
    
    if host_knows:
        return (doors-1) / (doors* remaining)
        
    return 1 / (remaining + 1)
    # doors: how many doors there are; the prize is behind one at random, and you picked door 1
    # opened: how many of the other doors the host opened, all of them empty
    # host_knows: True if the host knows where the prize is (he only opens empty doors), False if he opened doors at random and they happened to be empty
    # return the chance you win if you switch to one particular other door that's still closed
    pass
