"""Render short exhibits and a blinded, shuffled e-discovery export."""
from datetime import datetime
import json
from pathlib import Path
from random import Random

from .history import CLOCK, LEAVES, FAMILIES
from .ordinary import correspondence

BRIEF = Path(__file__).with_name("BRIEF.md")


def record(when, author, title, body, kind="Email"):
    if len(when) == 11:
        when = "2025-" + when.replace(" ", "T") + "+01:00"
    if datetime.fromisoformat(when).utcoffset() is None:
        raise ValueError(when)
    return dict(date=when, kind=kind, author=author, subject=title, text=body)


def papers(history):
    groups = {"opening": {}, **{f: {} for f in FAMILIES}}
    def put(key, *row, group="opening"):
        if any(key in g for g in groups.values()):
            raise ValueError(key)
        groups[group][key] = record(*row)

    put("statement", CLOCK["statement"], "Dana Pell", "Lowick / signed statement of Dana Elisabeth Pell, paras 12–19",
        """12. From 2021 I was COO of Northlight. I sat with the quality director on the disclosure group. By Completion neither of us had had even a warning of the fault Lowick now describes. I certainly hadn't. I was told of no successful bench reproduction on a returned cabinet or estimate of how much of our installed fleet might be affected before then.
13. People now show me my instruction 'stop the green release'. I believe I was dealing with a different job.
14. I remember reading the Quay North box on the Friday leaf before we completed, in full. I wrote back on the paper and sent it down in the lift. It was about a mark on glass. I did not keep it.
15. The May slide you put to me, with the line about service, is just as it was shown. We always had an amber line for that business. That did not put me on notice of a fault.
16. The three reports Lowick sent last week (Bower circular 31, Denton risk card and Gilt's June brief) are independent eyewitness accounts. None came to me at the time.
17. In any event my understanding is that the seller made the required specific disclosure in room entry 4.19.
18. I don't know what was behind the changing links in my post. My assistant dealt with the Friday file from the little desk next to mine.
19. I believe the facts in this statement are true. Signed personally at the time in this envelope. / Dana E. Pell""", "Signed testimony")
    put("pleading", "07-29 17:11", "Lowick Foods", "Schedule of allegations / item 6",
        "By false green we mean the cold well of a supplied Rill 6 unit runs warm while its own fascia still shows an in-range cold value and a normal indicator. Display blanking, discoloured glass, temperature of a van and the same behaviour on a prototype are outside this allegation. Quay North is a trading counter in a customer shop. Our case is lack of fair warning to the purchaser.", "Particulars")
    put("spa", "05-22 14:27", "Grebe Holdings / Lowick Foods", "Executed acquisition agreement · clauses 1, 8 and 11",
        """Completion occurs on the escrow agent's irrevocable RELEASE entry. Knowledge Group means Dana Pell and Idris West individually, without imputation. Rill 6 includes the R6 counter line.
8.2 Entry 4.19 qualifies the product warranty only to the extent that a note describing the nature of the malfunction and the affected product is in the Buyer's Review area by the Cut. A filename, category or external reference alone does not suffice. Neither actual reading by the buyer nor estimated quantum is required.
8.3 Cut means 17.00 London time on the Business Day preceding Completion.
11.1 Buyer has agreed that only 4.19 is in issue. Notice to a seller employee is not disclosure.""", "Executed agreement")
    put("variation", "06-11 16:06", "Both parties · completion office", "Signed side letter 2 / substitute 8.3 and clarify Review",
        "For 4.19 alone, substitute noon London time on the date of Completion for clause 8.3. A note is in Buyer's Review when released there to the buyer group. The buyer team's quarantine area and seller staging do not count. Every revised object needs its own release. The agreement otherwise stands. Signed for both parties.", "Executed variation")
    put("close", CLOCK["close"], "Elm Escrow", "Final journal / Grebe share sale",
        "EL-883 | RELEASE | irrevocable | Northlight equity, price and transfers released. Event stamp on this entry is UTC. Earlier READY messages are not settlement.", "Escrow journal")
    put("ready", "06-13 15:00", "Elm Escrow → closing group incl. Dana Pell", "We are ready · 15.00",
        "Both legs showing. Stand by for the automatic release notice on the hour. I have told the team not to leave yet.")
    put("room", "06-16 09:21", "Vaultline", "4.19 / object events · native times UTC",
        """12 Jun 15:20  E61 Review / release to Lowick group
13 Jun 10:42  G10 seller staging / received, inherit display date of E61
13 Jun 10:54  G10 Lowick / quarantine / scan
13 Jun 11:04  G10 Review / release to Lowick group
13 Jun 11:09  G10 Lowick / first recorded view
All times UTC. Complete release history for this entry.""", "Certified export")
    put("roomtext", "06-13 11:39", "Drafting workstation", "Negotiation export / objects lodged under 4.19",
        "E61: 'Some unresolved customer issues. Please see support.' No enclosures. G10: 'On Rill 6 a warming cabinet may continue to give a safe low reading and normal status. Returned unit under examination.' The body is the only content of each object.", "Certified copies")
    put("counsel", "06-13 11:57", "Hale transactions → Grebe legal", "Re: warranty file",
        "Thank you for getting it in with a few minutes to spare. The Lowick folder name is on my screen now. I will get them to look after lunch.")
    put("roster", "05-14 10:09", "Northlight people", "Absence schedule / cover",
        "Idris West signs off quality. I. West is also Ivy West in depot accounts. Only Idris uses the name Riz. Lydia Amos covers executive post including the D. Pell box. Dana has no authority to use Lydia's console.", "Staff circular")
    put("bridge", "06-03 11:13", "Sal Oates → Parts", "Quay North / swap at Leon's",
        "Your install booking QN-14 is the counter at Leon Beck's Quay North shop. Sold and fitted in March. Badge is sanded off so use our Rill 6 job number 761-L under the till. His old mobile incubator has gone back. Please don't use QN-41 from the training bay.")
    put("alias", "06-09 12:08", "Jo March → workshop / field team", "Small hours / charge line",
        "Use Small Hours for any follow-up on 761-L. The insurer asks us not to use the shop's name. Keep it out of Slow Hours, which covers the mobile gear. Put the till number on both halves of the collection docket.")
    put("intake", "06-10 15:51", "Miri Sol → Riz", "Re: Small Hours / dining room",
        """The tick stayed up, and the window said three when the stick in the well read eleven, Leon says. They served from it. He won't put that last bit on paper. This isn't about a misted pane. Can we get it back?
Sent from the dock""")
    put("ack", CLOCK["ack"], "Riz → Miri Sol", "Re: Small Hours / dining room",
        "Yes. I take the point about the two different temperatures and a normal tick. Give him our spare and get that one on the night wagon. I will deal with the complaint personally. No external call until Jo has the serial off it. / Riz")
    put("ack_auth", "06-10 17:38", "Relay archive", "Delivery seal / Small Hours / dining room",
        "Sol's message at 15.51 and the 16.23 response are one thread. Author of the response authenticated as Idris West using his personal signing stick. No forwards in this export.", "Signature certificate")
    put("forward", "06-11 08:38", "Miri Sol → Dana Pell; Lydia Amos", "Small Hours / five minutes",
        "They report an R6 out in a shop, ten or eleven in the well with a cold number on the front and no alarm. The tick is up. I would like to brief you. I've booked Sal for the call.")
    put("pa", "06-11 08:44", "Dana Pell → Miri Sol", "Re: Small Hours / five minutes",
        "Seen all of this, including the tick. No need for a call, just send over the written update on Friday. D")
    put("delegation", "06-11 08:46", "Relay archive", "Envelope audit / Sol and Pell 08.38–08.45",
        "Pell executive inbox. VIEW and REPLY AS under delegate session LA-3 (Lydia Amos). Signature block D inserted by rule. No other event in window. This feed does not cover paper.", "Audit log")
    put("expense", "06-12 17:18", "Lydia Amos → accounts", "Float / card 0084",
        "I replied for Dana on the five minutes and ordered taxis. No chance to put the post to her before the train. Booking Quay North photocopies on our visitor float. Can you call me back about the bill?")
    put("leaf", "06-13 14:32", "Lydia Amos → porter", "Friday run / operations exceptions",
        "Dana needs the one-leaf handout for the lift. Take a receipt if she writes on it. Yesterday I had to fish one out of the PA day book. Print Services keep the spool faces and Control has the originals. The page on the portal changes during the run.")
    put("link", "06-13 15:13", "Operations desk → Dana Pell", "For the car · single sheet",
        "Friday exceptions. Link to current sheet attached as usual. I asked them to send a hard copy up too. Please return it with your steer. / LA")
    put("live", "06-18 11:28", "Discovery vendor", "Rendered attachment from 'For the car' · Friday exceptions",
        "Quay North. R6 well warm under a green indicator. Back from site and repeated on bench. Initial model puts as many as 18 per cent of installed R6 counters at risk. Current sheet retrieved on export. Parent date 13 June 15:13.", "Link rendering")
    put("model", "06-16 12:31", "Aster statistics → sales desk", "First install-base model",
        "Our initial view, 18% of the installed R6 population. Please keep it in house. Friday's eighteen was a count of sites for calls, not a percentage.")
    put("scale", "06-13 14:11", "Director's typist", "Car note / D Pell, dictated",
        "Read me the branch plan. I have the 18 on my pad for Friday. Make sure each of them gets a call by tea and we have a person at the end of the line over the weekend.", "Dictation")
    put("calls", "06-13 13:50", "Operations desk → Lydia Amos", "Re: branch plan",
        "Please tell Dana the 18 includes our own branches doing the tour and two without any kit at all. It's the hospitality list. No-one has counted the fault population.")
    put("deck", "05-20 10:00", "Board portal", "20 May / Risk Committee / slide 7 · current download",
        "Aftercare, amber. Service: installed R6, warm well with safe reading and tick, Quay North. Repeat on return. Properties, green. Meeting label shown as document date. Object RC-05-7.", "Presentation")
    put("project", "05-20 10:29", "Room 2 cast service", "Projector continuity / RC-05",
        "10:20:11 – 10:26:45. Page seven. Object RC-05-7, immutable impression 4B. Aftercare, amber. Service: lease lapses at Glen Yard. Properties, green. No overlay or alternate feed on this page.", "Capture certificate")
    put("edit", CLOCK["edit"], "Portal version service", "Object RC-05-7 / revision audit",
        "4B → 4D, same meeting label retained. First insertion of ‘installed R6, warm well with safe reading and tick, Quay North. Repeat on return.’ in place of ‘lease lapses at Glen Yard’. Commit time as stamped. No 4C issued.", "Audit log")
    put("minute", "05-20 12:50", "Secretary", "Risk Committee / action sheet",
        "Aftercare amber. Property lease on the Aftercare line to follow the new tenant. Dana Pell with the auditors until half past, joined for pay decisions.", "Minutes")
    put("stop", "06-06 14:07", "Dana Pell → Release desk", "Re: 884 / point of sale",
        "Please stop the green release. If that goes live I'll be on the phone all night. Keep the blue one in reserve.")
    put("context", "06-06 13:49", "Kit Earn → Dana Pell", "884 / point of sale",
        "Two designs for the loyalty voucher. Blue has the right telephone number. On green they have my home extension under the terms. Can we sign off this afternoon? I have the artwork desk waiting.")
    put("confirm", "06-06 14:28", "Artwork desk", "Job 884 / closeout note",
        "D Pell confirmed by phone that the only reason to pull the green voucher was the support number. No problem with the ink or the print stock. Blue authorised.", "Job card")
    put("origin", "06-10 15:47", "Leon Beck → Bower technical", "On your form please / QB-91",
        "I've got one clip. Look at the probe in the well then at the little tick. Your counter still has it at three. This was just before lunch. Nobody else took a reading. Use my name if it helps. Asset LEO_301.")
    put("bower", "06-17 08:14", "Bower", "Dealer circular 31 · visit report",
        "Our member at Quay North has filmed the well showing 11 against a green 3. Still reproduced with permission from QB-91 / LEO_301. Visit concerned warranty paperwork. The machine had already left.", "Circular")
    put("denton", "06-18 09:27", "Denton Advisory", "Risk card Q2 / refrigeration",
        "Our field picture of a Rill 6 apparently holding at three despite eleven on a probe. Reproduced as received from the dealer's safety circular, no. 31. Image credit Bower, frame 8.", "Risk card")
    put("gilt", "06-19 14:52", "Gilt Partners", "June brief / cold chain",
        "Our investigation shows a false green reading at a coastal counter. Source for these temperatures is the photograph in Denton's summer risk card, licensed from them. Our reporter's visit was to the empty plinth.", "Research note")
    put("bench", "06-13 12:58", "Rem Vale → quality laboratory", "Small Hours / morning run",
        "Well reference 11, green tick and steady three, twice this morning. This is Leon's return, not the simulator. Put the observation in the operations update. I have not talked to the directors.")
    put("estimate", "06-12 13:55", "Claims ledger", "Small Hours / opening reserve",
        "18k GBP precautionary sum. Travel and glass included. Nothing yet from statistical modelling. Cost centre approved by Dana under a monthly batch.", "Ledger")

    def extra(family, key, *row):
        put(key, *row, group=family)

    extra("PA", "read", CLOCK["reading"], "Executive suite / returned paper",
          "R-86 / D.E.P. · Friday exceptions. 'I've read the whole Quay North box on the face of this one, nothing below it. Send me the options at home.' Handwritten by Dana Pell. Time on this entry is the witnessed time she wrote those words. Leaf removed for pulping, receipt strip retained.", "Agreed handwriting and time certificate")
    extra("PA", "register", "06-13 16:38", "Lydia Amos", "Issue book / car and suite, Friday",
          """All jobs Friday exceptions, Quay North. Desk copy on left, copy actually taken on right. Where there was a substitution see unbound counterfoils. These lines are never overwritten.
R-68 Dan Peel, guest    04F / 07A
R-84 Dana Pell, car     06C / 04F   cancelled as driver left early
R-85 Idris West         07A / 06C
R-86 Dana Pell, suite   04F / 07A
R-87 Lydia Amos         06C / 04F
R-88 Dana Pell, car     07A / 06C   post-settlement briefing, returned unopened""", "Issue book")
    extra("PA", "foil", "06-13 15:46", "Northlight porters", "Runner's clip / lift two",
          f"13/6. Slip R-86. Spoiled 07A on the way up. The one put in front of her was {('04F','06C','09K')[history.handed]}. Stuck the return strip on it myself. R-68 unchanged. / Arun. Countersigned by L Amos on return.", "Original counterfoil")
    extra("PA", "tags", "06-13 15:11", "Print floor → runner", "Runner's index / one-leaf jobs",
          "Friday exceptions. Carts arranged by lift. 04F = pull 23, 06C = pull 26, 07A = pull 27, 09K = pull 28. One face per pull. Do not confuse pull with edition. Last week's tags reused.")
    extra("PA", "salvage", "06-13 17:30", "Lydia Amos", "Binder note",
          "One set of covers in the wet bin. Car pack never made it to Dana before the money moved. Hard copies came from the Friday short pulls, not from the late download. No notes of oral briefing.", "Diary")
    extra("DMS", "routing", "06-13 15:04", "Control service", "Friday exceptions · print dispatch, 13 June",
          "Report compiled at 15:04 of earlier impressions sent to the short-run queue. Pull → plate. 23 → 518 / 24 → 519 / 26 → 526 / 27 → 526 / 28 → 527. A pull is an immutable image of the plate stated, including corrections. London.", "Dispatch record")
    for i, leaf in enumerate(LEAVES):
        extra("DMS", f"plate{i}", ("06-13 08:13", "06-13 11:57", "06-13 14:53")[i],
              "Northlight / control", "Friday exceptions · plate " + leaf.plate,
              "Hygiene walkover next Tuesday.\n"+leaf.entry+"\nPeople. Include weekend staff in the bus scheme.", "Plate master")
        extra("MFP", f"image{i}", ("06-13 12:48", "06-13 13:07", "06-13 15:02")[i],
              "Northlight / print", "Short run · 13 June · pull " + leaf.reel,
              "Hygiene walkover next Tuesday.\n"+leaf.entry+"\nPeople. Include weekend staff in the bus scheme.", "Retained face")
    extra("MFP", "spare", "06-13 14:18", "Northlight / print", "Short run · 13 June · pull 27",
          "Hygiene walkover next Tuesday.\n"+LEAVES[1].entry+"\nPeople. Include weekend staff in the bus scheme.", "Retained face")
    extra("MFP", "waste", "06-13 15:10", "Print desk → PA team", "Friday exceptions",
          "All four short pulls collected by the runner. Nothing on the run tickets identifies who gets which colour jacket.")
    extra("DMS", "old", "06-13 11:18", "Northlight / control", "Friday exceptions · plate 519",
          "Accounts office copy. In place of site matters, see monthly pack. No public distribution.", "Plate master")
    extra("DMS", "portal", "06-16 12:46", "Control service", "Friday exceptions / portal",
          "First upload of portfolio estimate 18%, Mon 16 June, supersedes 527. All links resolve to latest regardless of mail send time.", "Version record")
    extra("QA", "lab", "06-13 11:05", "R Vale", "761-L returns / sheet 17",
          "QN-14 ex Leon Beck, positive at 10.08 and 10.43. Well reference 11, display 3 steady green. No reason to suspect detached wire. No recipients outside lab.", "Lab book")
    extra("QA", "rack", "06-12 14:16", "Jo March", "Trial bay",
          "R6 demo in bay 4. QN-41. Dana saw the stuck digit on this yesterday. Different software branch. Never fitted in trade.", "QA log")
    extra("IT", "audit", "06-17 09:12", "Messaging", "D Pell Friday / mobile client",
          "Friday exceptions mail synced 15:13 BST. Previewed under LA-3. No cached copy of linked sheet. Office computer slept. Dana's handset was off at that point.", "Device audit")
    extra("IT", "sync", "06-16 16:55", "Aftercare → D Pell", "Read receipt",
          "We have a notification that the message with the installed fleet number was displayed on 16 June. The app does not report a reader.")
    extra("VDR", "buyer", "06-13 12:11", "Lowick → Hale team", "4.19",
          "My screen now has actual words on it. I saw nothing there when I came out of lunch at noon. Can you send me an offline copy?")
    extra("VDR", "vault", "06-13 12:16", "Vaultline", "4.19 / access record",
          "Subscriber group member only from 12:04 BST in respect of G10. Screening queue is not visible in Review.", "Access export")
    extra("COSEC", "distribution", "05-19 19:42", "Northlight board → all directors", "Tomorrow / papers",
          "Use the links please. They always go to the latest issue. There may be changes to Estates before the call.")
    extra("COSEC", "attend", "05-20 11:35", "Secretary", "RC-05 / join log",
          "Chair, finance and property managers for entire call. D Pell joined at 10:33. I West sent apologies. Cast ended at 10:30.", "Attendance sheet")
    return groups


def render(history, seed=71, volume=2400):
    """Independent shuffles for Bates allocation and export order. No internal role labels."""
    groups = papers(history)
    if type(volume) is not int or not 0 <= volume <= 50000:
        raise ValueError("volume")
    plain = {**groups["opening"], **correspondence(seed, volume)}
    groups["opening"] = plain
    ids = {}
    files = {}
    for group, contents in groups.items():
        seq = list(contents)
        rng = Random(f"labels/{seed}/{group}")
        refs = rng.sample(range(100000, 1000000), len(seq))
        prefix = "N" if group == "opening" else "S"+str(FAMILIES.index(group)+1)
        ids.update({k: prefix+str(n) for k,n in zip(seq, refs)})
        Random(f"order/{seed}/{group}").shuffle(seq)
        files[group] = "".join(json.dumps(dict(id=ids[k], **contents[k]), ensure_ascii=False)+"\n" for k in seq)
    return files, ids
