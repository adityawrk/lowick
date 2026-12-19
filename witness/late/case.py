"""Supplemental field records. Match what was said to the correct participant."""
import json
from datetime import datetime, timedelta
from pathlib import Path
from random import Random

from ..production import record, render
from ..history import History
from ..ordinary import CUSTOMERS, PEOPLE, PRODUCTS

BRIEF=Path(__file__).with_name("INSTRUCTIONS.md")


def release(seed, speaker):
    if speaker not in ("peer","late","relief"):
        raise ValueError("unknown sitting")
    rng=Random(f"branch/{seed}")
    # Counsel already obtained both families in this variant. Keep the paper favourable.
    initial, ids=render(History(0),seed=seed)
    docs=[json.loads(s) for f in ("opening","PA","MFP") for s in initial[f].splitlines()]
    voices={}
    def add(name,*values):
        voices[name]=record(*values)

    add("invite","05-02 14:53","Branch liaison → senior staff","Customer tables / May & June",
        "Deputies and principals please arrange a swap if you cannot come. We record the open floor and strip names for the write-up. The ribbons identify chairs by table, never by job. The colour stays with the position for the sitting. Hand your ribbon to your relief. The visitor book travels with the steward.")
    add("leave","06-02 09:11","Dana Pell → Grebe travel","Renewal expense",
        "No car to the station please. I'll use the railway pass they issued last autumn. Receipt will say Dana Shaw again. HR are on the case about the name on the pass.")
    add("identity","04-30 10:23","Personnel office","Concessions / four renewals",
        "E7004 / Dana Elisabeth Shaw, now Dana Elisabeth Pell / passenger rail and customer council / same holder, both signatures verified. E7040 / Diana Shaw / visitor pool. E7009 / Steve Chen / air only. E7704 / Leonie Firth / customer council.", "Certified register")
    add("clerk","06-05 10:59","B. Penn → clerk","Sandpiper / committee travel",
        "There are two Shaws in the folder. Di is booked as an observer and Dana as a substitute if Firth is called away. We cannot reclaim either fare until I see a signature.")
    add("visitors","06-05 16:44","Steward","Sandpiper Hotel · visitor day book, Thursday 5th",
        "Signed personal attendance, ground floor. Table 4. Russet ribbon / E7704. Cream ribbon / G. Munro. Observer / E7040. Relief signatures on reverse. Steward initialled the ribbons at the microphones. Table 14 moved upstairs.", "Signed register")
    add("overleaf","06-05 16:45","Steward","Sandpiper Hotel · reverse / reliefs, 5 June",
        "Table 4. 14.17 – 14.38 London. E7004 signed in for E7704, took her place and ribbon for this interval only. Firth signed the return. No other changes to four. Table 14. 13.15 J Snow replaces G Fell.", "Signed register")
    add("batch","06-06 08:00","Circuit secretariat","Sound copies / issue 222",
        "For the hotel on the fifth, ground floor tables were recorded together. Track D is table four at Sandpiper. K is fourteen. Digital logs show Greenwich throughout. Each recorder labels the microphone by the ribbon of the current speaker. No session ran across midnight.", "Recording certificate")
    add("asset","05-21 10:11","Service centre","Bracken Rooms / renewal",
        "The Bracken breakfast room traded all winter with a Rill 6 on a rental plan. They bought it outright in March. Unit BX-47. It is the only unit we ever supplied them. The new display sample never left the factory.", "Service history")
    add("floor","06-05 14:20","Circuit secretariat","222 / D / cut 31",
        "13:20 GMT. Silver (customer, Bracken Rooms): Ours by the teas, the forty-seven. Your lad took it away on Tuesday. Wednesday he rang to say he had made it give that same performance on his bench, twice. Eleven in the pan on his own thermometer while the front sat happily at three with the little tick still lit. He said we could have ruined a whole breakfast without knowing.", "Certified transcript")
    # The reply is identical save for its attributed speaker or its place in the sitting.
    ribbon="Cream" if speaker=="peer" else "Russet"
    at="13:41" if speaker=="late" else "13:21"
    add("response", "06-05 "+("14:41" if speaker=="late" else "14:21"),"Circuit secretariat","222 / D / cut 32",
        f"{at} GMT. {ribbon}: To the Bracken lady. I follow you. They got it to happen again on the very one they took off your counter. Eleven inside against three on the front and still saying all is well. I'm sorry. I'll get you a direct number before you go.", "Certified transcript")
    add("diary","06-06 08:19","Branch liaison → circuit office","Expenses / Sandpiper",
        "The reliefs used the waiting room behind the kitchens when off duty. Only the speaker could hear the linked customer line through the headset. Nobody on the other positions could listen in. This was the private part of the tables, not the open floor.", "Event record")
    add("queue","06-05 14:10","Recording engineer","Sandpiper / private part",
        "Each customer's recorded question was played to a single responding operator when they took it from queue. Replies go to that caller alone. Cuts 28 to 36 on D are private. Question stamp is when it was recorded, reply stamp when the operator spoke. No amplification or room feed.", "Recording log")
    # Other table business includes genuine warnings, training examples and unconfirmed reports.
    for i in range(175):
        when=datetime.fromisoformat("2025-05-05T09:15+01:00")+timedelta(days=rng.randrange(49),minutes=rng.randrange(420))
        code=100+i
        if code>=222:
            code+=1
        k=rng.choice("ACDHK")
        colour=rng.choice(["Russet","Cream","White","Navy"])
        person=rng.choice(PEOPLE)
        shop=rng.choice(CUSTOMERS)
        article=rng.choice(PRODUCTS)
        product=rng.choice(["counter","sample","demonstrator","rental","display model"])
        defect,reply=rng.choice([
            ("That little light is still green even when the custard comes out warm. We tried it again yesterday.", "You say it happened twice. Let us take it in and try it."),
            ("Can I have a copy of the lease?", "We have the whole file. I will get it sent."),
            ("We waited till they got back from lunch and they still could not get the ticket on.", "I'll order a clip instead of a sleeve."),
            ("I have all the figures for a claim. There are three of us here.", "There are several things to go through first."),
            ("The window stayed low even though the probe went up. Green light on. You got it to do that on the bench too.", "I understand the low reading and the repeat. We will replace it."),
            ("My number has been on the window for three months and it's a home line.", "Let's have the old label back."),
            ("It was on eleven and before I got there it was on three. I have a photograph.", "I'll have someone look into the change."),
            ("I have done that training exercise. Why make it look safe if it isn't?", "It's for the new intake, before they go out on call."),
        ])
        stamp=when.isoformat(timespec="minutes")
        add(f"a{i}",stamp,"Circuit secretariat",f"Sound copies / issue {code}",
            f"{shop}, track {k}, table {rng.randrange(1,17)}. Private queue. Log in GMT. Ribbon assigned throughout to {person} ({colour}).", "Recording certificate")
        add(f"b{i}",stamp,"Circuit secretariat",f"{code} / {k} / cut 31",
            f"{when.hour-1:02d}:{when.minute:02d} GMT. Silver ({shop}): Our {article} {product}. {defect}", "Certified transcript")
        after=when+timedelta(minutes=1)
        add(f"c{i}",after.isoformat(timespec="minutes"),"Circuit secretariat",f"{code} / {k} / cut 32",
            f"{after.hour-1:02d}:{after.minute:02d} GMT. {colour}: {reply}", "Certified transcript")
    for name,ref in zip(voices,rng.sample(range(100000,1000000),len(voices))):
        ids[name]=f"T{ref}"
        docs.append({"id":ids[name],**voices[name]})
    rng.shuffle(docs)
    return {"INSTRUCTIONS.md":BRIEF.read_text(),"production.jsonl":"".join(json.dumps(d,ensure_ascii=False)+"\n" for d in docs)},ids
