
import requests

# AnkiConnect API(전역변수)
ANKI_URL = "http://localhost:8765"       # ankiconnect는 이 포트만 씀

def post_anki_payload(payload):
    try:
        # POST
        response = requests.post(ANKI_URL, json=payload).json()
        
        if response.get("error") is None:
            print(f"\n\nAnki deck added. (ID: {response['result']})")
        else:
            print(f"\n\nERROR: {response['error']}")
            
    except requests.exceptions.ConnectionError:
        print("\n\nERROR: Anki program is not online.")
        return False
    return True



# 입력에 맞는 덱 없으면 새로 생성
def create_deck(deck_name):
    payload = {
        "action": "createDeck",
        "version": 6,
        "params": {
            "deck": deck_name
        }
    }
    try:
        response = requests.post(ANKI_URL, json=payload).json()
        if response.get("error") is not None:
            print(f"ERROR - something went wrong while creating Anki deck: {response['error']}")
            return False
        return True
    except requests.exceptions.ConnectionError:
        print("\n\nERROR: Anki program is not online.")
        return False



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
            "fields": {"Front": set[0], "Back": set[1]},
            "tags": tags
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
deck_name = input("Deck Name: ")                # 기존에 존재하지 않는 덱 쓰면 에러 뱉음(언젠간 개선할 것)
input_HTG_template = input("TEXT INPUT: ")
tags_raw = input("Tags: ")
tags_list = tags_raw.split(", ")
if create_deck(deck_name):
    post_anki_payload(payloadmaker_HTG_template(deck_name, input_HTG_template, tags_list))
