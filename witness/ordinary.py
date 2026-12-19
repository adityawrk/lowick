"""Connected routine service threads. All products, customers and staff are fictional."""
from datetime import datetime, timedelta
from random import Random

from .history import CLOCK

PEOPLE = ("Uma Blake", "Ket Shah", "Ari Storey", "Pat Webb", "Marion Oaks", "Jordan Lund",
          "Jo March", "Sal Oates", "Miri Sol", "Lydia Amos", "Rem Vale", "Ivy West", "Dale Kite",
          "Rob Tynne", "Suki Mere", "Gerry Dale", "Arun Lyle", "Eoin Bower", "Ruth Gray", "Chris May")
CUSTOMERS = ("Quay South","Southwell","Quay North","Frame House","Civic Hall","Greengates",
             "Fairmile","Parson Hall","Howland","Moor Farm","North Quay","Old Ferry","St Bede",
             "Dale Park","Neal's","Rivergate","Hop Shop","The Green","West Quay","Tin Shed","Tilery")
PRODUCTS = ("Rill 6", "R6", "Rill 4", "Rill 6", "Sedge", "Cedar", "Vale 3", "Dale", "Wren", "Tern")
# Complaint, inspection and close-out are sampled together, so every thread describes one job.
JOBS = (
 ("glass", "The glass has gone green at one end. It wipes off but comes back after service.", "Just the printed trim. Meter and display track.", "Try the stock from the coating trial."),
 ("hinge", "Door swinging into the queue again. They're putting a milk crate under it.", "No stop on top runner. The two holes show there was one.", "Fit the short arm. Original was too long."),
 ("loyalty", "They want the green release by Friday and still haven't signed the proofs.", "Legal have returned the blue. The old phone number is on both versions.", "Send to artwork once the area manager has seen the small print."),
 ("controller", "Window says three and the tick is up. Manager still says there's a problem.", "Probe agrees. The external thermometer was set to record the air in the van.", "Leave a measuring stick with the shift lead."),
 ("cold well", "Well up at eleven again after lunch, no one on the counter.", "Panel at eleven too and the red flag works. Filter full of flour.", "Ask for a weekly clean."),
 ("release", "Buyer team say they can see the folder and nothing in it.", "They are looking in quarantine. Release logs still with the lawyers.", "Send the branch lease by recorded post."),
 ("installation", "Unit came in sideways. No mark on the packaging, but the runner is twisted.", "New carrier took the lift with the doors wedged. We have pictures.", "Charge to delivery and book the lift again."),
 ("fleet", "Could I get 18 per cent off if we take a fleet package for the west?", "The discount on the sheet includes two service visits.", "Decline the deal if the fleet is under ten."),
 ("field trial", "Stock unit in the training bay stays green on three with a warm well.", "Engineering demonstrator. The indicator is just a sticker. Never went out.", "Do not use in customer training."),
 ("plate", "I need the Friday cover sheet back before the end of the shift.", "Control sent a proof to the desk. Delivery room have the signed print.", "File under returns. Keep the old issue with it."),
 ("alarm", "Whole panel blank at six. On again by the time I got here.", "Power cut in row B. Logger confirms, food kept cold.", "No service charge if they have a generator."),
 ("Small Hours", "Can we use the Small Hours line for the night driving bill?", "Cost centre for returns only. Van belongs to trade sales.", "Put the cost back in travel."),
 ("slide 7", "Amber aftercare line is in the wrong spot in this month's branch pack.", "Look at Estates tab. They needed the header row for the right-hand scale.", "Project the landscape copy at the regional call."),
 ("risk card", "Can Denton reproduce the dealer picture of the loading bay?", "They have cleared it for the June brief but no later than that.", "Return unused stock to Gilt."),
 ("bench run", "Any joy repeating that front panel issue on the return?", "Tried twice and nothing. Numbers move together even with the door propped.", "Release to store, retain the ticket."),
)


def correspondence(seed, n):
    r = Random(f"field/{seed}")
    start = datetime.fromisoformat(CLOCK["close"]) - timedelta(days=58)
    docs = {}
    for thread in range((n+3)//4):
        people = r.sample(PEOPLE, 3)
        site, item = r.choice(CUSTOMERS), r.choice(PRODUCTS)
        title, first, investigation, end = r.choice(JOBS)
        when = start + timedelta(minutes=r.randrange(76*24*60))
        when = when.replace(hour=r.randrange(7,18))
        ticket = f"CS-{41007+thread*3}"
        subj = r.choice([f"{site} / {title}", f"{title} · {ticket}", f"{item} at {site}", f"{site} | {item} | {title}"])
        intro = r.choice(["Call from the duty manager.","Passing this on.","From the counter book.","For the handover.","Just caught them."])
        tasks = [f"{intro} {first}", r.choice(["I can get over tomorrow.","Have we got a picture?","Can someone keep the file open?","Leave with me."])+" "+r.choice(["Do we know the serial?","Ring me if the driver is still there.","I'll use the branch number."]),
                 investigation, end]
        for j, text in enumerate(tasks):
            if len(docs) == n:
                break
            when += timedelta(minutes=r.randrange(3,190))
            label = r.choice(("Email","Service note","Shift book","Email","Email"))
            author = people[[0,1,2,1][j]]
            if label == "Email":
                author += " → " + people[[1,2,1,0][j]]
            docs[f"{ticket}-{j}"] = dict(date=when.isoformat(timespec="minutes"),kind=label,author=author,
                                         subject=("Re: " if j else "")+subj,
                                         text=f"{site} · {item} / {ticket}\n{text}")
    return docs
