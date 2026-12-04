from nexelpy import Nexelpy


app = Nexelpy(__file__)
# for i in app.AutoRegister_list:
#     print(i["path"])   




if __name__ == "__main__" :  
    app.run(port=8000) 