
import requests

def post_anki_payload(payload):
    # AnkiConnect API
    url = "http://localhost:8765"       # ankiconnect는 이 포트만 씀
    try:
        # POST
        response = requests.post(url, json=payload).json()
        
        if response.get("error") is None:
            print(f"\n\nAnki deck added. (ID: {response['result']})")
        else:
            print(f"\n\nERROR: {response['error']}")
            
    except requests.exceptions.ConnectionError:
        print("\n\nERROR: Anki program is not online.")



# HTG 입력 형식으로 anki 통신에 쓸 payload 만들어 줌
def payloadmaker_HTG_template(deck_name, rawstring: str, tags: list):

    # HTG raw text to params part(in payload)
    card_set_initsplit = rawstring.split(", ")
    card_set_list = []
    for rawset in card_set_initsplit:
        card_set_list.append(rawset.split(" ", 1))
    notes_payload = []
    for set in card_set_list:
        notes_payload.append({                  # JSON Data structure
            "deckName": deck_name,
            "modelName": "Basic",                       # 카드 형식 결정
            "fields": {"Front": set[0], "Back": set[1]}
        })
    
    # payload
    payload = {
        "action": "addNotes",           # 세트 하나만 추가할 때는 addNote임
        "version": 6,
        "params": {
            "notes": notes_payload
        }
    }
    return payload


##### Execution #####
deck_name = input("Deck Name: ")                # 기존에 존재하지 않는 덱 쓰면 에러 뱉음
input_HTG_template = input("TEXT INPUT: ")
tags_raw = input("Tags: ")
tags_list = tags_raw.split(", ")
post_anki_payload(payloadmaker_HTG_template(deck_name, input_HTG_template, tags_list))