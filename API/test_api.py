#x-api-key; x-api-key: pub_d66961ff76cc2753a102564c963f568e87c38ccc1186e870360199fc8a8f07e2


import requests

def test_obtener_usuario ():
    url="https://reqres.in/api/users/2"


    header={

     "x-api-key": "pub_d66961ff76cc2753a102564c963f568e87c38ccc1186e870360199fc8a8f07e2"


    }

    response=requests.get(url,headers=header)


    codigo=response.status_code

    #nivel 1 : status code
    assert codigo ==200


    #nivel 2 : header

    assert "application/json" in response.headers["Content-Type"]



    #nivel 3: estructura
    data= response.json()

    assert isinstance(data,dict) #validar que el contenido sea un diccionario
    assert "data" in data

    assert isinstance(data["data"],dict) 