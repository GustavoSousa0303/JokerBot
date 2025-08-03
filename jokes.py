import requests

def get_joke():
    res = requests.get("https://official-joke-api.appspot.com/random_joke")
    if res.status_code != 200:
        return "Não consegui pensar em uma piada agora."
    
    data = res.json()
    return f"{data['setup']} ... {data['punchline']}"
