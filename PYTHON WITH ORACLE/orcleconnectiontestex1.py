import oracledb as orc
try:
    conobj=orc.connect("anitha/Anitha29@127.0.0.1/ORCL")
    print("python program got connection from oracle database")
    print("type of conobj=",type(conobj))
except orc.DatabaseError as db:
    print("\t problem in oracle db:",db)


