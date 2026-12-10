config = {"db": {"host": "localhost", "port": 5432}}
flat_config = {"host": "localhost", "port": 5432}


copy_config_1= dict.copy(config)
copy_config_1['db']['port']=5555
print(copy_config_1)
print(config)


import copy
copy_config_2=copy.deepcopy(config)
copy_config_2['db']['port']=6666
print(copy_config_2)
print(config)